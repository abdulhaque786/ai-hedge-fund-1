Write-Host "🚀 Starting AI Hedge Fund Final Analysis..." -ForegroundColor Cyan
Write-Host ""
.venv\Scripts\python.exe run_final_analysis.py
Write-Host ""
Write-Host "Press any key to continue..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")