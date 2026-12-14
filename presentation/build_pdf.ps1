# Exports slides/index.html to Shabanov_Kamal_AI_Agentler_Teqdimat_.pdf with headless Chrome (or Edge).
# Run:  powershell -ExecutionPolicy Bypass -File presentation\build_pdf.ps1
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$browser = @(
  "C:\Program Files\Google\Chrome\Application\chrome.exe",
  "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1
$html = "file:///" + ((Join-Path $here "slides\index.html") -replace '\\', '/')
$pdf = Join-Path $here "Shabanov_Kamal_AI_Agentler_Teqdimat_.pdf"
# -Wait: Chrome is a GUI program, so PowerShell would not wait for it otherwise
Start-Process -FilePath $browser -Wait -ArgumentList @(
  "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=`"$pdf`"", $html)
Write-Host "PDF: $pdf"
