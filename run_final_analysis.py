#!/usr/bin/env python3
"""
Final AI Hedge Fund Analysis - Interactive version with default specialist agents
"""
import sys
import os
import argparse
from datetime import datetime
from dateutil.relativedelta import relativedelta

# Add src to path
sys.path.insert(0, 'src')

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

import questionary
from colorama import Fore, Style, init
from langchain_core.messages import HumanMessage
from langgraph.graph import END, StateGraph

from src.agents.portfolio_manager import portfolio_management_agent
from src.agents.risk_manager import risk_management_agent
from src.graph.state import AgentState
from src.utils.display import print_trading_output
from src.utils.analysts import ANALYST_ORDER, get_analyst_nodes
from src.utils.progress import progress
from src.llm.models import LLM_ORDER, OLLAMA_LLM_ORDER, get_model_info, ModelProvider
from src.utils.ollama import ensure_ollama_and_model
import json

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

def run_hedge_fund(
    tickers: list[str],
    start_date: str,
    end_date: str,
    portfolio: dict,
    show_reasoning: bool = False,
    selected_analysts: list[str] = [],
    model_name: str = "gpt-4o",
    model_provider: str = "OpenAI",
):
    # Start progress tracking
    progress.start()

    try:
        # Create a new workflow with selected analysts
        workflow = create_workflow(selected_analysts)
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

def start(state: AgentState):
    """Initialize the workflow with the input message."""
    return state

def create_workflow(selected_analysts=None):
    """Create the workflow with selected analysts."""
    workflow = StateGraph(AgentState)
    workflow.add_node("start_node", start)

    # Get analyst nodes from the configuration
    analyst_nodes = get_analyst_nodes()

    # Default to all analysts if none selected
    if selected_analysts is None:
        selected_analysts = list(analyst_nodes.keys())
    
    # Add selected analyst nodes
    for analyst_key in selected_analysts:
        node_name, node_func = analyst_nodes[analyst_key]
        workflow.add_node(node_name, node_func)
        workflow.add_edge("start_node", node_name)

    # Always add risk and portfolio management
    workflow.add_node("risk_management_agent", risk_management_agent)
    workflow.add_node("portfolio_manager", portfolio_management_agent)

    # Connect selected analysts to risk management
    for analyst_key in selected_analysts:
        node_name = analyst_nodes[analyst_key][0]
        workflow.add_edge(node_name, "risk_management_agent")

    workflow.add_edge("risk_management_agent", "portfolio_manager")
    workflow.add_edge("portfolio_manager", END)

    workflow.set_entry_point("start_node")
    return workflow

def get_specialist_analysts():
    """Get the 4 specialist analysts that should be selected by default"""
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

def main():
    print(f"{Fore.CYAN}{Style.BRIGHT}🚀 AI HEDGE FUND - FINAL ANALYSIS{Style.RESET_ALL}")
    print("=" * 60)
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
    
    # Default specialist agents (always included)
    specialist_analysts = get_specialist_analysts()
    print(f"\n🤖 {Fore.GREEN}Default Specialist Agents (Always Included):{Style.RESET_ALL}")
    specialist_names = []
    for key in specialist_analysts:
        for display, analyst_key in ANALYST_ORDER:
            if analyst_key == key:
                specialist_names.append(display)
                print(f"   ✓ {Fore.GREEN}{display}{Style.RESET_ALL}")
                break
    
    # Select additional famous investors
    famous_investors = get_famous_investors()
    print(f"\n👥 {Fore.YELLOW}Select Additional Famous Investors:{Style.RESET_ALL}")
    
    additional_choices = questionary.checkbox(
        "Choose famous investors to add to your analysis team:",
        choices=[questionary.Choice(display, value=key) for display, key in famous_investors],
        instruction="\n\nInstructions: \n1. Press Space to select/unselect investors.\n2. Press 'a' to select/unselect all.\n3. Press Enter when done.\n",
        style=questionary.Style(
            [
                ("checkbox-selected", "fg:yellow"),
                ("selected", "fg:yellow noinherit"),
                ("highlighted", "noinherit"),
                ("pointer", "noinherit"),
            ]
        ),
    ).ask()
    
    if additional_choices is None:
        print("\n\nInterrupt received. Exiting...")
        sys.exit(0)
    
    # Combine specialist agents with selected famous investors
    selected_analysts = specialist_analysts + additional_choices
    
    # Display final analyst team
    print(f"\n🎯 {Fore.WHITE}{Style.BRIGHT}Final Analysis Team ({len(selected_analysts)} analysts):{Style.RESET_ALL}")
    
    print(f"\n   {Fore.GREEN}Specialist Agents (4):{Style.RESET_ALL}")
    for name in specialist_names:
        print(f"     • {name}")
    
    if additional_choices:
        print(f"\n   {Fore.YELLOW}Famous Investors ({len(additional_choices)}):{Style.RESET_ALL}")
        for choice in additional_choices:
            for display, key in ANALYST_ORDER:
                if key == choice:
                    print(f"     • {display}")
                    break
    else:
        print(f"\n   {Fore.GRAY}No additional famous investors selected{Style.RESET_ALL}")
    
    # Select LLM model
    print(f"\n🧠 {Fore.CYAN}Select LLM Model:{Style.RESET_ALL}")
    model_choice = questionary.select(
        "Choose your LLM model:",
        choices=[questionary.Choice(display, value=(name, provider)) for display, name, provider in LLM_ORDER],
        style=questionary.Style(
            [
                ("selected", "fg:cyan bold"),
                ("pointer", "fg:cyan bold"),
                ("highlighted", "fg:cyan"),
                ("answer", "fg:cyan bold"),
            ]
        ),
    ).ask()

    if not model_choice:
        print("\n\nInterrupt received. Exiting...")
        sys.exit(0)

    model_name, model_provider = model_choice
    print(f"\nSelected {Fore.CYAN}{model_provider}{Style.RESET_ALL} model: {Fore.GREEN + Style.BRIGHT}{model_name}{Style.RESET_ALL}\n")

    # Set date range (3 months)
    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - relativedelta(months=3)).strftime("%Y-%m-%d")
    
    print(f"📅 Analysis period: {start_date} to {end_date}")
    print(f"🔄 Starting analysis with {len(selected_analysts)} analysts...\n")

    # Initialize portfolio
    initial_cash = 100000.0
    portfolio = {
        "cash": initial_cash,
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

    # Run the hedge fund analysis
    try:
        result = run_hedge_fund(
            tickers=tickers,
            start_date=start_date,
            end_date=end_date,
            portfolio=portfolio,
            show_reasoning=True,  # Always show detailed reasoning
            selected_analysts=selected_analysts,
            model_name=model_name,
            model_provider=model_provider,
        )
        
        print(f"\n{Fore.WHITE}{Style.BRIGHT}📊 DETAILED ANALYSIS RESULTS{Style.RESET_ALL}")
        print("=" * 60)
        print_trading_output(result)
        
    except Exception as e:
        print(f"\n{Fore.RED}❌ Error during analysis: {e}{Style.RESET_ALL}")
        print(f"This might be due to API credit limitations or network issues.")
        print(f"The system has been improved to handle these gracefully.")

if __name__ == "__main__":
    main()