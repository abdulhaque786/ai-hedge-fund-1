#!/usr/bin/env python3
"""
Simplified AI Hedge Fund execution without interactive dependencies
"""
import sys
import os
import json
from datetime import datetime, timedelta

# Add src to path
sys.path.insert(0, 'src')

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Core imports
from langchain_core.messages import HumanMessage
from langgraph.graph import END, StateGraph
from colorama import Fore, Style, init

# Import agents and utilities
from src.agents.portfolio_manager import portfolio_management_agent
from src.agents.risk_manager import risk_management_agent
from src.graph.state import AgentState
from src.utils.display import print_trading_output
from src.utils.progress import progress

# Import all analyst agents directly
from src.agents.aswath_damodaran import aswath_damodaran_agent
from src.agents.ben_graham import ben_graham_agent
from src.agents.bill_ackman import bill_ackman_agent
from src.agents.cathie_wood import cathie_wood_agent
from src.agents.charlie_munger import charlie_munger_agent
from src.agents.michael_burry import michael_burry_agent
from src.agents.phil_fisher import phil_fisher_agent
from src.agents.peter_lynch import peter_lynch_agent
from src.agents.stanley_druckenmiller import stanley_druckenmiller_agent
from src.agents.warren_buffett import warren_buffett_agent
from src.agents.rakesh_jhunjhunwala import rakesh_jhunjhunwala_agent
from src.agents.mohnish_pabrai import mohnish_pabrai_agent

init(autoreset=True)

def parse_hedge_fund_response(response):
    """Parses a JSON string and returns a dictionary."""
    try:
        return json.loads(response)
    except json.JSONDecodeError as e:
        print(f"JSON decoding error: {e}\nResponse: {repr(response)}")
        return None
    except TypeError as e:
        print(f"Invalid response type (expected string, got {type(response).__name__}): {e}")
        return None
    except Exception as e:
        print(f"Unexpected error while parsing response: {e}\nResponse: {repr(response)}")
        return None

def start(state: AgentState):
    """Initialize the workflow with the input message."""
    return state

def create_simple_workflow():
    """Create the workflow with all major analysts."""
    workflow = StateGraph(AgentState)
    workflow.add_node("start_node", start)

    # Add all major analyst nodes
    analysts = [
        ("aswath_damodaran_agent", aswath_damodaran_agent),
        ("ben_graham_agent", ben_graham_agent),
        ("bill_ackman_agent", bill_ackman_agent),
        ("cathie_wood_agent", cathie_wood_agent),
        ("charlie_munger_agent", charlie_munger_agent),
        ("michael_burry_agent", michael_burry_agent),
        ("phil_fisher_agent", phil_fisher_agent),
        ("peter_lynch_agent", peter_lynch_agent),
        ("stanley_druckenmiller_agent", stanley_druckenmiller_agent),
        ("warren_buffett_agent", warren_buffett_agent),
        ("rakesh_jhunjhunwala_agent", rakesh_jhunjhunwala_agent),
        ("mohnish_pabrai_agent", mohnish_pabrai_agent),
    ]
    
    for node_name, node_func in analysts:
        workflow.add_node(node_name, node_func)
        workflow.add_edge("start_node", node_name)

    # Add risk and portfolio management
    workflow.add_node("risk_management_agent", risk_management_agent)
    workflow.add_node("portfolio_manager", portfolio_management_agent)

    # Connect all analysts to risk management
    for node_name, _ in analysts:
        workflow.add_edge(node_name, "risk_management_agent")

    workflow.add_edge("risk_management_agent", "portfolio_manager")
    workflow.add_edge("portfolio_manager", END)

    workflow.set_entry_point("start_node")
    return workflow

def run_hedge_fund_simple(
    tickers: list[str],
    start_date: str,
    end_date: str,
    portfolio: dict,
    show_reasoning: bool = False,
    model_name: str = "gpt-4o",
    model_provider: str = "OpenAI",
):
    # Start progress tracking
    progress.start()

    try:
        # Create workflow
        workflow = create_simple_workflow()
        agent = workflow.compile()

        final_state = agent.invoke(
            {
                "messages": [
                    HumanMessage(
                        content="Make trading decisions based on the provided data.",
                    )
                ],
                "data": {
                    "tickers": tickers,
                    "portfolio": portfolio,
                    "start_date": start_date,
                    "end_date": end_date,
                    "analyst_signals": {},
                },
                "metadata": {
                    "show_reasoning": show_reasoning,
                    "model_name": model_name,
                    "model_provider": model_provider,
                },
            },
        )

        return {
            "decisions": parse_hedge_fund_response(final_state["messages"][-1].content),
            "analyst_signals": final_state["data"]["analyst_signals"],
        }
    finally:
        # Stop progress tracking
        progress.stop()

def main():
    # Configuration
    tickers = ["AAPL", "MSFT", "NVDA", "QCOM", "GOOGL", "META", "AMZN", "TSLA", "INTC", "AMD"]
    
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
    print(f"Selected Analysts: 12 major analysts")
    print(f"Model: GPT-4o (OpenAI)")
    print("-" * 60)
    
    try:
        # Run the hedge fund analysis
        result = run_hedge_fund_simple(
            tickers=tickers,
            start_date=start_date,
            end_date=end_date,
            portfolio=portfolio,
            show_reasoning=True,  # Show detailed reasoning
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