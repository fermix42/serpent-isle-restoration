param([Parameter(Mandatory=$true)][string]$Exports,
      [Parameter(Mandatory=$true)][string]$AcceptedExports,
      [Parameter(Mandatory=$true)][string]$Output)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$target=[IO.Path]::GetFullPath($Output)
if(Test-Path -LiteralPath $target){throw 'Fresh private output required'}
[IO.Directory]::CreateDirectory($target) | Out-Null

$font=[Drawing.Font]::new('Arial',18)
function Native($g,$bounds,$scale,$ox,$oy,$folder){
 for($sy=[int][Math]::Floor($bounds[1]/256);$sy -le [Math]::Floor($bounds[3]/256);$sy++){
  for($sx=[int][Math]::Floor($bounds[0]/256);$sx -le [Math]::Floor($bounds[2]/256);$sx++){
   $im=[Drawing.Bitmap]::new((Join-Path $folder ('u7map{0:x2}.png' -f ($sy*12+$sx))))
   $x0=[Math]::Max($bounds[0],$sx*256);$y0=[Math]::Max($bounds[1],$sy*256)
   $x1=[Math]::Min($bounds[2]+1,($sx+1)*256);$y1=[Math]::Min($bounds[3]+1,($sy+1)*256)
   $dest=[Drawing.RectangleF]::new(($ox+($x0-$bounds[0])*$scale),($oy+($y0-$bounds[1])*$scale),(($x1-$x0)*$scale),(($y1-$y0)*$scale))
   $src=[Drawing.RectangleF]::new((($x0-$sx*256)*8),(($y0-$sy*256)*8),(($x1-$x0)*8),(($y1-$y0)*8))
   $g.DrawImage($im,$dest,$src,[Drawing.GraphicsUnit]::Pixel);$im.Dispose()
  }
 }
}
$names=[Collections.Generic.List[string]]::new()
foreach($area in @(@('World',0,0,3071,3071,0.5),@('Far-north-fringe',1968,128,2095,255,4),@('Northern-seam',96,704,223,831,4),@('Arctic-shore',2464,656,2591,783,4),@('Temperate-shore',976,1432,1103,1559,4))){
 $b=@($area[1],$area[2],$area[3],$area[4]);$s=[double]$area[5];$w=[int](($b[2]-$b[0]+1)*$s);$h=[int](($b[3]-$b[1]+1)*$s)
 $im=[Drawing.Bitmap]::new($w*2,$h+65);$g=[Drawing.Graphics]::FromImage($im);$g.Clear([Drawing.Color]::FromArgb(14,20,30));$g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
 $g.DrawString("$($area[0]): accepted left / WP7 right; X$($b[0])..$($b[2]), Y$($b[1])..$($b[3])",$font,[Drawing.Brushes]::White,5,10)
 Native $g $b $s 0 65 $AcceptedExports
 Native $g $b $s $w 65 $Exports
 $g.Dispose();$im.Save((Join-Path $target ($area[0]+'.png')));$im.Dispose();$names.Add($area[0])
}
$font.Dispose()
$cards=$names|ForEach-Object{"<figure><a href='$_.png'><img src='$_.png'></a><figcaption>$_</figcaption></figure>"}
[IO.File]::WriteAllText((Join-Path $target 'index.html'),"<!doctype html><meta charset='utf-8'><title>WP7 native coastline review</title><style>body{background:#0e141e;color:white;font:18px system-ui;margin:24px}img{max-width:100%}a{color:lightblue}</style><h1>WP7 native coastline candidate</h1><p>Accepted candidate left, WP7 right. Actual native roofless exports; original imagery remains private. Both panels sample full native exports at identical resolution and palette. All original land and objects remain unchanged. New floes occur only in the far north, Y&lt;512. No sailing implementation.</p>$($cards -join '')")
