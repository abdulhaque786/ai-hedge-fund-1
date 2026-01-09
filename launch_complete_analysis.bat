@echo off
echo 🏦 AI Hedge Fund Complete Analysis Generator
echo ============================================
echo.
echo This will generate:
echo   ✅ trades.csv - Complete trade log with buy/sell/hold decisions
echo   ✅ analyst_analysis.csv - Detailed analyst confidence scores and weight calculations
echo   ✅ 5 Professional visualizations (PNG files)
echo.
echo 📊 Features:
echo   • Individual analyst confidence scores for each stock
echo   • Weight calculation methodology explained
echo   • Portfolio and cash balance tracking
echo   • Comprehensive performance analysis
echo.
echo Starting analysis...
echo.
.venv\Scripts\python generate_complete_analysis_enhanced.py
echo.
echo ✅ Analysis complete! Check the generated files:
echo   📋 trades.csv
echo   📊 analyst_analysis.csv
echo   📈 5 visualization PNG files
echo.
pause