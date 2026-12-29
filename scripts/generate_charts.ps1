Add-Type -AssemblyName System.Drawing

$outDir = "C:\Users\harsh\Documents\TP\Mit\portfolio_staging\11-quant-finance-efficient-frontier-wacc-dcf\assets\charts"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function New-Canvas {
    param([int]$W = 1280, [int]$H = 720)
    $bmp = New-Object System.Drawing.Bitmap($W, $H)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.Clear([System.Drawing.Color]::White)
    return @{ Bmp = $bmp; G = $g }
}

$fontTitle    = New-Object System.Drawing.Font("Segoe UI", 20, [System.Drawing.FontStyle]::Bold)
$fontSubtitle = New-Object System.Drawing.Font("Segoe UI", 11, [System.Drawing.FontStyle]::Regular)
$fontAxis     = New-Object System.Drawing.Font("Segoe UI", 10, [System.Drawing.FontStyle]::Bold)
$fontLabel    = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Regular)
$fontVal      = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Bold)
$fontFoot     = New-Object System.Drawing.Font("Segoe UI", 8.5, [System.Drawing.FontStyle]::Italic)

$brushNavy  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(29, 78, 216))
$brushTeal  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(13, 148, 136))
$brushAmber = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(217, 119, 6))
$brushRed   = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(220, 38, 38))
$brushDark  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(15, 23, 42))
$brushMuted = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(71, 85, 105))
$brushCard  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(248, 250, 252))

$penGrid = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(226, 232, 240), 1)
$penAxis = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(100, 116, 139), 1.5)
$penNavy = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(29, 78, 216), 3.5)

$sfCenter = New-Object System.Drawing.StringFormat; $sfCenter.Alignment = [System.Drawing.StringAlignment]::Center
$sfRight  = New-Object System.Drawing.StringFormat; $sfRight.Alignment  = [System.Drawing.StringAlignment]::Far

# ==============================================================================
# CHART 1: 2-Asset Markowitz Efficient Frontier (Nifty 50 + Gold)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Markowitz Efficient Frontier: Nifty 50 + Gold (21-Year Series)', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Low cross-asset correlation (r = +0.1825) cuts monthly volatility by 31.6% at the GMV portfolio (37.5% Nifty / 62.5% Gold)', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1200; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$minX = 3.8; $maxX = 6.2; $minY = 11.2; $maxY = 13.0
function Map-RX($v) { return [float]($left + (($v - $minX) / ($maxX - $minX)) * $plotW) }
function Map-RY($v) { return [float]($bottom - (($v - $minY) / ($maxY - $minY)) * $plotH) }

foreach ($vx in @(4.0, 4.5, 5.0, 5.5, 6.0)) {
    $px = Map-RX $vx
    $g.DrawLine($penGrid, $px, $top, $px, $bottom)
    $g.DrawString("$($vx.ToString('0.0'))%", $fontLabel, $brushMuted, $px, $bottom + 10, $sfCenter)
}
foreach ($vy in @(11.5, 12.0, 12.5, 13.0)) {
    $py = Map-RY $vy
    $g.DrawLine($penGrid, $left, $py, $right, $py)
    $g.DrawString("$($vy.ToString('0.0'))%", $fontLabel, $brushMuted, $left - 10, $py - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$rn = 0.128200; $rg = 0.113907; $sn = 0.059675; $sg = 0.048450; $cov = 0.00052772
[System.Drawing.PointF[]]$pts = @()
for ($i = 0; $i -le 40; $i++) {
    $w = $i / 40.0; $wg = 1.0 - $w
    $ret = ($w * $rn + $wg * $rg) * 100.0
    $sd  = [math]::Sqrt($w*$w*$sn*$sn + $wg*$wg*$sg*$sg + 2*$w*$wg*$cov) * 100.0
    $pts += New-Object System.Drawing.PointF((Map-RX $sd), (Map-RY $ret))
}
$g.DrawLines($penNavy, $pts)

# Highlight 4 key portfolios
$marks = @(
    @(4.845, 11.391, $brushAmber, '100% Gold (4.84% risk, 11.39% ret)', 14, 6),
    @(4.081, 11.927, $brushTeal,  'GMV: 37.5% Nifty / 62.5% Gold (4.08% risk)', 16, -6),
    @(4.129, 12.048, $brushRed,   'Max Sharpe: 46% Nifty / 54% Gold (SR = 0.388)', 16, -24),
    @(5.968, 12.820, $brushNavy,  '100% Nifty 50 (5.97% risk, 12.82% ret)', -245, -24)
)
foreach ($m in $marks) {
    $px = Map-RX $m[0]; $py = Map-RY $m[1]
    $g.FillEllipse($m[2], $px - 7, $py - 7, 14, 14)
    $g.DrawString($m[3], $fontVal, $m[2], ($px + $m[4]), ($py + $m[5]))
}
$g.DrawString('Portfolio Monthly Volatility — Std. Dev (%)', $fontAxis, $brushDark, [float](($left+$right)/2), $bottom + 36, $sfCenter)
$g.DrawString('Source: Verified 21-Year Nifty 50 & Gold Historical Data Excel Model (RRI, STDEV.P, COVARIANCE.P).', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "01_markowitz_efficient_frontier.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 2: Diversification Risk Reduction Comparison
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Portfolio Risk Reduction: Standalone Assets vs. Optimal Blends', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Monthly volatility drops from 5.97% (100% Nifty) to 4.08% (GMV) — a 31.6% reduction via low-correlation Gold allocation', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1200; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$maxY = 7.0
for ($v = 0; $v -le 7; $v += 1) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString("$v.0%", $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$pbars = @(
    @('100% Nifty 50', 5.97, 'Ret: 12.82%', $brushNavy),
    @('100% Gold',     4.84, 'Ret: 11.39%', $brushAmber),
    @('50/50 Blend',   4.17, 'Ret: 12.11%', $brushMuted),
    @('Max Sharpe (46/54)', 4.13, 'Ret: 12.05%', $brushRed),
    @('GMV (37.5/62.5)',    4.08, 'Ret: 11.93%', $brushTeal)
)
$slot = $plotW / $pbars.Count
for ($i = 0; $i -lt $pbars.Count; $i++) {
    $cx = $left + ($i + 0.5) * $slot
    $bh = ($pbars[$i][1] / $maxY) * $plotH
    $g.FillRectangle($pbars[$i][3], [float]($cx - 52), [float]($bottom - $bh), [float]104, [float]$bh)
    $g.DrawString("$($pbars[$i][1].ToString('0.00'))%", $fontVal, $pbars[$i][3], [float]$cx, [float]($bottom - $bh - 36), $sfCenter)
    $g.DrawString($pbars[$i][2], $fontLabel, $brushMuted, [float]$cx, [float]($bottom - $bh - 18), $sfCenter)
    $g.DrawString($pbars[$i][0], $fontAxis, $brushDark, [float]$cx, $bottom + 14, $sfCenter)
}
$g.DrawString('Source: src/quant_finance_engine.py (long-only Markowitz optimization).', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "02_diversification_risk_reduction.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 3: CAPM Cost of Equity (Ke), After-Tax Debt (Kd) & WACC (3 Cases)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Corporate Cost of Capital: CAPM Ke, After-Tax Kd & Blended WACC', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Higher equity beta (1.2 -> 2.5) sharply lifts Ke, while debt tax shields keep Kd low across all 3 corporate cases', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1200; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$maxY = 40.0
for ($v = 0; $v -le 40; $v += 10) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString("$v%", $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$cases = @(
    @("Case 1: GCP Balanced`n(Beta 1.2, 67/33 Eq/Debt)", 13.20, 7.00, 11.13),
    @("Case 2: High-Beta Growth`n(Beta 1.8, 74/26 Eq/Debt)", 24.80, 7.20, 20.24),
    @("Case 3: Leveraged Industrial`n(Beta 2.5, 41/59 Eq/Debt)", 34.50, 9.10, 19.43)
)
$cSlot = $plotW / 3.0; $bw = 64
for ($i = 0; $i -lt 3; $i++) {
    $cx = $left + ($i + 0.5) * $cSlot
    $hKe = ($cases[$i][1] / $maxY) * $plotH
    $hKd = ($cases[$i][2] / $maxY) * $plotH
    $hWa = ($cases[$i][3] / $maxY) * $plotH

    $g.FillRectangle($brushNavy, [float]($cx - $bw - 38), [float]($bottom - $hKe), [float]$bw, [float]$hKe)
    $g.FillRectangle($brushTeal, [float]($cx - 32),       [float]($bottom - $hKd), [float]$bw, [float]$hKd)
    $g.FillRectangle($brushAmber,[float]($cx + 38),       [float]($bottom - $hWa), [float]$bw, [float]$hWa)

    $g.DrawString(("{0:F1}%" -f [double]$cases[$i][1]), $fontVal, $brushNavy,  [float]($cx - $bw/2 - 38), [float]($bottom - $hKe - 22), $sfCenter)
    $g.DrawString(("{0:F1}%" -f [double]$cases[$i][2]), $fontVal, $brushTeal,  [float]($cx),              [float]($bottom - $hKd - 22), $sfCenter)
    $g.DrawString(("{0:F2}%" -f [double]$cases[$i][3]), $fontVal, $brushAmber, [float]($cx + $bw/2 + 38), [float]($bottom - $hWa - 22), $sfCenter)
    $g.DrawString($cases[$i][0], $fontAxis, $brushDark, [float]$cx, $bottom + 10, $sfCenter)
}
$g.FillRectangle($brushNavy, 740, 96, 16, 14);  $g.DrawString('Cost of Equity (Ke)', $fontAxis, $brushDark, 762, 93)
$g.FillRectangle($brushTeal, 920, 96, 16, 14);  $g.DrawString('After-Tax Debt (Kd)', $fontAxis, $brushDark, 942, 93)
$g.FillRectangle($brushAmber, 1100, 96, 16, 14); $g.DrawString('WACC', $fontAxis, $brushDark, 1122, 93)
$g.DrawString('Source: Verified WACC.xlsx & Financial Modelling.xlsx corporate finance cases.', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "03_capm_wacc_corporate_cases.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 4: DCF Valuation Sensitivity Across WACC Rates (Base g = 4.5%)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('5-Year DCF Intrinsic Value Sensitivity Across Discount Rates', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Base FCFF = Rs 120 Cr (12% growth), Terminal g = 4.5%, Net Debt = Rs 200 Cr, 2 Cr shares — WACC shifts drive valuation swing', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1200; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$waccs = @(0.095, 0.105, 0.1113, 0.120, 0.130)
$vals = @()
foreach ($w in $waccs) {
    $fcff = 120.0; $pvSum = 0.0
    for ($t = 1; $t -le 5; $t++) { $fcff *= 1.12; $pvSum += $fcff / [math]::Pow(1.0 + $w, $t) }
    $tv = ($fcff * 1.045) / ($w - 0.045)
    $ev = $pvSum + $tv / [math]::Pow(1.0 + $w, 5)
    $vals += (($ev - 200.0) / 2.0)
}
$maxY = 2000.0
for ($v = 0; $v -le 2000; $v += 400) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString("Rs $($v.ToString('N0'))", $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$slot = $plotW / $waccs.Count
for ($i = 0; $i -lt $waccs.Count; $i++) {
    $cx = $left + ($i + 0.5) * $slot
    $bh = ($vals[$i] / $maxY) * $plotH
    $br = if ($i -eq 2) { $brushTeal } else { $brushNavy }
    $g.FillRectangle($br, [float]($cx - 50), [float]($bottom - $bh), [float]100, [float]$bh)
    $g.DrawString("Rs $([math]::Round($vals[$i]).ToString('N0'))", $fontVal, $br, [float]$cx, [float]($bottom - $bh - 24), $sfCenter)
    $lbl = if ($i -eq 2) { "WACC 11.13%`n(Base Case)" } else { "WACC " + ("{0:F1}%" -f ([double]$waccs[$i] * 100.0)) }
    $g.DrawString($lbl, $fontAxis, $brushDark, [float]$cx, $bottom + 10, $sfCenter)
}
$g.DrawString('Source: src/quant_finance_engine.py (5-year FCFF + Gordon Growth Terminal Value DCF engine).', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "04_dcf_wacc_sensitivity.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

Write-Output "Generated 4 Quant Finance charts successfully in $outDir"
