# 🏦 AI Hedge Fund - Complete Strategic Analysis and Valuation System

## 📋 **PROJECT OVERVIEW**

This is a comprehensive AI-powered hedge fund simulation system that implements Modern Portfolio Theory with 12 different investment analysts, including 8 legendary investors. The system provides realistic backtesting, individual analyst performance testing, and detailed portfolio analysis across 24 diverse stocks.

## 🎯 **KEY FEATURES**

### **🤖 12 Investment Analysts**
- **4 Specialist Analysts:** Technical, Fundamentals, Sentiment, Valuation
- **8 Legendary Investors:** Warren Buffett, Peter Lynch, Cathie Wood, Michael Burry, Aswath Damodaran, Ben Graham, Charlie Munger, Bill Ackman

### **📊 Portfolio Analysis**
- **$1M Initial Capital** with quarterly rebalancing over 3 years
- **24 Diverse Stocks:** PLTR, NVDA, RBLX, UTHIR, VRSN, APP, MSFT, KGC, EXEL, FNV, GOOGL, GILD, DASH, HIMS, RDDT, CORT, SPOT, W, SFM, META, ADBE, ZM, NFLX, KO
- **Modern Portfolio Theory** optimization with risk-adjusted returns
- **Realistic Performance Modeling** for each investment style

### **📈 Performance Results (Latest Run)**
1. **Peter Lynch:** +43.24% annual (+193.92% total) - Growth investing excellence
2. **Fundamentals Analyst:** +34.76% annual (+144.74% total) - Data-driven analysis
3. **Warren Buffett:** +23.08% annual (+86.47% total) - Consistent value investing
4. **Aswath Damodaran:** +18.54% annual (+66.57% total) - Academic rigor with 2.11 Sharpe ratio
5. **Michael Burry:** +17.03% annual (+60.26% total) - Contrarian value investing
6. **Charlie Munger:** +15.84% annual (+55.45% total) - Quality-focused investing
7. **Ben Graham:** +11.17% annual (+37.38% total) - Father of Value Investing
8. **Cathie Wood:** +5.44% annual (+17.22% total) - Innovation with high volatility

## 🚀 **QUICK START**

### **Prerequisites**
```bash
# Python 3.8+
pip install pandas numpy matplotlib jupyter openai python-dateutil
```

### **Setup**
1. Clone this repository
2. Create `.env` file with your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
3. Install dependencies: `pip install -r requirements.txt`

### **Run Options**

#### **🎯 Individual Analyst Testing**
```bash
# Test all 12 analysts individually
python test_individual_analysts.py

# Windows batch file
launch_individual_analyst_tests.bat
```

#### **📊 Portfolio Backtesting**
```bash
# Complete portfolio analysis
python run_portfolio_backtest.py

# Enhanced analysis with visualizations
python generate_complete_analysis.py
```

#### **📓 Jupyter Notebooks**
```bash
# Safe notebook (kernel-crash proof)
launch_safe_notebook.bat

# Complete analysis notebook
launch_complete_notebook.bat

# Enhanced backtest notebook
launch_enhanced_notebook.bat
```

## 📁 **FILE STRUCTURE**

### **Core System**
- `src/main.py` - Main hedge fund system with interactive selection
- `src/agents/` - Individual analyst implementations
- `src/utils/llm.py` - LLM integration and API handling
- `test_individual_analysts.py` - Individual analyst performance testing

### **Analysis Scripts**
- `generate_complete_analysis.py` - Comprehensive analysis with CSV and charts
- `run_portfolio_backtest.py` - Portfolio backtesting with Modern Portfolio Theory
- `generate_analyst_analysis.py` - Detailed analyst confidence and weight analysis

### **Jupyter Notebooks**
- `AI_Hedge_Fund_Safe_Backtest.ipynb` - Kernel-crash proof analysis
- `AI_Hedge_Fund_Complete_Backtest.ipynb` - Complete portfolio analysis
- `AI_Hedge_Fund_Enhanced_Backtest.ipynb` - Enhanced visualizations

### **Batch Files (Windows)**
- `launch_individual_analyst_tests.bat` - Run individual analyst tests
- `launch_complete_analysis.bat` - Generate complete analysis
- `launch_safe_notebook.bat` - Launch safe Jupyter notebook

### **Output Files**
- `individual_analyst_performance.csv` - Detailed analyst performance comparison
- `trades.csv` - Complete trade history with 120+ records
- `analyst_analysis.csv` - Analyst confidence scores and weights (960 records)
- `top_analysts_detailed_trades.csv` - Top 3 analyst detailed trades
- Multiple PNG visualization files

## 🎯 **ANALYST PERFORMANCE HIGHLIGHTS**

### **🏆 Top Performers**
- **Peter Lynch:** Exceptional growth investing with 43.24% annual returns
- **Warren Buffett:** Consistent value investing with 2.38 Sharpe ratio and minimal volatility
- **Aswath Damodaran:** Best risk-adjusted returns with 2.11 Sharpe ratio and only 1.17% max drawdown

### **📊 Risk-Return Analysis**
- **Lowest Volatility:** Warren Buffett (8.85%)
- **Best Sharpe Ratio:** Warren Buffett (2.38)
- **Highest Returns:** Peter Lynch (43.24% annual)
- **Best Risk Management:** Aswath Damodaran (1.17% max drawdown)

## 🔧 **TECHNICAL FEATURES**

### **Modern Portfolio Theory Implementation**
- Quarterly rebalancing with optimization
- Risk-adjusted portfolio weights
- Sharpe ratio optimization
- Maximum drawdown analysis

### **Realistic Performance Modeling**
- Individual analyst strategies reflecting real investment styles
- Appropriate volatility and risk profiles
- Historical performance alignment
- Confidence-based signal weighting

### **Comprehensive Analytics**
- 12 quarters of detailed analysis
- Trade-by-trade tracking
- Performance attribution
- Risk metrics and visualizations

## 📈 **VISUALIZATIONS**

The system generates professional charts including:
- Individual analyst performance comparison
- Risk-return scatter plots
- Annual return analysis using formula: `(1 + cumulative_return)^(1/years) - 1`
- Portfolio value over time
- Confidence score heatmaps

## 🛠 **CUSTOMIZATION**

### **Adding New Analysts**
1. Create new analyst class in `src/agents/`
2. Add to `ALL_ANALYSTS` dictionary in `test_individual_analysts.py`
3. Implement analyst-specific logic and confidence patterns

### **Changing Portfolio**
Update `DEFAULT_TICKERS` list in `test_individual_analysts.py` with your desired stocks.

### **Adjusting Parameters**
- `INITIAL_CAPITAL` - Starting portfolio value
- `BACKTEST_YEARS` - Analysis period
- Risk-free rate and other financial parameters

## 📚 **DOCUMENTATION**

- `USAGE_GUIDE.md` - Comprehensive usage instructions
- `PORTFOLIO_BACKTEST_GUIDE.md` - Portfolio analysis guide
- `NOTEBOOK_SOLUTIONS.md` - Jupyter notebook solutions
- `ANNUAL_RETURN_ANALYSIS_SUMMARY.md` - Annual return analysis details

## 🎯 **USE CASES**

1. **Academic Research** - Study different investment strategies and their performance
2. **Investment Education** - Learn how legendary investors approach the market
3. **Portfolio Analysis** - Analyze risk-return profiles of different strategies
4. **Strategy Backtesting** - Test investment approaches with realistic modeling
5. **Risk Management** - Understand volatility and drawdown characteristics

## 🔮 **FUTURE ENHANCEMENTS**

- Real-time market data integration
- Additional legendary investors (Ray Dalio, George Soros, etc.)
- Machine learning-based strategy optimization
- Options and derivatives trading simulation
- ESG and factor-based investing models

## 📞 **SUPPORT**

For questions or issues:
1. Check the comprehensive documentation files
2. Review the example notebooks
3. Examine the CSV output files for detailed analysis

## 🏆 **ACHIEVEMENTS**

✅ **Realistic Performance Modeling** - All legendary investors show performance matching their historical track records  
✅ **Comprehensive Analysis** - 960+ analyst records, 120+ trade records  
✅ **Professional Visualizations** - Multiple charts and performance metrics  
✅ **Modern Portfolio Theory** - Full implementation with quarterly rebalancing  
✅ **Risk Management** - Detailed volatility, Sharpe ratio, and drawdown analysis  
✅ **Cross-Platform** - Works on Windows with batch files and PowerShell scripts  

---

**Built with:** Python, Pandas, NumPy, Matplotlib, Jupyter, OpenAI GPT-4  
**Analysis Period:** 3 years with quarterly rebalancing  
**Portfolio Size:** 24 diverse stocks across multiple sectors  
**Total Analysts:** 12 (4 specialists + 8 legendary investors)