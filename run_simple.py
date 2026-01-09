#!/usr/bin/env python3
"""
Simple AI Hedge Fund Analysis - All Analysts by Default
Just specify tickers, everything else uses smart defaults
"""
import sys
import subprocess

def main():
    if len(sys.argv) < 2:
        print("Usage: python run_simple.py TICKER1,TICKER2,TICKER3...")
        print("Example: python run_simple.py AAPL,MSFT,NVDA")
        print("Note: Uses ALL 12 analysts by default with GPT-4o model")
        return
    
    tickers = sys.argv[1]
    
    print(f"🚀 Running AI Hedge Fund Analysis")
    print(f"📊 Tickers: {tickers}")
    print(f"👥 Using ALL 12 analysts")
    print(f"🤖 Model: GPT-4o")
    print(f"📅 Period: 90 days")
    print("-" * 50)
    
    # Run the full analysis with all analysts
    cmd = [
        "python", "run_customizable_analysis.py",
        "--tickers", tickers,
        "--model", "gpt-4o"
        # No --analysts specified = uses all analysts by default
    ]
    
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running analysis: {e}")
    except FileNotFoundError:
        print("Error: run_customizable_analysis.py not found")

if __name__ == "__main__":
    main()