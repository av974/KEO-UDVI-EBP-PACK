$ErrorActionPreference = 'Stop'
New-Item -ItemType Directory -Force -Path evidence | Out-Null
$env:KEO_SMOKE = Join-Path $PWD.Path 'evidence/windows.png'
$exe = Join-Path $PWD.Path 'release/KEO-Guardrail-Windows.exe'
$proc = Start-Process -FilePath $exe -PassThru
if (-not $proc.WaitForExit(120000)) {
    $proc.Kill($true)
    throw 'Délai de lancement dépassé'
}
if ($proc.ExitCode -ne 0) { throw "Échec Electron ($($proc.ExitCode))" }
Add-Type -AssemblyName System.Drawing
$image = [System.Drawing.Image]::FromFile($env:KEO_SMOKE)
try {
    if ($image.Width -lt 300 -or $image.Height -lt 300) { throw 'Capture trop petite' }
    $colors = [Collections.Generic.HashSet[int]]::new()
    for ($x=0; $x -lt $image.Width; $x+=8) {
        for ($y=0; $y -lt $image.Height; $y+=8) {
            [void]$colors.Add($image.GetPixel($x,$y).ToArgb())
        }
    }
    if ($colors.Count -lt 8) { throw 'Écran vide' }
    Write-Output "Capture validée ($($image.Width) × $($image.Height))"
} finally { $image.Dispose() }
