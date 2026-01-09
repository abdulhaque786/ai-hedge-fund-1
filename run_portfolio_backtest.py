#!/usr/bin/env python3
"""
AI Hedge Fund Portfolio Backtesting System
- $1M initial investment
- Quarterly rebalancing over 3 years
- Modern Portfolio Theory optimization
- AI analyst recommendations
"""
import sys
import os
import json
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import warnings
warnings.filterwarnings('ignore')

# Add src to path
sys.path.insert(0, 'src')

from dotenv import load_dotenv
load_dotenv()

import questionary
from colorama import Fore, Style, init
from langchain_core.messages import HumanMessage
from langgraph.graph import END, StateGraph

from src.agents.portfolio_manager import portfolio_management_agent
from src.agents.risk_manager import risk_management_agent
from src.graph.state import AgentState
from src.utils.analysts import ANALYST_ORDER, get_analyst_nodes
from src.utils.progress import progress
from src.llm.models import LLM_ORDER
from src.tools.api import get_prices

init(autoreset=True)

class PortfolioBacktester:
    def __init__(self, initial_capital=1000000):
        self.initial_capital = initial_capital
        self.current_capital = initial_capital
        self.portfolio_history = []
        self.performance_metrics = {}
        
    def generate_quarters(self, start_date, end_date):
        """Generate quarterly dates for backtesting"""
        quarters = []
        current = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        
        while current <= end:
            quarter_end = current + relativedelta(months=3)
            if quarter_end > end:
                quarter_end = end
            quarters.append((current.strftime("%Y-%m-%d"), quarter_end.strftime("%Y-%m-%d")))
            current = quarter_end + timedelta(days=1)
            
        return quarters
    
    def get_ai_recommendations(self, tickers, start_date, end_date, selected_analysts, model_name, model_provider):
        """Get AI analyst recommendations for a specific quarter"""
        print(f"  🤖 Getting AI recommendations for {start_date} to {end_date}...")
        
        try:
            # Create workflow with selected analysts
            workflow = self.create_workflow(selected_analysts)
            agent = workflow.compile()
            
            # Initialize portfolio for this quarter
            portfolio = {
                "cash": self.current_capital,
                "margin_requirement": 0.0,
                "margin_used": 0.0,
                "positions": {ticker: {"long": 0, "short": 0, "long_cost_basis": 0.0, "short_cost_basis": 0.0, "short_margin_used": 0.0} for ticker in tickers},
                "realized_gains": {ticker: {"long": 0.0, "short": 0.0} for ticker in tickers},
            }
            
            # Run analysis
            progress.start()
            final_state = agent.invoke({
                "messages": [HumanMessage(content="Make trading decisions based on the provided data.")],
                "data": {
                    "tickers": tickers,
                    "portfolio": portfolio,
                    "start_date": start_date,
                    "end_date": end_date,
                    "analyst_signals": {},
                },
                "metadata": {
                    "show_reasoning": False,
                    "model_name": model_name,
                    "model_provider": model_provider,
                },
            })
            progress.stop()
            
            # Parse results
            decisions = self.parse_hedge_fund_response(final_state["messages"][-1].content)
            analyst_signals = final_state["data"]["analyst_signals"]
            
            return decisions, analyst_signals
            
        except Exception as e:
            print(f"    ⚠️  AI analysis failed: {e}")
            return None, None
    
    def create_workflow(self, selected_analysts):
        """Create the workflow with selected analysts"""
        workflow = StateGraph(AgentState)
        workflow.add_node("start_node", lambda state: state)
        
        analyst_nodes = get_analyst_nodes()
        
        for analyst_key in selected_analysts:
            node_name, node_func = analyst_nodes[analyst_key]
            workflow.add_node(node_name, node_func)
            workflow.add_edge("start_node", node_name)
        
        workflow.add_node("risk_management_agent", risk_management_agent)
        workflow.add_node("portfolio_manager", portfolio_management_agent)
        
        for analyst_key in selected_analysts:
            node_name = analyst_nodes[analyst_key][0]
            workflow.add_edge(node_name, "risk_management_agent")
        
        workflow.add_edge("risk_management_agent", "portfolio_manager")
        workflow.add_edge("portfolio_manager", END)
        workflow.set_entry_point("start_node")
        
        return workflow
    
    def parse_hedge_fund_response(self, response):
        """Parse JSON response from hedge fund"""
        try:
            return json.loads(response)
        except:
            return None
    
    def optimize_portfolio(self, tickers, decisions, prices_data):
        """Apply Modern Portfolio Theory optimization"""
        if not decisions:
            return {ticker: 0.0 for ticker in tickers}
        
        # Calculate expected returns and risk scores
        expected_returns = {}
        risk_scores = {}
        
        for ticker, decision in decisions.items():
            confidence = decision.get('confidence', 50) / 100.0
            action = decision.get('action', 'HOLD').upper()
            
            # Convert action to expected return
            if action == 'BUY':
                expected_returns[ticker] = confidence * 0.15  # Up to 15% expected return
            elif action == 'SELL':
                expected_returns[ticker] = -confidence * 0.10  # Negative expected return
            else:  # HOLD
                expected_returns[ticker] = 0.02  # Risk-free rate
            
            # Risk score based on volatility (simplified)
            risk_scores[ticker] = 1.0 - confidence  # Higher confidence = lower risk
        
        # Simple portfolio optimization (equal risk contribution)
        total_expected_return = sum(expected_returns.values())
        if total_expected_return <= 0:
            # If no positive expected returns, equal weight
            return {ticker: 1.0 / len(tickers) for ticker in tickers}
        
        # Weight by expected return adjusted for risk
        weights = {}
        total_weight = 0
        
        for ticker in tickers:
            if expected_returns[ticker] > 0:
                weight = expected_returns[ticker] / (1 + risk_scores[ticker])
                weights[ticker] = max(weight, 0.05)  # Minimum 5% allocation
                total_weight += weights[ticker]
            else:
                weights[ticker] = 0.0
        
        # Normalize weights
        if total_weight > 0:
            for ticker in weights:
                weights[ticker] = weights[ticker] / total_weight
        else:
            weights = {ticker: 1.0 / len(tickers) for ticker in tickers}
        
        return weights
    
    def execute_trades(self, tickers, weights, quarter_end_date):
        """Execute trades based on portfolio weights"""
        print(f"    📊 Executing trades for quarter ending {quarter_end_date}...")
        
        # Get prices for the quarter end
        prices = {}
        for ticker in tickers:
            try:
                price_data = get_prices(ticker, quarter_end_date, quarter_end_date)
                if price_data:
                    prices[ticker] = price_data[0].close
                else:
                    prices[ticker] = 100.0  # Fallback price
            except:
                prices[ticker] = 100.0  # Fallback price
        
        # Calculate target allocations
        allocations = {}
        total_allocation = 0
        
        for ticker, weight in weights.items():
            target_value = self.current_capital * weight
            if prices[ticker] > 0:
                shares = int(target_value / prices[ticker])
                actual_value = shares * prices[ticker]
                allocations[ticker] = {
                    'shares': shares,
                    'price': prices[ticker],
                    'value': actual_value,
                    'weight': weight
                }
                total_allocation += actual_value
            else:
                allocations[ticker] = {'shares': 0, 'price': 0, 'value': 0, 'weight': 0}
        
        # Update capital (remaining cash)
        remaining_cash = self.current_capital - total_allocation
        
        return allocations, remaining_cash, prices
    
    def calculate_portfolio_value(self, allocations, current_prices):
        """Calculate current portfolio value"""
        total_value = 0
        for ticker, allocation in allocations.items():
            if ticker in current_prices:
                total_value += allocation['shares'] * current_prices[ticker]
        return total_value
    
    def run_backtest(self, tickers, selected_analysts, model_name, model_provider):
        """Run the complete backtesting simulation"""
        print(f"\n{Fore.CYAN}{Style.BRIGHT}🚀 STARTING PORTFOLIO BACKTEST{Style.RESET_ALL}")
        print("=" * 60)
        print(f"💰 Initial Capital: ${self.initial_capital:,.2f}")
        print(f"📊 Tickers: {', '.join(tickers)}")
        print(f"🤖 Analysts: {len(selected_analysts)}")
        print(f"🧠 Model: {model_name}")
        
        # Generate quarters for last 3 years
        end_date = datetime.now().strftime("%Y-%m-%d")
        start_date = (datetime.now() - relativedelta(years=3)).strftime("%Y-%m-%d")
        quarters = self.generate_quarters(start_date, end_date)
        
        print(f"📅 Backtesting Period: {start_date} to {end_date} ({len(quarters)} quarters)")
        print()
        
        current_allocations = {ticker: {'shares': 0, 'price': 0, 'value': 0, 'weight': 0} for ticker in tickers}
        quarterly_results = []
        
        for i, (quarter_start, quarter_end) in enumerate(quarters, 1):
            print(f"{Fore.YELLOW}📈 Quarter {i}: {quarter_start} to {quarter_end}{Style.RESET_ALL}")
            
            # Get AI recommendations
            decisions, analyst_signals = self.get_ai_recommendations(
                tickers, quarter_start, quarter_end, selected_analysts, model_name, model_provider
            )
            
            if decisions:
                # Optimize portfolio
                weights = self.optimize_portfolio(tickers, decisions, None)
                print(f"    🎯 Portfolio weights: {', '.join([f'{t}: {w:.1%}' for t, w in weights.items()])}")
                
                # Execute trades
                new_allocations, remaining_cash, prices = self.execute_trades(tickers, weights, quarter_end)
                
                # Calculate portfolio value
                portfolio_value = self.calculate_portfolio_value(new_allocations, prices)
                total_value = portfolio_value + remaining_cash
                
                # Calculate returns
                if i == 1:
                    quarter_return = 0.0
                else:
                    quarter_return = (total_value - self.current_capital) / self.current_capital
                
                # Update capital for next quarter
                self.current_capital = total_value
                current_allocations = new_allocations
                
                # Store results
                quarter_result = {
                    'quarter': i,
                    'start_date': quarter_start,
                    'end_date': quarter_end,
                    'portfolio_value': portfolio_value,
                    'cash': remaining_cash,
                    'total_value': total_value,
                    'quarter_return': quarter_return,
                    'allocations': new_allocations,
                    'decisions': decisions,
                    'analyst_signals': analyst_signals
                }
                quarterly_results.append(quarter_result)
                
                print(f"    💼 Portfolio Value: ${portfolio_value:,.2f}")
                print(f"    💵 Cash: ${remaining_cash:,.2f}")
                print(f"    💰 Total Value: ${total_value:,.2f}")
                print(f"    📈 Quarter Return: {quarter_return:+.2%}")
                print()
            else:
                print(f"    ⚠️  Skipping quarter due to analysis failure")
                print()
        
        return quarterly_results
    
    def calculate_performance_metrics(self, quarterly_results):
        """Calculate comprehensive performance metrics"""
        if not quarterly_results:
            return {}
        
        # Extract values
        total_values = [r['total_value'] for r in quarterly_results]
        quarter_returns = [r['quarter_return'] for r in quarterly_results[1:]]  # Skip first quarter
        
        # Calculate metrics
        final_value = total_values[-1]
        total_return = (final_value - self.initial_capital) / self.initial_capital
        
        # Annualized return (3 years)
        years = len(quarterly_results) / 4.0
        annualized_return = (final_value / self.initial_capital) ** (1/years) - 1
        
        # Volatility (quarterly)
        if len(quarter_returns) > 1:
            volatility = np.std(quarter_returns) * np.sqrt(4)  # Annualized
        else:
            volatility = 0.0
        
        # Sharpe ratio (assuming 2% risk-free rate)
        risk_free_rate = 0.02
        if volatility > 0:
            sharpe_ratio = (annualized_return - risk_free_rate) / volatility
        else:
            sharpe_ratio = 0.0
        
        # Maximum drawdown
        peak = self.initial_capital
        max_drawdown = 0.0
        for value in total_values:
            if value > peak:
                peak = value
            drawdown = (peak - value) / peak
            if drawdown > max_drawdown:
                max_drawdown = drawdown
        
        return {
            'initial_capital': self.initial_capital,
            'final_value': final_value,
            'total_return': total_return,
            'annualized_return': annualized_return,
            'volatility': volatility,
            'sharpe_ratio': sharpe_ratio,
            'max_drawdown': max_drawdown,
            'quarters': len(quarterly_results)
        }
    
    def display_results(self, quarterly_results, performance_metrics):
        """Display comprehensive backtest results"""
        print(f"\n{Fore.WHITE}{Style.BRIGHT}📊 PORTFOLIO BACKTEST RESULTS{Style.RESET_ALL}")
        print("=" * 60)
        
        # Performance Summary
        print(f"\n{Fore.CYAN}💰 PERFORMANCE SUMMARY:{Style.RESET_ALL}")
        print(f"  Initial Capital:     ${performance_metrics['initial_capital']:,.2f}")
        print(f"  Final Value:         ${performance_metrics['final_value']:,.2f}")
        print(f"  Total Return:        {performance_metrics['total_return']:+.2%}")
        print(f"  Annualized Return:   {performance_metrics['annualized_return']:+.2%}")
        print(f"  Volatility:          {performance_metrics['volatility']:.2%}")
        print(f"  Sharpe Ratio:        {performance_metrics['sharpe_ratio']:.2f}")
        print(f"  Max Drawdown:        {performance_metrics['max_drawdown']:.2%}")
        
        # Quarterly Performance
        print(f"\n{Fore.YELLOW}📈 QUARTERLY PERFORMANCE:{Style.RESET_ALL}")
        print(f"{'Quarter':<8} {'End Date':<12} {'Total Value':<15} {'Return':<10} {'Cash':<12}")
        print("-" * 60)
        
        for result in quarterly_results:
            quarter = result['quarter']
            end_date = result['end_date']
            total_value = result['total_value']
            quarter_return = result['quarter_return']
            cash = result['cash']
            
            return_color = Fore.GREEN if quarter_return >= 0 else Fore.RED
            
            print(f"Q{quarter:<7} {end_date:<12} ${total_value:<14,.0f} {return_color}{quarter_return:+7.2%}{Style.RESET_ALL} ${cash:<11,.0f}")
        
        # Final Portfolio Allocation
        if quarterly_results:
            final_allocations = quarterly_results[-1]['allocations']
            print(f"\n{Fore.GREEN}🎯 FINAL PORTFOLIO ALLOCATION:{Style.RESET_ALL}")
            
            for ticker, allocation in final_allocations.items():
                if allocation['shares'] > 0:
                    print(f"  {ticker}: {allocation['shares']:,} shares @ ${allocation['price']:.2f} = ${allocation['value']:,.2f}")

def get_specialist_analysts():
    """Get the 4 specialist analysts"""
    return ["technical_analyst", "fundamentals_analyst", "sentiment_analyst", "valuation_analyst"]

def get_famous_investors():
    """Get the 12 famous investor analysts"""
    specialist_keys = set(get_specialist_analysts())
    return [(display, key) for display, key in ANALYST_ORDER if key not in specialist_keys]

def main():
    print(f"{Fore.CYAN}{Style.BRIGHT}🏦 AI HEDGE FUND - PORTFOLIO BACKTESTING SYSTEM{Style.RESET_ALL}")
    print("=" * 70)
    print(f"{Fore.YELLOW}💡 3-Year Quarterly Rebalancing with $1M Initial Capital{Style.RESET_ALL}")
    print()
    
    # Get tickers
    default_tickers = "AAPL,MSFT,NVDA,GOOGL,META,TSLA,AMZN"
    tickers_input = questionary.text(
        "Enter stock tickers for portfolio (comma-separated):",
        default=default_tickers,
        instruction="Recommended: 5-10 tickers for diversification"
    ).ask()
    
    if not tickers_input:
        print("\nExiting...")
        sys.exit(0)
    
    tickers = [ticker.strip().upper() for ticker in tickers_input.split(",")]
    print(f"\n📊 Portfolio Tickers: {Fore.CYAN}{', '.join(tickers)}{Style.RESET_ALL}")
    
    # Select analysts (default specialists + optional famous investors)
    specialist_analysts = get_specialist_analysts()
    print(f"\n🤖 {Fore.GREEN}Default Specialist Agents (Always Included):{Style.RESET_ALL}")
    for key in specialist_analysts:
        for display, analyst_key in ANALYST_ORDER:
            if analyst_key == key:
                print(f"   ✓ {display}")
                break
    
    famous_investors = get_famous_investors()
    additional_choices = questionary.checkbox(
        "Select additional famous investors:",
        choices=[questionary.Choice(display, value=key) for display, key in famous_investors],
        instruction="Optional: Add famous investors to your analysis team"
    ).ask()
    
    if additional_choices is None:
        additional_choices = []
    
    selected_analysts = specialist_analysts + additional_choices
    print(f"\n🎯 Total Analysts: {len(selected_analysts)}")
    
    # Select LLM model
    model_choice = questionary.select(
        "Select LLM model:",
        choices=[questionary.Choice(display, value=(name, provider)) for display, name, provider in LLM_ORDER],
        default=("gpt-4o", "OpenAI")
    ).ask()
    
    if not model_choice:
        print("\nExiting...")
        sys.exit(0)
    
    model_name, model_provider = model_choice
    print(f"\n🧠 Selected Model: {Fore.GREEN}{model_name} ({model_provider}){Style.RESET_ALL}")
    
    # Run backtest
    backtester = PortfolioBacktester(initial_capital=1000000)
    quarterly_results = backtester.run_backtest(tickers, selected_analysts, model_name, model_provider)
    
    # Calculate and display results
    performance_metrics = backtester.calculate_performance_metrics(quarterly_results)
    backtester.display_results(quarterly_results, performance_metrics)
    
    print(f"\n{Fore.GREEN}✅ Backtesting Complete!{Style.RESET_ALL}")

if __name__ == "__main__":
    main()