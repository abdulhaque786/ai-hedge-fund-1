#!/usr/bin/env python3
"""
Direct execution of AI Hedge Fund without interactive prompts
"""
import sys
import os
from datetime import datetime, timedelta

# Add src to path
sys.path.insert(0, 'src')

# Try to import required modules
try:
    from src.main import run_hedge_fund, create_workflow
except ImportError as e:
    print(f"Missing dependency: {e}")
    print("Please install required packages:")
    print("pip install questionary python-dateutil")
    sys.exit(1)

def main():
    # Configuration
    tickers = ["AAPL", "MSFT", "NVDA", "QCOM", "GOOGL", "META", "AMZN", "TSLA", "INTC", "AMD"]
    
    # Use all available analysts
    selected_analysts = [
        "aswath_damodaran",
        "ben_graham", 
        "bill_ackman",
        "cathie_wood",
        "charlie_munger",
        "michael_burry",
        "mohnish_pabrai",
        "peter_lynch",
        "phil_fisher",
        "rakesh_jhunjhunwala",
        "stanley_druckenmiller",
        "warren_buffett"
    ]
    
    # Date range (last 3 months)
    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")
    
    # Portfolio setup
    initial_capital = 100000.0
    portfolio = {
        "cash": initial_capital,
        "margin_requirement": 0.0,
        "margin_used": 0.0,
        "positions": {
            ticker: {
                "long": 0,
                "short": 0,
                "long_cost_basis": 0.0,
                "short_cost_basis": 0.0,
                "short_margin_used": 0.0,
            }
            for ticker in tickers
        },
        "realized_gains": {
            ticker: {
                "long": 0.0,
                "short": 0.0,
            }
            for ticker in tickers
        },
    }
    
    print(f"Running AI Hedge Fund Analysis")
    print(f"Tickers: {', '.join(tickers)}")
    print(f"Date Range: {start_date} to {end_date}")
    print(f"Selected Analysts: {len(selected_analysts)} analysts")
    print(f"Model: GPT-4o (OpenAI)")
    print("-" * 60)
    
    # Create the workflow with selected analysts to avoid global app dependency
    workflow = create_workflow(selected_analysts)
    
    try:
        # Run the hedge fund analysis
        result = run_hedge_fund(
            tickers=tickers,
            start_date=start_date,
            end_date=end_date,
            portfolio=portfolio,
            show_reasoning=True,  # Show detailed reasoning
            selected_analysts=selected_analysts,
            model_name="gpt-4o",
            model_provider="OpenAI",
        )
        
        print("\n" + "="*60)
        print("ANALYSIS COMPLETE")
        print("="*60)
        
        # Display results
        if result and "decisions" in result:
            decisions = result["decisions"]
            print(f"\nTRADING DECISIONS:")
            print("-" * 40)
            
            for ticker, decision in decisions.items():
                action = decision.get("action", "hold")
                quantity = decision.get("quantity", 0)
                confidence = decision.get("confidence", 0)
                reasoning = decision.get("reasoning", "No reasoning provided")
                
                print(f"\n{ticker}:")
                print(f"  Action: {action.upper()}")
                print(f"  Quantity: {quantity}")
                print(f"  Confidence: {confidence:.1f}%")
                print(f"  Reasoning: {reasoning[:200]}...")
        
        if result and "analyst_signals" in result:
            analyst_signals = result["analyst_signals"]
            print(f"\nANALYST CONSENSUS:")
            print("-" * 40)
            
            for ticker in tickers:
                bullish_count = 0
                bearish_count = 0
                neutral_count = 0
                
                for agent_name, signals in analyst_signals.items():
                    if ticker in signals and "signal" in signals[ticker]:
                        signal = signals[ticker]["signal"].lower()
                        if signal == "bullish":
                            bullish_count += 1
                        elif signal == "bearish":
                            bearish_count += 1
                        elif signal == "neutral":
                            neutral_count += 1
                
                print(f"{ticker}: Bullish({bullish_count}) Bearish({bearish_count}) Neutral({neutral_count})")
        
    except Exception as e:
        print(f"Error running hedge fund analysis: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()