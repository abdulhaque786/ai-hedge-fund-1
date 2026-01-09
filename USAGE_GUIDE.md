# AI Hedge Fund Analysis - Usage Guide

## Overview
This AI hedge fund system provides customizable stock analysis with multiple investment experts (analysts) and real financial data integration.

## Quick Start

### 1. Interactive Mode (RECOMMENDED) 🎮
```bash
.venv\Scripts\python.exe src\main.py --tickers AAPL,MSFT,NVDA,QCOM,GOOGL,META,AMZN,TSLA,INTC,AMD
```
- **Interactive analyst selection** with spacebar and 'a' for select all
- **Interactive LLM model selection** with arrow keys
- **16 AI analysts available** (12 famous investors + 4 specialists)
- **17 LLM models** including Grok 4, GPT-5, Claude, DeepSeek
- **Individual analyst recommendations** for each ticker with reasoning
- **Real-time selection interface** - just like you requested!

#### What You'll See:
1. **Analyst Selection Interface:**
   ```
   ? Select your AI analysts. Instructions:
   1. Press Space to select/unselect analysts.
   2. Press 'a' to select/unselect all.
   3. Press Enter when done to run the hedge fund.
   
   ● Aswath Damodaran
   ● Ben Graham  
   ● Bill Ackman
   ● Cathie Wood
   ● Charlie Munger
   ● Michael Burry
   » ● Mohnish Pabrai
   ● Peter Lynch
   ● Phil Fisher
   ● Rakesh Jhunjhunwala
   ● Stanley Druckenmiller
   ● Warren Buffett
   ● Technical Analyst
   ● Fundamentals Analyst
   ● Sentiment Analyst
   ● Valuation Analyst
   ```

2. **LLM Model Selection Interface:**
   ```
   ? Select your LLM model: (Use arrow keys)
   » Grok 4
     GPT-5
     GPT-5 mini
     GPT-5 nano
     GPT-4o
     Claude Haiku 3.5
     Claude Sonnet 4
     Claude Opus 4.1
     DeepSeek R1
     DeepSeek V3
     Gemini 2.5 Flash
     Gemini 2.5 Pro
     GLM-4.5 Air
     GLM-4.5
     Qwen 3 (235B) Thinking
     GigaChat-2-Max
     Azure Open AI Deployment
   ```

### 2. Super Simple Analysis (All Analysts by Default)
```bash
python run_simple.py AAPL,MSFT,NVDA,TSLA
```
- Just specify tickers, everything else is automatic
- **Uses ALL 12 analysts by default**
- GPT-4o model, 90-day period

### 3. Basic Analysis (All Analysts by Default)
```bash
python run_customizable_analysis.py
```
- Analyzes 10 tech stocks
- **Uses ALL 12 analysts by default**
- GPT-4o model
- 90-day analysis period

### 4. Custom Tickers and Analysts
```bash
python run_customizable_analysis.py \
  --tickers "AAPL,MSFT,NVDA,TSLA" \
  --analysts "warren_buffett,peter_lynch,cathie_wood" \
  --model gpt-4o-mini
```

### 5. Using Predefined Configurations
```bash
# List available configurations
python run_config_analysis.py --list-configs

# Run specific configuration
python run_config_analysis.py --config tech_focus
python run_config_analysis.py --config value_investing
python run_config_analysis.py --config growth_focus
```

## Available Options

### Analysts (16 Available) 🧠
**Famous Investors (12):**
- **warren_buffett**: Value investing with long-term perspective
- **peter_lynch**: Growth at reasonable price strategy
- **aswath_damodaran**: Intrinsic value and DCF analysis
- **ben_graham**: Deep value with margin of safety
- **charlie_munger**: Quality businesses and mental models
- **cathie_wood**: Disruptive technology focus
- **michael_burry**: Contrarian bets and market inefficiencies
- **bill_ackman**: Catalyst-driven value creation
- **stanley_druckenmiller**: Top-down macroeconomic analysis
- **phil_fisher**: Scuttlebutt research and quality growth
- **rakesh_jhunjhunwala**: Emerging market opportunities
- **mohnish_pabrai**: Low-risk, high-return opportunities

**Specialist Analysts (4):**
- **technical_analyst**: Chart patterns and market trends
- **fundamentals_analyst**: Financial statements and economic indicators
- **sentiment_analyst**: Market sentiment and investor behavior
- **valuation_analyst**: Company valuation models and metrics

### Models (17 Available) 🤖
**Latest Models:**
- **grok-4**: xAI's most advanced model
- **gpt-5**: OpenAI's next-generation model
- **gpt-5-mini**: Faster GPT-5 variant
- **gpt-5-nano**: Lightweight GPT-5 variant
- **gpt-4o**: Most capable current OpenAI model
- **claude-haiku-3.5**: Fast Anthropic model
- **claude-sonnet-4**: Balanced Claude model
- **claude-opus-4.1**: Most capable Claude model
- **deepseek-r1**: Advanced reasoning model
- **deepseek-v3**: Latest DeepSeek model
- **gemini-2.5-flash**: Fast Google model
- **gemini-2.5-pro**: Advanced Google model
- **glm-4.5-air**: Lightweight GLM model
- **glm-4.5**: Full GLM model
- **qwen-3-235b-thinking**: Large reasoning model
- **gigachat-2-max**: Advanced Russian model
- **azure-openai**: Custom Azure deployment

### Command Line Options
```bash
--tickers TICKERS       # Comma-separated list of stock symbols
--analysts ANALYSTS     # Comma-separated list of analyst names
--model MODEL          # LLM model to use
--days DAYS            # Analysis period in days (default: 90)
--show-available       # Show all available analysts and models
```

## Predefined Configurations

### 1. Default Configuration
- **Tickers**: AAPL, MSFT, NVDA, QCOM, GOOGL, META, AMZN, TSLA, INTC, AMD
- **Analysts**: ALL 12 analysts (aswath_damodaran, warren_buffett, peter_lynch, ben_graham, charlie_munger, cathie_wood, michael_burry, bill_ackman, stanley_druckenmiller, phil_fisher, rakesh_jhunjhunwala, mohnish_pabrai)
- **Model**: gpt-4o
- **Period**: 90 days

### 2. Comprehensive Configuration (Same as Default)
- **Tickers**: AAPL, MSFT, NVDA, QCOM, GOOGL, META, AMZN, TSLA, INTC, AMD
- **Analysts**: ALL 12 analysts
- **Model**: gpt-4o
- **Period**: 90 days

### 3. Tech Focus
- **Tickers**: AAPL, MSFT, NVDA, GOOGL, META, TSLA
- **Analysts**: cathie_wood, peter_lynch, aswath_damodaran
- **Model**: gpt-4o-mini
- **Period**: 60 days

### 4. Value Investing
- **Tickers**: AAPL, MSFT, INTC, QCOM
- **Analysts**: warren_buffett, ben_graham, charlie_munger, aswath_damodaran
- **Model**: claude-3-sonnet
- **Period**: 180 days

### 5. Growth Focus
- **Tickers**: NVDA, TSLA, META, GOOGL, AMD
- **Analysts**: cathie_wood, peter_lynch, phil_fisher
- **Model**: gpt-4o
- **Period**: 90 days

### 6. Contrarian
- **Tickers**: INTC, META, TSLA
- **Analysts**: michael_burry, bill_ackman, stanley_druckenmiller
- **Model**: claude-3-haiku
- **Period**: 120 days

## Output Explanation

### Individual Analyst Recommendations
Each analyst provides:
- **Signal**: Bullish 🟢, Neutral 🟡, or Bearish 🔴
- **Confidence**: 0-100% score
- **Reasoning**: Investment rationale based on their philosophy

### Consensus Recommendation
- **Action**: Strong Buy, Buy, Hold, Sell, Strong Sell
- **Confidence**: Average of all analyst confidences
- **Breakdown**: Count of bullish/neutral/bearish analysts

### Portfolio Summary
- Action distribution across all stocks
- Top recommendations ranked by confidence
- Analyst sentiment overview

## Examples

### Example 1: Tech Growth Analysis
```bash
python run_customizable_analysis.py \
  --tickers "NVDA,AMD,GOOGL,META" \
  --analysts "cathie_wood,peter_lynch" \
  --model gpt-4o \
  --days 60
```

### Example 2: Value Investing Focus
```bash
python run_customizable_analysis.py \
  --tickers "AAPL,MSFT,INTC" \
  --analysts "warren_buffett,ben_graham,charlie_munger" \
  --model claude-3-sonnet \
  --days 180
```

### Example 3: Using Configuration with Override
```bash
python run_config_analysis.py \
  --config value_investing \
  --override-tickers "AAPL,GOOGL,MSFT"
```

## Customizing Configurations

Edit `analysis_config.json` to add your own configurations:

```json
{
  "my_custom_config": {
    "tickers": ["AAPL", "MSFT", "GOOGL"],
    "analysts": ["warren_buffett", "aswath_damodaran"],
    "model": "gpt-4o",
    "days": 120
  }
}
```

## Data Sources

The system uses:
- **Financial Datasets API** for real-time price and fundamental data
- **Price Analysis**: 3-month returns, volatility calculations
- **Fundamental Analysis**: P/E ratios, revenue growth, market cap
- **Technical Analysis**: Price momentum and trend analysis

## Limitations

- API credits may limit the number of stocks analyzed
- Some fundamental data may not be available for all stocks
- Analysis is based on quantitative factors and simulated analyst philosophies
- Real-time data depends on API availability

## Tips for Best Results

1. **Choose Complementary Analysts**: Mix value and growth perspectives
2. **Adjust Time Periods**: Use longer periods (180+ days) for value analysis
3. **Consider Market Conditions**: Contrarian analysts work better in volatile markets
4. **Review Individual Reasoning**: Don't just look at consensus, understand why each analyst thinks differently
5. **Use Appropriate Models**: GPT-4o for complex analysis, GPT-4o-mini for speed

## Troubleshooting

### API Credit Issues
- Some tickers may fail with "402 Insufficient credits" error
- The system will continue with available data
- Consider using fewer tickers or cached data

### Missing Dependencies
- Run: `pip install questionary rich tabulate`
- Ensure all langchain packages are installed

### Configuration Errors
- Check JSON syntax in `analysis_config.json`
- Verify analyst names match exactly (use `--show-available`)
- Ensure ticker symbols are valid