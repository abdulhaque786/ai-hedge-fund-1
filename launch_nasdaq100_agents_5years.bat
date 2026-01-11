@echo off
echo 🏦 AI HEDGE FUND NASDAQ 100 - 17 AGENTS 5-YEAR ANALYSIS
echo ========================================================
echo.
echo 💰 Initial Capital: $1,000,000
echo 📅 Backtest Period: 5 years (20 quarters)
echo 📊 Portfolio: NASDAQ 100 stocks (50 tickers)
echo 🤖 Testing 17 investment agents
echo.
echo Starting analysis...
echo.

python test_nasdaq100_agents_5years.py

echo.
echo ✅ Analysis complete! Check the generated files:
echo    📊 nasdaq100_17agents_5year_performance.csv
echo    📋 nasdaq100_top5_agents_detailed_trades.csv
echo    📈 nasdaq100_17agents_5year_performance_comparison.png
echo    📊 nasdaq100_17agents_risk_return_analysis.png
echo.
pause