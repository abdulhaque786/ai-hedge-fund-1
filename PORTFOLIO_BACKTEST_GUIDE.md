# AI Hedge Fund Portfolio Backtesting System

## 🏦 Overview
Advanced portfolio backtesting system that implements Modern Portfolio Theory with AI analyst recommendations over a 3-year period with quarterly rebalancing.

## 💰 Key Features

### **Initial Setup**
- **$1,000,000 initial capital**
- **3-year backtesting period** (12 quarters)
- **Quarterly rebalancing** based on AI recommendations
- **Modern Portfolio Theory optimization**

### **AI Analysis**
- **4 Specialist Agents** (always included):
  - Technical Analyst - Chart patterns and momentum
  - Fundamentals Analyst - Financial metrics and ratios
  - Sentiment Analyst - Market sentiment and behavior
  - Valuation Analyst - DCF and intrinsic value models

- **12 Famous Investors** (optional selection):
  - Warren Buffett, Peter Lynch, Cathie Wood, etc.
  - Each brings their unique investment philosophy

### **Portfolio Optimization**
- **Risk-adjusted returns** based on analyst confidence
- **Diversification** across selected tickers
- **Dynamic rebalancing** every quarter
- **Cash management** for remaining funds

## 🚀 How to Run

### **Command Line**
```bash
.venv\Scripts\python.exe run_portfolio_backtest.py
```

### **Batch File**
```bash
.\run_backtest.bat
```

## 📊 Interactive Process

### **1. Ticker Selection**
```
Enter stock tickers for portfolio (comma-separated):
Default: AAPL,MSFT,NVDA,GOOGL,META,TSLA,AMZN
```
- Recommended: 5-10 tickers for proper diversification
- Can use any valid stock symbols

### **2. Analyst Team Selection**
```
🤖 Default Specialist Agents (Always Included):
   ✓ Technical Analyst
   ✓ Fundamentals Analyst  
   ✓ Sentiment Analyst
   ✓ Valuation Analyst

👥 Select Additional Famous Investors:
   □ Warren Buffett
   □ Peter Lynch
   □ Cathie Wood
   ... (9 more options)
```

### **3. LLM Model Selection**
```
Select LLM model:
» GPT-4o (Recommended)
  GPT-5
  Claude Sonnet 4
  ... (14 more options)
```

## 📈 Backtesting Process

### **Quarterly Analysis**
For each quarter (12 total):

1. **AI Recommendations**: Get buy/sell/hold signals from selected analysts
2. **Portfolio Optimization**: Apply Modern Portfolio Theory
3. **Trade Execution**: Rebalance portfolio based on optimized weights
4. **Performance Tracking**: Calculate returns and update capital

### **Example Quarter Output**
```
📈 Quarter 3: 2023-07-01 to 2023-09-30
  🤖 Getting AI recommendations...
  🎯 Portfolio weights: AAPL: 25.0%, MSFT: 20.0%, NVDA: 15.0%...
  📊 Executing trades...
  💼 Portfolio Value: $1,150,000.00
  💵 Cash: $50,000.00
  💰 Total Value: $1,200,000.00
  📈 Quarter Return: +8.50%
```

## 📊 Performance Metrics

### **Comprehensive Analysis**
```
💰 PERFORMANCE SUMMARY:
  Initial Capital:     $1,000,000.00
  Final Value:         $1,450,000.00
  Total Return:        +45.00%
  Annualized Return:   +13.50%
  Volatility:          18.50%
  Sharpe Ratio:        0.62
  Max Drawdown:        -12.30%
```

### **Quarterly Breakdown**
```
📈 QUARTERLY PERFORMANCE:
Quarter  End Date     Total Value     Return    Cash
Q1       2022-03-31   $1,080,000     +8.00%    $45,000
Q2       2022-06-30   $1,020,000     -5.56%    $52,000
Q3       2022-09-30   $1,150,000     +12.75%   $38,000
...
```

### **Final Portfolio Allocation**
```
🎯 FINAL PORTFOLIO ALLOCATION:
  AAPL: 1,250 shares @ $180.50 = $225,625.00
  MSFT: 650 shares @ $310.25 = $201,662.50
  NVDA: 400 shares @ $450.75 = $180,300.00
  ...
```

## 🧮 Modern Portfolio Theory Implementation

### **Optimization Algorithm**
1. **Expected Returns**: Based on analyst confidence and recommendations
2. **Risk Assessment**: Inverse relationship with analyst confidence
3. **Weight Calculation**: Risk-adjusted expected returns
4. **Constraints**: Minimum 5% allocation per position

### **Risk Management**
- **Diversification**: Spread risk across multiple assets
- **Dynamic Rebalancing**: Adjust to changing market conditions
- **Cash Buffer**: Maintain liquidity for opportunities

## 📋 Key Metrics Explained

### **Annualized Return**
- Compound annual growth rate over the backtesting period
- Accounts for compounding effects

### **Sharpe Ratio**
- Risk-adjusted return measure
- (Return - Risk-free rate) / Volatility
- Higher is better (>1.0 is excellent)

### **Maximum Drawdown**
- Largest peak-to-trough decline
- Measures worst-case scenario risk

### **Volatility**
- Standard deviation of quarterly returns
- Annualized measure of portfolio risk

## 🎯 Use Cases

### **Strategy Testing**
- Test different analyst combinations
- Compare various ticker portfolios
- Evaluate model performance

### **Risk Assessment**
- Understand portfolio volatility
- Measure maximum potential losses
- Assess risk-adjusted returns

### **Performance Benchmarking**
- Compare against market indices
- Evaluate AI vs. traditional strategies
- Optimize analyst selection

## 💡 Tips for Best Results

### **Ticker Selection**
- Choose 5-10 diverse stocks
- Include different sectors
- Consider market cap variety

### **Analyst Combination**
- Always include 4 specialists
- Add 2-4 famous investors
- Mix value and growth perspectives

### **Model Selection**
- GPT-4o recommended for accuracy
- Ensure sufficient API credits
- Consider model strengths

## ⚠️ Important Notes

### **Data Requirements**
- Requires 3+ years of historical data
- API credits for financial data
- Valid LLM API keys

### **Performance Considerations**
- Full backtest takes 10-15 minutes
- Quarterly analysis requires API calls
- Results depend on data quality

### **Limitations**
- Simulated trading (no slippage/fees)
- Historical data only
- Model-dependent results

## 🚀 Getting Started

1. **Ensure API Keys**: Valid OpenAI key in `.env` file
2. **Run System**: `.\run_backtest.bat`
3. **Select Portfolio**: Choose 5-10 diverse tickers
4. **Pick Analysts**: 4 specialists + 2-4 famous investors
5. **Choose Model**: GPT-4o recommended
6. **Review Results**: Analyze performance metrics

The system provides a comprehensive view of how AI-driven portfolio management would have performed over the past 3 years with quarterly rebalancing!