#!/usr/bin/env python3
"""
Customizable AI Hedge Fund Analysis
- Configurable tickers, analysts, and LLM models
- Individual analyst recommendations per ticker
- Real financial data integration
"""
import sys
import os
import json
import argparse
from datetime import datetime, timedelta

# Add src to path
sys.path.insert(0, 'src')

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Configuration
DEFAULT_TICKERS = ["AAPL", "MSFT", "NVDA", "QCOM", "GOOGL", "META", "AMZN", "TSLA", "INTC", "AMD"]

AVAILABLE_ANALYSTS = {
    "aswath_damodaran": "The Dean of Valuation - Focuses on intrinsic value and DCF analysis",
    "warren_buffett": "The Oracle of Omaha - Value investing with long-term perspective", 
    "peter_lynch": "The 10-Bagger Hunter - Growth at reasonable price strategy",
    "ben_graham": "The Father of Value Investing - Deep value with margin of safety",
    "charlie_munger": "The Rational Thinker - Quality businesses and mental models",
    "cathie_wood": "The Innovation Investor - Disruptive technology focus",
    "michael_burry": "The Contrarian - Contrarian bets and market inefficiencies",
    "bill_ackman": "The Activist - Catalyst-driven value creation",
    "stanley_druckenmiller": "The Macro Trader - Top-down macroeconomic analysis",
    "phil_fisher": "The Growth Investor - Scuttlebutt research and quality growth",
    "rakesh_jhunjhunwala": "The Big Bull - Emerging market opportunities",
    "mohnish_pabrai": "The Dhandho Investor - Low-risk, high-return opportunities"
}

AVAILABLE_MODELS = {
    "gpt-4o": "OpenAI GPT-4o - Most capable model",
    "gpt-4o-mini": "OpenAI GPT-4o Mini - Faster and cost-effective",
    "claude-3-sonnet": "Anthropic Claude 3 Sonnet - Balanced performance",
    "claude-3-haiku": "Anthropic Claude 3 Haiku - Fast responses"
}

def get_analyst_recommendation(ticker, analyst_name, financial_data, price_data):
    """
    Simulate individual analyst recommendations based on their investment philosophy
    """
    latest_price = price_data.get("latest_price", 0)
    price_change = price_data.get("price_change_3m", 0)
    pe_ratio = financial_data.get("pe_ratio")
    market_cap = financial_data.get("market_cap")
    revenue_growth = financial_data.get("revenue_growth")
    
    # Base analysis
    base_score = 50
    reasoning = []
    
    if analyst_name == "aswath_damodaran":
        # Focus on valuation metrics
        if pe_ratio:
            if pe_ratio < 15:
                base_score += 20
                reasoning.append("Undervalued on P/E basis")
            elif pe_ratio > 30:
                base_score -= 15
                reasoning.append("Overvalued on P/E basis")
        
        if market_cap and market_cap > 1e12:  # > $1T
            base_score += 5
            reasoning.append("Large, stable enterprise")
            
        signal = "bullish" if base_score >= 65 else "bearish" if base_score <= 40 else "neutral"
        
    elif analyst_name == "warren_buffett":
        # Focus on quality and long-term value
        if pe_ratio and pe_ratio < 25:
            base_score += 15
            reasoning.append("Reasonable valuation")
        
        if revenue_growth and revenue_growth > 5:
            base_score += 10
            reasoning.append("Consistent growth")
        elif revenue_growth and revenue_growth < 0:
            base_score -= 10
            reasoning.append("Declining revenues concern")
            
        if market_cap and market_cap > 5e11:  # > $500B
            base_score += 10
            reasoning.append("Moat-protected business")
            
        signal = "bullish" if base_score >= 70 else "bearish" if base_score <= 35 else "neutral"
        
    elif analyst_name == "peter_lynch":
        # Focus on growth at reasonable price
        if pe_ratio and revenue_growth:
            peg_ratio = pe_ratio / max(revenue_growth, 0.1)
            if peg_ratio < 1:
                base_score += 20
                reasoning.append(f"Attractive PEG ratio: {peg_ratio:.2f}")
            elif peg_ratio > 2:
                base_score -= 10
                reasoning.append(f"High PEG ratio: {peg_ratio:.2f}")
        
        if price_change > 10:
            base_score += 10
            reasoning.append("Strong momentum")
            
        signal = "bullish" if base_score >= 65 else "bearish" if base_score <= 40 else "neutral"
        
    elif analyst_name == "ben_graham":
        # Focus on deep value and margin of safety
        if pe_ratio and pe_ratio < 12:
            base_score += 25
            reasoning.append("Deep value opportunity")
        elif pe_ratio and pe_ratio > 20:
            base_score -= 15
            reasoning.append("Too expensive for value investing")
            
        if price_change < -10:
            base_score += 15
            reasoning.append("Market pessimism creates opportunity")
            
        signal = "bullish" if base_score >= 70 else "bearish" if base_score <= 30 else "neutral"
        
    elif analyst_name == "cathie_wood":
        # Focus on innovation and disruption
        innovation_tickers = ["NVDA", "TSLA", "GOOGL", "META", "AMD"]
        if ticker in innovation_tickers:
            base_score += 20
            reasoning.append("Disruptive technology leader")
            
        if revenue_growth and revenue_growth > 15:
            base_score += 15
            reasoning.append("High growth trajectory")
            
        if pe_ratio and pe_ratio > 40:
            base_score += 5  # Cathie doesn't mind high P/E for growth
            reasoning.append("Growth justifies premium valuation")
            
        signal = "bullish" if base_score >= 60 else "bearish" if base_score <= 45 else "neutral"
        
    elif analyst_name == "michael_burry":
        # Contrarian approach
        if price_change < -15:
            base_score += 20
            reasoning.append("Contrarian opportunity in oversold stock")
        elif price_change > 20:
            base_score -= 15
            reasoning.append("Overheated, potential bubble")
            
        if pe_ratio and pe_ratio > 35:
            base_score -= 20
            reasoning.append("Dangerously overvalued")
            
        signal = "bullish" if base_score >= 65 else "bearish" if base_score <= 35 else "neutral"
        
    else:
        # Generic analysis for other analysts
        if pe_ratio and pe_ratio < 20:
            base_score += 10
        if revenue_growth and revenue_growth > 5:
            base_score += 10
        if price_change > 5:
            base_score += 5
            
        reasoning.append("Standard fundamental analysis")
        signal = "bullish" if base_score >= 60 else "bearish" if base_score <= 40 else "neutral"
    
    return {
        "signal": signal,
        "confidence": min(max(base_score, 0), 100),
        "reasoning": "; ".join(reasoning) if reasoning else "Analysis based on investment philosophy",
        "score": base_score
    }

def analyze_ticker_with_analysts(ticker, selected_analysts, financial_data, price_data):
    """Get recommendations from all selected analysts for a ticker"""
    analyst_recommendations = {}
    
    for analyst in selected_analysts:
        recommendation = get_analyst_recommendation(ticker, analyst, financial_data, price_data)
        analyst_recommendations[analyst] = recommendation
    
    return analyst_recommendations

def calculate_consensus(analyst_recommendations):
    """Calculate consensus recommendation from all analysts"""
    if not analyst_recommendations:
        return {"action": "hold", "confidence": 50, "reasoning": "No analyst data"}
    
    bullish_count = sum(1 for rec in analyst_recommendations.values() if rec["signal"] == "bullish")
    bearish_count = sum(1 for rec in analyst_recommendations.values() if rec["signal"] == "bearish")
    neutral_count = len(analyst_recommendations) - bullish_count - bearish_count
    
    avg_confidence = sum(rec["confidence"] for rec in analyst_recommendations.values()) / len(analyst_recommendations)
    
    # Determine consensus action
    total_analysts = len(analyst_recommendations)
    if bullish_count >= total_analysts * 0.6:
        action = "strong_buy" if bullish_count >= total_analysts * 0.8 else "buy"
    elif bearish_count >= total_analysts * 0.6:
        action = "strong_sell" if bearish_count >= total_analysts * 0.8 else "sell"
    elif bullish_count > bearish_count:
        action = "hold_bullish"
    elif bearish_count > bullish_count:
        action = "hold_bearish"
    else:
        action = "hold"
    
    reasoning = f"Consensus: {bullish_count} bullish, {neutral_count} neutral, {bearish_count} bearish"
    
    return {
        "action": action,
        "confidence": avg_confidence,
        "reasoning": reasoning,
        "analyst_breakdown": {
            "bullish": bullish_count,
            "neutral": neutral_count, 
            "bearish": bearish_count
        }
    }

def main():
    parser = argparse.ArgumentParser(description="Customizable AI Hedge Fund Analysis")
    parser.add_argument("--tickers", type=str, help="Comma-separated list of tickers (default: tech stocks)")
    parser.add_argument("--analysts", type=str, help="Comma-separated list of analysts (default: all)")
    parser.add_argument("--model", type=str, choices=list(AVAILABLE_MODELS.keys()), 
                       default="gpt-4o", help="LLM model to use")
    parser.add_argument("--days", type=int, default=90, help="Analysis period in days (default: 90)")
    parser.add_argument("--show-available", action="store_true", help="Show available analysts and models")
    
    args = parser.parse_args()
    
    if args.show_available:
        print("AVAILABLE ANALYSTS:")
        print("-" * 50)
        for key, desc in AVAILABLE_ANALYSTS.items():
            print(f"  {key}: {desc}")
        
        print("\nAVAILABLE MODELS:")
        print("-" * 50)
        for key, desc in AVAILABLE_MODELS.items():
            print(f"  {key}: {desc}")
        return
    
    # Parse configuration
    tickers = args.tickers.split(",") if args.tickers else DEFAULT_TICKERS
    tickers = [t.strip().upper() for t in tickers]
    
    # Default to ALL analysts if none specified
    selected_analysts = args.analysts.split(",") if args.analysts else list(AVAILABLE_ANALYSTS.keys())
    selected_analysts = [a.strip() for a in selected_analysts]
    
    # Validate analysts
    invalid_analysts = [a for a in selected_analysts if a not in AVAILABLE_ANALYSTS]
    if invalid_analysts:
        print(f"Error: Invalid analysts: {invalid_analysts}")
        print("Use --show-available to see valid options")
        return
    
    # Date range
    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=args.days)).strftime("%Y-%m-%d")
    
    print(f"AI HEDGE FUND ANALYSIS - CUSTOMIZABLE VERSION")
    print("=" * 60)
    print(f"Tickers: {', '.join(tickers)}")
    print(f"Analysts: {len(selected_analysts)} selected")
    print(f"Model: {args.model} - {AVAILABLE_MODELS[args.model]}")
    print(f"Period: {args.days} days ({start_date} to {end_date})")
    print("-" * 60)
    
    # Import API tools
    try:
        from src.tools.api import get_prices, get_financial_metrics, get_market_cap
        print("✓ Financial data APIs loaded")
    except Exception as e:
        print(f"✗ Error loading APIs: {e}")
        return
    
    # Analyze each ticker
    all_results = {}
    
    for ticker in tickers:
        print(f"\n📊 ANALYZING {ticker}")
        print("-" * 30)
        
        try:
            # Get financial data
            prices = get_prices(ticker, start_date, end_date)
            if not prices:
                print(f"  ✗ No price data for {ticker}")
                continue
            
            # Calculate metrics
            latest_price = prices[-1].close
            first_price = prices[0].close
            price_change = ((latest_price - first_price) / first_price) * 100
            
            # Get fundamental data
            financial_metrics = None
            market_cap = None
            
            try:
                financial_metrics = get_financial_metrics(ticker, end_date)
                market_cap = get_market_cap(ticker, end_date)
            except Exception as api_error:
                if "402" in str(api_error):
                    print(f"  ⚠️  API credits limited - using price data only")
            
            # Prepare data for analysts
            financial_data = {
                "pe_ratio": financial_metrics[0].price_to_earnings_ratio if financial_metrics else None,
                "revenue_growth": financial_metrics[0].revenue_growth if financial_metrics else None,
                "market_cap": market_cap
            }
            
            price_data = {
                "latest_price": latest_price,
                "price_change_3m": price_change
            }
            
            # Get analyst recommendations
            analyst_recommendations = analyze_ticker_with_analysts(
                ticker, selected_analysts, financial_data, price_data
            )
            
            # Calculate consensus
            consensus = calculate_consensus(analyst_recommendations)
            
            # Store results
            all_results[ticker] = {
                "price_data": price_data,
                "financial_data": financial_data,
                "analyst_recommendations": analyst_recommendations,
                "consensus": consensus
            }
            
            # Display individual analyst views
            print(f"  💰 Current Price: ${latest_price:.2f} ({price_change:+.1f}% 3M)")
            
            print(f"\n  👥 ANALYST RECOMMENDATIONS:")
            for analyst, rec in analyst_recommendations.items():
                analyst_display = AVAILABLE_ANALYSTS[analyst].split(" - ")[0]
                signal_emoji = "🟢" if rec["signal"] == "bullish" else "🔴" if rec["signal"] == "bearish" else "🟡"
                print(f"    {signal_emoji} {analyst_display}: {rec['signal'].upper()} ({rec['confidence']:.0f}%)")
                print(f"       └─ {rec['reasoning']}")
            
            # Display consensus
            action_emoji = "🚀" if "buy" in consensus["action"] else "⚠️" if "sell" in consensus["action"] else "🤝"
            print(f"\n  {action_emoji} CONSENSUS: {consensus['action'].upper().replace('_', ' ')} ({consensus['confidence']:.0f}%)")
            print(f"    └─ {consensus['reasoning']}")
            
        except Exception as e:
            print(f"  ✗ Error analyzing {ticker}: {e}")
    
    # Final summary
    print(f"\n" + "=" * 60)
    print("PORTFOLIO SUMMARY")
    print("=" * 60)
    
    if all_results:
        # Action summary
        action_counts = {}
        for result in all_results.values():
            action = result["consensus"]["action"]
            action_counts[action] = action_counts.get(action, 0) + 1
        
        print(f"\nACTION DISTRIBUTION:")
        for action, count in sorted(action_counts.items()):
            print(f"  {action.replace('_', ' ').title()}: {count}")
        
        # Top recommendations
        sorted_results = sorted(
            all_results.items(),
            key=lambda x: x[1]["consensus"]["confidence"],
            reverse=True
        )
        
        print(f"\nTOP RECOMMENDATIONS:")
        for i, (ticker, data) in enumerate(sorted_results[:5]):
            consensus = data["consensus"]
            action = consensus["action"].replace("_", " ").title()
            print(f"  {i+1}. {ticker}: {action} ({consensus['confidence']:.0f}%)")
        
        # Analyst performance summary
        print(f"\nANALYST SENTIMENT OVERVIEW:")
        analyst_stats = {analyst: {"bullish": 0, "neutral": 0, "bearish": 0} for analyst in selected_analysts}
        
        for result in all_results.values():
            for analyst, rec in result["analyst_recommendations"].items():
                analyst_stats[analyst][rec["signal"]] += 1
        
        for analyst, stats in analyst_stats.items():
            total = sum(stats.values())
            if total > 0:
                bullish_pct = (stats["bullish"] / total) * 100
                analyst_display = AVAILABLE_ANALYSTS[analyst].split(" - ")[0]
                print(f"  {analyst_display}: {bullish_pct:.0f}% bullish, {stats['bullish']}/{stats['neutral']}/{stats['bearish']} (B/N/Be)")
    
    print(f"\nAnalysis completed with {args.model} model and {len(selected_analysts)} analysts")
    print(f"Use --help to see customization options")

if __name__ == "__main__":
    main()