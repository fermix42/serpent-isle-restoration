param([Parameter(Mandatory=$true)][string]$Images,[Parameter(Mandatory=$true)][string]$Output)
$workspace = Split-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) -Parent
$outputPath = [System.IO.Path]::GetFullPath($Output)
$privateRoot = [System.IO.Path]::GetFullPath((Join-Path $workspace 'test-output')) + [System.IO.Path]::DirectorySeparatorChar
if (-not $outputPath.StartsWith($privateRoot,[System.StringComparison]::OrdinalIgnoreCase) -or (Test-Path -LiteralPath $outputPath)) { throw 'Fresh private test-output destination required' }
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @"
using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public static class NativeBlackScan {
 public static void Scan(string directory,string output) {
  byte[] world=new byte[3072*3072];
  for(int sc=0;sc<144;sc++)using(Bitmap b=new Bitmap(Path.Combine(directory,"u7map"+sc.ToString("x2")+".png"))) {
   if(b.Width!=2048 || b.Height!=2048 || b.PixelFormat!=PixelFormat.Format8bppIndexed)throw new Exception("Unexpected native image format");
   bool[] black=new bool[256];for(int i=0;i<256;i++){Color c=b.Palette.Entries[i];black[i]=c.R==0&&c.G==0&&c.B==0;}
   BitmapData d=b.LockBits(new Rectangle(0,0,2048,2048),ImageLockMode.ReadOnly,b.PixelFormat);
   byte[] pixels=new byte[d.Stride*2048];Marshal.Copy(d.Scan0,pixels,0,pixels.Length);b.UnlockBits(d);
   for(int ty=0;ty<256;ty++)for(int tx=0;tx<256;tx++){
    int count=0;for(int dy=0;dy<8;dy++)for(int dx=0;dx<8;dx++)if(black[pixels[(ty*8+dy)*d.Stride+tx*8+dx]])count++;
    world[((sc/12)*256+ty)*3072+(sc%12)*256+tx]=(byte)count;
   }
  }
  File.WriteAllBytes(output,world);
 }
}
"@
[NativeBlackScan]::Scan([System.IO.Path]::GetFullPath($Images),$outputPath)
Write-Output 'Scanned144 native2048-pixel pieces at full resolution; one byte per world tile counts0-64 black pixels.'
