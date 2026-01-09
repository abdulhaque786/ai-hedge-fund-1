#!/usr/bin/env python3
"""
Demo AI Hedge Fund Analysis - Works without API keys using mock data
"""
import sys
import os
import json
from datetime import datetime
from dateutil.relativedelta import relativedelta

# Add src to path
sys.path.insert(0, 'src')

import questionary
from colorama import Fore, Style, init
from src.utils.analysts import ANALYST_ORDER

init(autoreset=True)

def get_specialist_analysts():
    """Get the 4 specialist analysts"""
    return [
        "technical_analyst",
        "fundamentals_analyst", 
        "sentiment_analyst",
        "valuation_analyst"
    ]

def get_famous_investors():
    """Get the 12 famous investor analysts"""
    specialist_keys = set(get_specialist_analysts())
    return [(display, key) for display, key in ANALYST_ORDER if key not in specialist_keys]

def generate_mock_analysis(ticker, analysts):
    """Generate realistic mock analysis for demonstration"""
    import random
    
    # Mock data for different tickers
    mock_data = {
        "AAPL": {"base_sentiment": "bullish", "volatility": 0.15},
        "MSFT": {"base_sentiment": "bullish", "volatility": 0.12},
        "NVDA": {"base_sentiment": "bullish", "volatility": 0.25},
        "GOOGL": {"base_sentiment": "neutral", "volatility": 0.18},
        "META": {"base_sentiment": "neutral", "volatility": 0.22},
        "TSLA": {"base_sentiment": "bearish", "volatility": 0.35},
        "AMZN": {"base_sentiment": "neutral", "volatility": 0.20},
        "QCOM": {"base_sentiment": "bullish", "volatility": 0.16},
        "INTC": {"base_sentiment": "bearish", "volatility": 0.18},
        "AMD": {"base_sentiment": "neutral", "volatility": 0.24},
    }
    
    ticker_data = mock_data.get(ticker, {"base_sentiment": "neutral", "volatility": 0.20})
    base_sentiment = ticker_data["base_sentiment"]
    
    analyst_signals = {}
    
    # Generate signals for each analyst
    for analyst in analysts:
        # Specialist analysts
        if analyst == "technical_analyst":
            signal = random.choice(["bullish", "bearish", "neutral"])
            confidence = random.uniform(70, 90)
            reasoning = f"Chart patterns show {signal} momentum with RSI at {random.randint(30, 70)}"
            
        elif analyst == "fundamentals_analyst":
            signal = base_sentiment if random.random() > 0.3 else random.choice(["bullish", "bearish", "neutral"])
            confidence = random.uniform(75, 95)
            reasoning = f"P/E ratio {random.uniform(15, 35):.1f}, revenue growth {random.uniform(-5, 25):.1f}%"
            
        elif analyst == "sentiment_analyst":
            signal = random.choice(["bullish", "bearish", "neutral"])
            confidence = random.uniform(60, 85)
            reasoning = f"Market sentiment {signal} based on social media and news analysis"
            
        elif analyst == "valuation_analyst":
            signal = "bearish" if base_sentiment == "bullish" else "bullish"  # Contrarian
            confidence = random.uniform(65, 85)
            reasoning = f"DCF analysis shows {signal} outlook with discount rate {random.uniform(8, 12):.1f}%"
            
        # Famous investors
        elif analyst == "warren_buffett":
            signal = "bullish" if ticker in ["AAPL", "MSFT"] else "neutral"
            confidence = random.uniform(80, 95)
            reasoning = "Quality business with strong moat and predictable cash flows"
            
        elif analyst == "peter_lynch":
            signal = "bullish" if ticker in ["NVDA", "MSFT"] else "neutral"
            confidence = random.uniform(75, 90)
            reasoning = "Strong growth story with understandable business model"
            
        elif analyst == "cathie_wood":
            signal = "bullish" if ticker in ["NVDA", "TSLA"] else "neutral"
            confidence = random.uniform(85, 95)
            reasoning = "Disruptive innovation leader with exponential growth potential"
            
        elif analyst == "michael_burry":
            signal = "bearish" if base_sentiment == "bullish" else "bullish"
            confidence = random.uniform(70, 85)
            reasoning = "Market inefficiency detected through contrarian analysis"
            
        else:
            # Default for other analysts
            signal = random.choice(["bullish", "bearish", "neutral"])
            confidence = random.uniform(60, 85)
            reasoning = f"Analysis based on {analyst.replace('_', ' ').title()} methodology"
        
        analyst_signals[f"{analyst}_agent"] = {
            "signal": signal.upper(),
            "confidence": confidence,
            "reasoning": reasoning
        }
    
    # Generate final decision based on consensus
    bullish_count = sum(1 for s in analyst_signals.values() if s["signal"] == "BULLISH")
    bearish_count = sum(1 for s in analyst_signals.values() if s["signal"] == "BEARISH")
    
    if bullish_count > bearish_count:
        action = "BUY"
        quantity = random.randint(50, 200)
    elif bearish_count > bullish_count:
        action = "SELL"
        quantity = random.randint(50, 150)
    else:
        action = "HOLD"
        quantity = 0
    
    avg_confidence = sum(s["confidence"] for s in analyst_signals.values()) / len(analyst_signals)
    
    decision = {
        "action": action,
        "quantity": quantity,
        "confidence": avg_confidence,
        "reasoning": f"Consensus from {len(analysts)} analysts: {bullish_count} bullish, {bearish_count} bearish"
    }
    
    return analyst_signals, decision

def main():
    print(f"{Fore.CYAN}{Style.BRIGHT}🚀 AI HEDGE FUND - DEMO ANALYSIS{Style.RESET_ALL}")
    print("=" * 60)
    print(f"{Fore.YELLOW}📝 Note: This is a demo version using mock data{Style.RESET_ALL}")
    print()
    
    # Get tickers from user
    default_tickers = "AAPL,MSFT,NVDA,QCOM,GOOGL,META,AMZN,TSLA,INTC,AMD"
    tickers_input = questionary.text(
        "Enter stock tickers (comma-separated):",
        default=default_tickers,
        instruction="Press Enter for default tech stocks, or type your own tickers"
    ).ask()
    
    if not tickers_input:
        print("\n\nInterrupt received. Exiting...")
        sys.exit(0)
    
    tickers = [ticker.strip().upper() for ticker in tickers_input.split(",")]
    print(f"\n📊 Analyzing tickers: {Fore.CYAN}{', '.join(tickers)}{Style.RESET_ALL}")
    
    # Default specialist agents
    specialist_analysts = get_specialist_analysts()
    print(f"\n🤖 {Fore.GREEN}Default Specialist Agents (Always Included):{Style.RESET_ALL}")
    for key in specialist_analysts:
        for display, analyst_key in ANALYST_ORDER:
            if analyst_key == key:
                print(f"   ✓ {Fore.GREEN}{display}{Style.RESET_ALL}")
                break
    
    # Select additional famous investors
    famous_investors = get_famous_investors()
    print(f"\n👥 {Fore.YELLOW}Select Additional Famous Investors:{Style.RESET_ALL}")
    
    additional_choices = questionary.checkbox(
        "Choose famous investors to add to your analysis team:",
        choices=[questionary.Choice(display, value=key) for display, key in famous_investors],
        instruction="\n\nInstructions: \n1. Press Space to select/unselect investors.\n2. Press 'a' to select/unselect all.\n3. Press Enter when done.\n",
    ).ask()
    
    if additional_choices is None:
        print("\n\nInterrupt received. Exiting...")
        sys.exit(0)
    
    # Combine analysts
    selected_analysts = specialist_analysts + additional_choices
    
    print(f"\n🎯 {Fore.WHITE}{Style.BRIGHT}Final Analysis Team ({len(selected_analysts)} analysts){Style.RESET_ALL}")
    print(f"\n🔄 Generating mock analysis...\n")
    
    # Generate analysis for each ticker
    all_results = {}
    all_signals = {}
    
    for ticker in tickers:
        print(f"📈 Analyzing {Fore.CYAN}{ticker}{Style.RESET_ALL}...")
        signals, decision = generate_mock_analysis(ticker, selected_analysts)
        all_signals[ticker] = signals
        all_results[ticker] = decision
    
    # Display results
    print(f"\n{Fore.WHITE}{Style.BRIGHT}📊 DETAILED ANALYSIS RESULTS{Style.RESET_ALL}")
    print("=" * 60)
    
    for ticker in tickers:
        print(f"\n{Fore.WHITE}{Style.BRIGHT}Analysis for {Fore.CYAN}{ticker}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{Style.BRIGHT}{'=' * 50}{Style.RESET_ALL}")
        
        # Individual analyst signals
        print(f"\n{Fore.WHITE}{Style.BRIGHT}AGENT ANALYSIS: [{Fore.CYAN}{ticker}{Style.RESET_ALL}]")
        
        signals = all_signals[ticker]
        for agent_key, signal_data in signals.items():
            agent_name = agent_key.replace("_agent", "").replace("_", " ").title()
            signal_type = signal_data["signal"]
            confidence = signal_data["confidence"]
            reasoning = signal_data["reasoning"]
            
            signal_color = {
                "BULLISH": Fore.GREEN,
                "BEARISH": Fore.RED,
                "NEUTRAL": Fore.YELLOW,
            }.get(signal_type, Fore.WHITE)
            
            print(f"  {Fore.CYAN}{agent_name:<20}{Style.RESET_ALL} | {signal_color}{signal_type:<8}{Style.RESET_ALL} | {Fore.WHITE}{confidence:6.1f}%{Style.RESET_ALL} | {reasoning}")
        
        # Trading decision
        decision = all_results[ticker]
        action = decision["action"]
        action_color = {
            "BUY": Fore.GREEN,
            "SELL": Fore.RED,
            "HOLD": Fore.YELLOW,
        }.get(action, Fore.WHITE)
        
        print(f"\n{Fore.WHITE}{Style.BRIGHT}TRADING DECISION: [{Fore.CYAN}{ticker}{Style.RESET_ALL}]")
        print(f"  Action: {action_color}{action}{Style.RESET_ALL}")
        print(f"  Quantity: {action_color}{decision['quantity']}{Style.RESET_ALL}")
        print(f"  Confidence: {Fore.WHITE}{decision['confidence']:.1f}%{Style.RESET_ALL}")
        print(f"  Reasoning: {Fore.WHITE}{decision['reasoning']}{Style.RESET_ALL}")
    
    print(f"\n{Fore.YELLOW}📝 This was a demo using mock data.{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}   To use real LLM analysis, get a valid OpenAI API key.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()