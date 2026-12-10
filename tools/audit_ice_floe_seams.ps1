param([Parameter(Mandatory=$true)][string]$Images,[Parameter(Mandatory=$true)][string]$Grid,[Parameter(Mandatory=$true)][string]$Ocean,[Parameter(Mandatory=$true)][string]$OriginalGraphics,[Parameter(Mandatory=$true)][string]$Output)
$ErrorActionPreference='Stop'
$workspace=Split-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) -Parent
$privateRoot=[IO.Path]::GetFullPath((Join-Path $workspace 'test-output'))+[IO.Path]::DirectorySeparatorChar
if(-not ([IO.Path]::GetFullPath($Output)).StartsWith($privateRoot,[StringComparison]::OrdinalIgnoreCase) -or (Test-Path -LiteralPath $Output)){throw 'Fresh private workspace output required'}
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System;
using System.IO;
using System.Text;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public static class IceFloeSeams {
 static bool Ice(byte p){return p==15 || (p>=73 && p<=77);}
 public static void Scan(string images,string gridpath,string oceanpath,string graphics,string output){
  const int W=3072,PW=24576,H=3072,PH=24576;
  byte[] grid=File.ReadAllBytes(gridpath),ocean=File.ReadAllBytes(oceanpath),gfx=File.ReadAllBytes(graphics);
  if(grid.Length!=W*W*2 || ocean.Length!=W*W)throw new Exception("Invalid world input");
  int off=(int)BitConverter.ToUInt32(gfx,128+3*8);byte[] flat=new byte[2048];Array.Copy(gfx,off,flat,0,2048);
  byte[] world=new byte[PW*PH];
  for(int sy=0;sy<12;sy++)for(int sx=0;sx<12;sx++)using(Bitmap b=new Bitmap(Path.Combine(images,"u7map"+(sy*12+sx).ToString("x2")+".png"))){
   if(b.Width!=2048 || b.Height!=2048 || b.PixelFormat!=PixelFormat.Format8bppIndexed)throw new Exception("Native indexed PNG required");
   BitmapData d=b.LockBits(new Rectangle(0,0,2048,2048),ImageLockMode.ReadOnly,b.PixelFormat);byte[] pix=new byte[d.Stride*2048];Marshal.Copy(d.Scan0,pix,0,pix.Length);b.UnlockBits(d);
   for(int y=0;y<2048 && sy*2048+y<PH;y++)Array.Copy(pix,y*d.Stride,world,(sy*2048+y)*PW+sx*2048,2048);
  }
  StringBuilder rows=new StringBuilder("[");int count=0;bool[] selected=new bool[W*H];Queue<int> pending=new Queue<int>();
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   int cell=y*W+x,v=grid[cell*2]+256*grid[cell*2+1];if((v&1023)!=3 || ocean[cell]==0)continue;int f=(v>>10)&31;bool bad=false;StringBuilder edges=new StringBuilder();
   for(int dir=0;dir<4;dir++){
    int nx=(x+(dir==0?-1:dir==1?1:0)+W)%W,ny=(y+(dir==2?-1:dir==3?1:0)+H)%H,ni=ny*W+nx,ns=(grid[ni*2]+256*grid[ni*2+1])&1023;
    if(ns!=3 && ns!=6 && ns!=8 && ns!=12)continue;int run=0,longest=0;
    for(int k=0;k<8;k++){
     int px=x*8+(dir==0?0:dir==1?7:k),py=y*8+(dir==2?0:dir==3?7:k),at=py*PW+px,next=((py+(dir==2?-1:dir==3?1:0)+PH)%PH)*PW+(px+(dir==0?-1:dir==1?1:0)+PW)%PW,local=(dir==2?0:dir==3?7:k)*8+(dir==0?0:dir==1?7:k);byte p=world[at];
     if(Ice(p) && p==flat[f*64+local] && !Ice(world[next])){run++;longest=Math.Max(longest,run);}else run=0;
    }
    if(longest>=4){if(edges.Length>0)edges.Append(',');edges.Append(dir);bad=true;}
   }
   if(bad){selected[cell]=true;pending.Enqueue(cell);if(count++>0)rows.Append(',');rows.Append("{\"x\":").Append(x).Append(",\"y\":").Append(y).Append(",\"word\":").Append(v).Append(",\"edges\":[").Append(edges).Append("]}");}
  }
  int seeds=count;
  while(pending.Count>0){
   int cell=pending.Dequeue(),x=cell%W,y=cell/W,v=grid[cell*2]+256*grid[cell*2+1],f=(v>>10)&31;
   for(int dir=0;dir<4;dir++){
    int nx=(x+(dir==0?-1:dir==1?1:0)+W)%W,ny=(y+(dir==2?-1:dir==3?1:0)+H)%H,ni=ny*W+nx,nv=grid[ni*2]+256*grid[ni*2+1];
    if(selected[ni] || ocean[ni]==0 || (nv&1023)!=3)continue;int nf=(nv>>10)&31,join=0;
    for(int k=0;k<8;k++){
     int lx=dir==0?0:dir==1?7:k,ly=dir==2?0:dir==3?7:k,nlx=dir==0?7:dir==1?0:k,nly=dir==2?7:dir==3?0:k;
     byte a=world[(y*8+ly)*PW+x*8+lx],b=world[(ny*8+nly)*PW+nx*8+nlx];
     if(Ice(a)&&Ice(b)&&a==flat[f*64+ly*8+lx]&&b==flat[nf*64+nly*8+nlx])join++;
    }
    if(join>=2){selected[ni]=true;pending.Enqueue(ni);if(count++>0)rows.Append(',');rows.Append("{\"x\":").Append(nx).Append(",\"y\":").Append(ny).Append(",\"word\":").Append(nv).Append(",\"edges\":[],\"connected_fragment\":true}");}
   }
  }
  Console.WriteLine("Visible cut-edge seeds: "+seeds+"; whole-fragment tiles: "+count);
  rows.Append(']');File.WriteAllText(output,rows.ToString());Console.WriteLine("Visible partial-floe seam tiles: "+count);
 }
}
"@
[IceFloeSeams]::Scan([IO.Path]::GetFullPath($Images),[IO.Path]::GetFullPath($Grid),[IO.Path]::GetFullPath($Ocean),[IO.Path]::GetFullPath($OriginalGraphics),[IO.Path]::GetFullPath($Output))
