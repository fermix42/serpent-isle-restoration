param([Parameter(Mandatory=$true)][string]$Images,[Parameter(Mandatory=$true)][string]$Output)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
if(Test-Path -LiteralPath $Output){throw 'Fresh poster output required'}
$im=[Drawing.Bitmap]::new(3072,3072);$g=[Drawing.Graphics]::FromImage($im)
$g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
for($y=0;$y -lt 12;$y++){for($x=0;$x -lt 12;$x++){
 $tile=[Drawing.Bitmap]::new((Join-Path $Images ('u7map{0:x2}.png' -f ($y*12+$x))))
 $g.DrawImage($tile,[Drawing.Rectangle]::new($x*256,$y*256,256,256),0,0,2048,2048,[Drawing.GraphicsUnit]::Pixel)
 $tile.Dispose()
}}
$g.Dispose();$im.Save($Output);$im.Dispose()
