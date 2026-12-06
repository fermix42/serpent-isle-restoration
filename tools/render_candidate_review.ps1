param([Parameter(Mandatory=$true)][string]$Exports,
      [Parameter(Mandatory=$true)][string]$Output)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$exportRoot=[IO.Path]::GetFullPath($Exports)
$targetRoot=[IO.Path]::GetFullPath($Output)
$repository=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
if($targetRoot.StartsWith($repository,[StringComparison]::OrdinalIgnoreCase) -or (Test-Path -LiteralPath $targetRoot)){throw 'Use a fresh private directory outside the source repository'}
[IO.Directory]::CreateDirectory($targetRoot) | Out-Null
$font=[Drawing.Font]::new('Arial',22)
$small=[Drawing.Font]::new('Arial',15)
function Draw-Native($graphics,$map,$mode,$bounds,$scale,$offsetX,$offsetY){
 for($sy=[int][Math]::Floor($bounds[1]/256);$sy -le [Math]::Floor($bounds[3]/256);$sy++){
  for($sx=[int][Math]::Floor($bounds[0]/256);$sx -le [Math]::Floor($bounds[2]/256);$sx++){
   $hex=('{0:x2}' -f ($sy*12+$sx))
   $file=Join-Path $exportRoot "map$('{0:d2}' -f $map)-$mode/saves/u7map$hex.png"
   $im=[Drawing.Bitmap]::new($file)
   $x0=[Math]::Max($bounds[0],$sx*256);$y0=[Math]::Max($bounds[1],$sy*256)
   $x1=[Math]::Min($bounds[2]+1,($sx+1)*256);$y1=[Math]::Min($bounds[3]+1,($sy+1)*256)
   $dest=[Drawing.RectangleF]::new([single]($offsetX+($x0-$bounds[0])*$scale),[single]($offsetY+($y0-$bounds[1])*$scale),[single](($x1-$x0)*$scale),[single](($y1-$y0)*$scale))
   $src=[Drawing.RectangleF]::new([single](($x0-$sx*256)*8),[single](($y0-$sy*256)*8),[single](($x1-$x0)*8),[single](($y1-$y0)*8))
   $graphics.DrawImage($im,$dest,$src,[Drawing.GraphicsUnit]::Pixel);$im.Dispose()
  }
 }
}
function Draw-Label($graphics,$bounds,$scale,$offsetX,$offsetY,$x,$y,$text){
 $px=$offsetX+($x-$bounds[0])*$scale;$py=$offsetY+($y-$bounds[1])*$scale
 $size=$graphics.MeasureString($text,$small)
 $brush=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(220,10,15,24))
 $graphics.FillRectangle($brush,[single]$px,[single]$py,[single]($size.Width+12),[single]($size.Height+8));$brush.Dispose()
 $graphics.DrawString($text,$small,[Drawing.Brushes]::White,[single]($px+6),[single]($py+4))
}
$names=[Collections.Generic.List[string]]::new()
foreach($mode in @('roofed','roofless')){
 foreach($map in @(0,1)){
  $name="World-Map$('{0:d2}' -f $map)-$mode";$names.Add($name)
  $bmp=[Drawing.Bitmap]::new(6144,6234);$g=[Drawing.Graphics]::FromImage($bmp)
  $g.Clear([Drawing.Color]::FromArgb(14,20,30));$g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
  $g.DrawString("ACTUAL CANDIDATE: Map$('{0:d2}' -f $map), $mode, north up, original world extent0..3071",$font,[Drawing.Brushes]::White,20,12)
  $g.DrawString('Native Exult --buildmap export. Two pixels per world tile. Local copyrighted imagery; not campaign qualification.', $small,[Drawing.Brushes]::White,20,52)
  Draw-Native $g $map $mode @(0,0,3071,3071) 2 0 90
  $g.Dispose();$bmp.Save((Join-Path $targetRoot "$name.png"));$bmp.Dispose()
 }
 foreach($area in @(@('Claw-turret-and-dungeon',560,800,863,1183),@('Opening-stages-and-genuine-shore',352,2336,703,2655),@('Sunrise-and-Balance',1248,0,1791,319))){
  $bounds=@($area[1],$area[2],$area[3],$area[4]);$w=($bounds[2]-$bounds[0]+1)*8;$h=($bounds[3]-$bounds[1]+1)*8
  $name="$($area[0])-$mode";$names.Add($name)
  $bmp=[Drawing.Bitmap]::new($w*2,$h+110);$g=[Drawing.Graphics]::FromImage($bmp)
  $g.Clear([Drawing.Color]::FromArgb(14,20,30));$g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
  $g.DrawString("ACTUAL CANDIDATE: $($area[0]), $mode | Map00 left, Map01 right",$font,[Drawing.Brushes]::White,15,12)
  $g.DrawString("Identical extent X$($bounds[0])..$($bounds[2]), Y$($bounds[1])..$($bounds[3]); native8 pixels/world tile.",$small,[Drawing.Brushes]::White,15,55)
  foreach($map in @(0,1)){
   Draw-Native $g $map $mode $bounds 8 ($map*$w) 110
   if($area[0] -eq 'Claw-turret-and-dungeon'){
    Draw-Label $g $bounds 8 ($map*$w) 110 626 846 'T-061: dungeon -> snowy turret'
    Draw-Label $g $bounds 8 ($map*$w) 110 735 854 'Snowy turret / T-067'
    Draw-Label $g $bounds 8 ($map*$w) 110 600 1025 'Associated dungeon allocation'
   }
   if($area[0] -eq 'Opening-stages-and-genuine-shore'){
    Draw-Label $g $bounds 8 ($map*$w) 110 374 2370 'Duplicate stages: Map01'
    Draw-Label $g $bounds 8 ($map*$w) 110 568 2370 'Genuine shore: Map00'
   }
  }
  $g.Dispose();$bmp.Save((Join-Path $targetRoot "$name.png"));$bmp.Dispose()
 }
}
$font.Dispose();$small.Dispose()
$cards=$names | ForEach-Object {"<figure><a href='$_.png'><img loading='lazy' src='$_.png' alt='$_'></a><figcaption>$_; click for full resolution.</figcaption></figure>"}
$html="<!doctype html><meta charset='utf-8'><title>Actual separated-world development candidate</title><style>body{background:#0e141e;color:#e6efff;font:18px/1.6 system-ui;margin:32px}img{max-width:100%;height:auto}figure{margin:35px 0}a{color:#82d8fa}</style><h1>Actual separated-world development candidate</h1><p>Native Exult roofed and roofless exports of the generated patch. Map00 restores ocean in the approved vacated areas; Map01 retains complete original terrain and relocated canonical objects. No conceptual fill, generated artwork or ownership overlays. Roofless export uses native skip-lift5. These static exports omit actors and do not certify gameplay, lighting at every time, every roof or campaign fidelity. Copyrighted original imagery stays local.</p>$($cards -join "`n")"
[IO.File]::WriteAllText((Join-Path $targetRoot 'index.html'),$html,[Text.UTF8Encoding]::new($false))
Get-ChildItem -LiteralPath $targetRoot -File | Select-Object Name,Length
