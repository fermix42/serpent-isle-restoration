param([Parameter(Mandatory=$true)][string]$Bundle,
      [Parameter(Mandatory=$true)][string]$Selectors,
      [Parameter(Mandatory=$true)][string]$Output)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$repoRoot=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$outRoot=[IO.Path]::GetFullPath($Output)
if($outRoot.StartsWith($repoRoot,[StringComparison]::OrdinalIgnoreCase)){throw 'Copyrighted images must remain outside repository'}
if(Test-Path -LiteralPath $outRoot){throw 'Use fresh visualization output'}
[IO.Directory]::CreateDirectory($outRoot) | Out-Null
$data=Get-Content -LiteralPath $Selectors -Raw | ConvertFrom-Json
$font=[Drawing.Font]::new('Arial',17)
$small=[Drawing.Font]::new('Arial',12)
$colors=@{migration=[Drawing.Color]::FromArgb(72,255,50,110);extensions=[Drawing.Color]::FromArgb(170,255,195,30);monitor=[Drawing.Color]::FromArgb(105,40,245,215);cleanup=[Drawing.Color]::FromArgb(150,40,170,255);background=[Drawing.Color]::FromArgb(65,40,170,255);context_conflicts=[Drawing.Color]::FromArgb(95,255,150,30)}
$brushes=@{}
foreach($key in $colors.Keys){$brushes[$key]=[Drawing.SolidBrush]::new($colors[$key])}
function Draw-Label($g,$bounds,$scale,$offsetX,$offsetY,$x,$y,$text){
 if($x -lt $bounds[0] -or $x -gt $bounds[2] -or $y -lt $bounds[1] -or $y -gt $bounds[3]){return}
 $px=$offsetX+($x-$bounds[0])*$scale;$py=$offsetY+($y-$bounds[1])*$scale;$size=$g.MeasureString($text,$font)
 $bg=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(205,10,15,24));$g.FillRectangle($bg,[single]$px,[single]$py,[single]($size.Width+12),[single]($size.Height+6));$bg.Dispose();$g.DrawString($text,$font,[Drawing.Brushes]::White,($px+6),($py+3))
}
function Draw-Overlay($g,$bounds,$scale,$offsetX,$offsetY){
 foreach($kind in @('migration','background','context_conflicts','monitor','extensions','cleanup')){
  foreach($span in $data.$kind){
   $y=[int]$span[0];$lo=[Math]::Max([int]$span[1],[int]$bounds[0]);$hi=[Math]::Min([int]$span[2],[int]$bounds[2])
   if($y -ge $bounds[1] -and $y -le $bounds[3] -and $hi -ge $lo){$g.FillRectangle($brushes[$kind],[single]($offsetX+($lo-$bounds[0])*$scale),[single]($offsetY+($y-$bounds[1])*$scale),[single](($hi-$lo+1)*$scale),[single]$scale)}
  }
 }
 $a=$data.amber
 if($a[0] -le $bounds[2] -and $a[2] -ge $bounds[0] -and $a[1] -le $bounds[3] -and $a[3] -ge $bounds[1]){
  $pen=[Drawing.Pen]::new([Drawing.Color]::Gold,3);$pen.DashStyle=[Drawing.Drawing2D.DashStyle]::Dash
  $g.DrawRectangle($pen,[single]($offsetX+($a[0]-$bounds[0])*$scale),[single]($offsetY+($a[1]-$bounds[1])*$scale),[single](($a[2]-$a[0]+1)*$scale),[single](($a[3]-$a[1]+1)*$scale));$pen.Dispose()
 }
}
function Draw-Native($g,$mode,$bounds,$scale,$offsetX,$offsetY){
 for($sy=[int][Math]::Floor($bounds[1]/256);$sy -le [Math]::Floor($bounds[3]/256);$sy++){
  for($sx=[int][Math]::Floor($bounds[0]/256);$sx -le [Math]::Floor($bounds[2]/256);$sx++){
   $hex=('{0:x2}' -f ($sy*12+$sx));$file=Join-Path $Bundle "imagery/$mode/u7map$hex.png"
   $im=[Drawing.Bitmap]::new($file)
   $x0=[Math]::Max($bounds[0],$sx*256);$y0=[Math]::Max($bounds[1],$sy*256);$x1=[Math]::Min($bounds[2]+1,($sx+1)*256);$y1=[Math]::Min($bounds[3]+1,($sy+1)*256)
   $dest=[Drawing.RectangleF]::new([single]($offsetX+($x0-$bounds[0])*$scale),[single]($offsetY+($y0-$bounds[1])*$scale),[single](($x1-$x0)*$scale),[single](($y1-$y0)*$scale))
   $src=[Drawing.RectangleF]::new([single](($x0-$sx*256)*8),[single](($y0-$sy*256)*8),[single](($x1-$x0)*8),[single](($y1-$y0)*8))
   $g.DrawImage($im,$dest,$src,[Drawing.GraphicsUnit]::Pixel);$im.Dispose()
  }
 }
}
$areas=@(
 @('Fawn-city-retained-north-pods-migrate',864,1504,1215,1951,8),
 @('Claw-complete-detached-allocation',560,800,863,1183,8),
 @('Opening-two-stages-and-real-shore',352,2336,703,2655,8),
 @('Dream-whole-building-extension',2784,1248,3071,1567,8),
 @('Crypt-storage-edge-extension',0,656,287,1047,8),
 @('North-Sunrise-Balance-and-detached-forest',1248,0,2335,431,4),
 @('Amber-ocean-structure-migrate',1920,2368,2239,2623,8),
 @('Upper-left-void-island-and-corner-cleanup',0,0,287,255,8),
 @('Upper-right-corner-ocean-cleanup',2976,0,3071,95,8),
 @('Lower-right-corner-ocean-cleanup',2976,2976,3071,3071,8))
foreach($area in $areas){
 $bounds=@($area[1],$area[2],$area[3],$area[4]);$scale=[int]$area[5];$w=($bounds[2]-$bounds[0]+1)*$scale;$h=($bounds[3]-$bounds[1]+1)*$scale
 $bmp=[Drawing.Bitmap]::new($w*2,$h+110);$g=[Drawing.Graphics]::FromImage($bmp);$g.Clear([Drawing.Color]::FromArgb(14,20,30));$g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
 $g.DrawString("PROPOSED: $($area[0]) | X$($bounds[0])..$($bounds[2]) Y$($bounds[1])..$($bounds[3])",$font,[Drawing.Brushes]::White,12,8)
 $g.DrawString('Pink: core | blue: original visible background | orange: retained-context review | gold: floor extension | mint: Monitor | cyan: corner cleanup',$small,[Drawing.Brushes]::White,12,40)
 $i=0
 foreach($mode in @('roofed','roofless')){
  Draw-Native $g $mode $bounds $scale ($i*$w) 110;Draw-Overlay $g $bounds $scale ($i*$w) 110
  $g.DrawString("$mode | $scale pixels/world tile; actual native imagery; canonical retained content stays Map0; background copies do not move it",$small,[Drawing.Brushes]::White,($i*$w+12),75)
  foreach($label in @(@(0,0,'Corner shore: future ocean, no Map1 copy'),@(56,8,'Void / island: complete MAP1 context'),@(880,1730,'Fawn city: RETAIN MAP0'),@(944,1520,'Detached northern pods: proposed MAP1'),@(1160,1700,'Authentic mainland: MAP0'),@(384,2380,'Duplicate stage A: MAP1'),@(464,2380,'Duplicate stage B: MAP1'),@(568,2380,'Genuine shore: MAP0'),@(640,842,'Complete detached cave context: proposed MAP1'),@(740,860,'Snowy turret: proposed same owner'),@(2820,1300,'Dream World: preserve complete building'),@(2875,1410,'Gold: exact additional floor selection'),@(136,688,'Crypt patch: whole-component extension'),@(1290,16,'Detached Sunrise / Balance: proposed MAP1'),@(2075,16,'Detached Forest section: proposed MAP1'),@(1992,2400,'Unknown structure: owner-directed MAP1'))){Draw-Label $g $bounds $scale ($i*$w) 110 $label[0] $label[1] $label[2]}
  $i++
 }
 $g.Dispose();$bmp.Save((Join-Path $outRoot "$($area[0]).png"));$bmp.Dispose()
}
foreach($mode in @('roofed','roofless')){
 $bmp=[Drawing.Bitmap]::new(6144,6254);$g=[Drawing.Graphics]::FromImage($bmp);$g.Clear([Drawing.Color]::FromArgb(14,20,30));$g.InterpolationMode=[Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
 Draw-Native $g $mode @(0,0,3071,3071) 2 0 110;Draw-Overlay $g @(0,0,3071,3071) 2 0 110
 $g.DrawString("Serpent Isle - owner-directed M1 PROPOSAL - $mode - north up - world0..3071",$font,[Drawing.Brushes]::White,20,10)
 $g.DrawString('Pink: core. Blue: original visible surroundings. Orange: retained-context overlaps requiring fidelity checks. Mint: Monitor. Cyan: corner cleanup.', $font,[Drawing.Brushes]::White,20,43)
 $g.DrawString('Unshaded geography stays Map0; cyan corner shores are deferred ocean cleanup. Original artwork remains visible. No ocean fill or speculative coastline is depicted.', $font,[Drawing.Brushes]::White,20,75)
 $g.Dispose();$bmp.Save((Join-Path $outRoot "World-$mode.png"));$bmp.Dispose()
}
$font.Dispose();$small.Dispose();foreach($b in $brushes.Values){$b.Dispose()}
$cards=(@('World-roofed','World-roofless')+@($areas | ForEach-Object {$_[0]})) | ForEach-Object {"<figure><a href='$_.png'><img loading='lazy' src='$_.png' alt='$_'></a><figcaption>$_ â€” click to inspect the full-resolution PNG.</figcaption></figure>"}
$html=@"
<!doctype html><html lang='en'><meta charset='utf-8'><title>Serpent Isle â€” M1 Owner Review</title>
<style>body{background:#0e141e;color:#e6efff;font:17px/1.6 system-ui;margin:36px;max-width:1700px}a{color:#82d8fa}h1{line-height:1.2}figure{margin:36px 0;padding:16px;background:#192332;border-radius:12px}img{display:block;max-width:100%;height:auto}figcaption{margin-top:12px}strong{color:#b5ffe9}.note{padding:20px;background:#223047;border-radius:12px}</style>
<h1>Serpent Isle: proposed owner-directed M1 partition</h1>
<p class='note'><strong>Fawn city, authentic mainland and Monitor stay on Map0.</strong> Only the detached northern black allocations are proposed for relocation near Fawn. These are original native Exult graphics with exact research overlays, not converted-world screenshots or speculative restored coastlines. Every Map1 allocation has a conservative64-tile visible context envelope; larger logical viewports and orange overlaps remain candidate validation gates.</p>
<p>Pink: Map1 content core. Blue: added original visible background, including ocean. Orange: retained foreground/land overlaps requiring visibility and collision checks; no retained content is moved by the overlay. Gold: exact modeled floor extensions beyond paint. Mint: approved Monitor retention. Dashed amber: the unknown ocean structure, moved to Map1 by owner direction. Cyan: exact three corner shore cleanup footprints, no Map1 preservation copy. Unshaded geography stays Map0; cyan corner shores are deferred ocean cleanup. Existing Map0 non-RLE flats are retained during the fidelity candidate; pink is not an ocean-fill mask.</p>
<p>Review choices: complete selected special/storage environments; exact whole-structure and opening-shore extensions; complete Claw snowy turret/cave allocation; accept or amend M1 and separately authorize implementation. The upper-left void/island and amber structure now migrate by explicit owner direction. Three extreme corner shores become full ocean during later ocean work without Map1 copies.</p>
<p><a href='../si-geographic-planner/index.html'>Open the original interactive planner</a>. Your original selection file and browser draft are unchanged. All images here remain local.</p>
$($cards -join "`n")
<p>No game resources, normal saves or configurations were changed. No map conversion, ocean restoration or sailing implementation has begun.</p></html>
"@
[IO.File]::WriteAllText((Join-Path $outRoot 'index.html'),$html,[Text.UTF8Encoding]::new($false))
Get-ChildItem -LiteralPath $outRoot -File | Select-Object Name,Length
