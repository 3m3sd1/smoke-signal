$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$bitmap = [Drawing.Bitmap]::new(1120,500)
$graphics = [Drawing.Graphics]::FromImage($bitmap)
$graphics.SmoothingMode = [Drawing.Drawing2D.SmoothingMode]::AntiAlias
$graphics.TextRenderingHint = [Drawing.Text.TextRenderingHint]::AntiAliasGridFit

function Brush([string]$hex) { [Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($hex)) }
function Fill-Shape([float[][]]$path,[string]$color) {
    $b = Brush $color
    try { $graphics.FillPolygon($b,[Drawing.PointF[]]($path | ForEach-Object { [Drawing.PointF]::new($_[0],$_[1]) })) } finally { $b.Dispose() }
}
function Label([string]$message,[float]$x,[float]$y,[int]$size,[string]$color) {
    $font = [Drawing.Font]::new('Consolas',$size,[Drawing.GraphicsUnit]::Pixel)
    $b = Brush $color
    try { $graphics.DrawString($message,$font,$b,$x,$y) } finally { $font.Dispose(); $b.Dispose() }
}
function Rectangle([float]$x,[float]$y,[float]$width,[float]$height,[string]$color) {
    $b = Brush $color
    try { $graphics.FillRectangle($b,$x,$y,$width,$height) } finally { $b.Dispose() }
}

function Show-Katana([float]$center,[bool]$sheathed) {
    $saved = $graphics.Save()
    $graphics.TranslateTransform(132,$center)
    $graphics.ScaleTransform(3.4,3.4)
    $graphics.RotateTransform(-90)

    if ($sheathed) {
        Fill-Shape @(@(1.25,47),@(15.75,47),@(16.62,96),@(18.65,145),@(22.13,194),@(25.32,221),@(27.93,235),@(26.19,243),@(20.1,241),@(14.88,231),@(10.82,221),@(7.63,194),@(4.15,145),@(2.12,96)) '#45634e'
        Fill-Shape @(@(1.25,47),@(4.15,47),@(5.17,96),@(7.2,145),@(10.55,194),@(13.5,221),@(17.4,232),@(20.1,241),@(14.88,231),@(10.82,221),@(7.63,194),@(4.15,145),@(2.12,96)) '#78916f'
        Fill-Shape @(@(23.9,231),@(27.93,235),@(26.19,243),@(20.1,241),@(17.9,237),@(22.9,238)) '#ae9468'
    } else {
        Fill-Shape @(@(2.25,45),@(14.73,45),@(15.51,84),@(17.33,123),@(20.45,162),@(23.05,184),@(25.13,195),@(22.53,201),@(17.33,198),@(13.69,192),@(10.57,184),@(7.97,162),@(4.85,123),@(3.03,84)) '#9eb88d'
        Fill-Shape @(@(10.83,45),@(14.73,45),@(15.51,84),@(17.33,123),@(20.45,162),@(23.05,184),@(25.13,195),@(22.53,201),@(17.33,198),@(15.25,192),@(19.15,184),@(16.55,162),@(13.43,123),@(11.61,84)) '#e2f4c9'
    }

    Rectangle 3 -7 11 49 '#3c5546'
    Rectangle 3 -9 11 3 '#987c55'
    $wrap = [Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml('#aa8f62'),1.35)
    $clipGrip = $graphics.Save()
    $graphics.SetClip([Drawing.RectangleF]::new(3,-6,11,46))
    try {
        for ($y = -15; $y -lt 51; $y += 6) {
            $graphics.DrawLine($wrap,3,$y,14,($y + 11))
            $graphics.DrawLine($wrap,14,$y,3,($y + 11))
        }
    } finally { $graphics.Restore($clipGrip); $wrap.Dispose() }
    $guard = Brush '#c9ab70'
    try { $graphics.FillEllipse($guard,[Drawing.RectangleF]::new(0,40,17,7)) } finally { $guard.Dispose() }
    $graphics.Restore($saved)
}

try {
    $graphics.Clear([Drawing.ColorTranslator]::FromHtml('#14261e'))
    Rectangle 0 0 1120 7 '#8b8a70'
    Label 'HUSH / KATANA' 55 44 30 '#d7dfbc'
    Label 'DRAWN' 56 126 16 '#a8c3ac'
    Label 'SHEATHED' 56 332 16 '#a8c3ac'
    Rectangle 56 293 1008 1 '#4d6654'
    Show-Katana 220 $false
    Show-Katana 430 $true
    $assetDir = Join-Path (Split-Path -Parent $PSScriptRoot) 'assets'
    $bitmap.Save((Join-Path $assetDir 'hush-katana-v2.png'),[Drawing.Imaging.ImageFormat]::Png)
} finally { $graphics.Dispose(); $bitmap.Dispose() }
