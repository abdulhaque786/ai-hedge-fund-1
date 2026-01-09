@echo off
echo 🏦 AI Hedge Fund Individual Analyst Performance Testing
echo =====================================================
echo.
echo Choose your testing option:
echo.
echo 1. Test Aswath Damodaran Only (Quick Test)
echo 2. Test All Analysts Individually (Complete Analysis)
echo.
set /p choice="Enter your choice (1 or 2): "

if "%choice%"=="1" (
    echo.
    echo 🎯 Testing Aswath Damodaran's Value Investing Strategy...
    echo ======================================================
    echo.
    .venv\Scripts\python test_aswath_damodaran.py
    echo.
    echo ✅ Aswath Damodaran analysis complete!
    echo Files created:
    echo   📋 aswath_damodaran_trades.csv
    echo   📊 aswath_damodaran_performance.csv
    echo   📈 aswath_damodaran_performance_analysis.png
) else if "%choice%"=="2" (
    echo.
    echo 🧪 Testing All 12 Analysts Individually...
    echo =========================================
    echo This will test each analyst separately and compare their performance.
    echo.
    .venv\Scripts\python test_individual_analysts.py
    echo.
    echo ✅ Complete analyst comparison finished!
    echo Files created:
    echo   📋 individual_analyst_performance.csv
    echo   📊 top_analysts_detailed_trades.csv
    echo   📈 individual_analyst_performance_comparison.png
    echo   📊 analyst_risk_return_analysis.png
) else (
    echo Invalid choice. Please run the script again and choose 1 or 2.
)

echo.
pause