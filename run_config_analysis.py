#!/usr/bin/env python3
"""
Configuration-based AI Hedge Fund Analysis
Load predefined configurations or create custom ones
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

def load_config(config_name="default"):
    """Load configuration from JSON file"""
    try:
        with open("analysis_config.json", "r") as f:
            configs = json.load(f)
        
        if config_name not in configs:
            print(f"Configuration '{config_name}' not found. Available configs:")
            for name in configs.keys():
                print(f"  - {name}")
            return None
            
        return configs[config_name]
    except FileNotFoundError:
        print("Configuration file 'analysis_config.json' not found")
        return None
    except json.JSONDecodeError as e:
        print(f"Error parsing configuration file: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="Configuration-based AI Hedge Fund Analysis")
    parser.add_argument("--config", type=str, default="default", 
                       help="Configuration name from analysis_config.json")
    parser.add_argument("--list-configs", action="store_true", 
                       help="List available configurations")
    parser.add_argument("--override-tickers", type=str, 
                       help="Override tickers (comma-separated)")
    parser.add_argument("--override-analysts", type=str, 
                       help="Override analysts (comma-separated)")
    
    args = parser.parse_args()
    
    if args.list_configs:
        try:
            with open("analysis_config.json", "r") as f:
                configs = json.load(f)
            
            print("AVAILABLE CONFIGURATIONS:")
            print("=" * 50)
            for name, config in configs.items():
                print(f"\n{name.upper()}:")
                print(f"  Tickers: {', '.join(config['tickers'])}")
                print(f"  Analysts: {', '.join(config['analysts'])}")
                print(f"  Model: {config['model']}")
                print(f"  Period: {config['days']} days")
        except Exception as e:
            print(f"Error loading configurations: {e}")
        return
    
    # Load configuration
    config = load_config(args.config)
    if not config:
        return
    
    # Apply overrides
    if args.override_tickers:
        config["tickers"] = [t.strip().upper() for t in args.override_tickers.split(",")]
    if args.override_analysts:
        config["analysts"] = [a.strip() for a in args.override_analysts.split(",")]
    
    print(f"AI HEDGE FUND ANALYSIS - CONFIG: {args.config.upper()}")
    print("=" * 60)
    print(f"Tickers: {', '.join(config['tickers'])}")
    print(f"Analysts: {', '.join(config['analysts'])}")
    print(f"Model: {config['model']}")
    print(f"Period: {config['days']} days")
    print("-" * 60)
    
    # Run the analysis using the customizable script
    import subprocess
    
    cmd = [
        "python", "run_customizable_analysis.py",
        "--tickers", ",".join(config["tickers"]),
        "--analysts", ",".join(config["analysts"]),
        "--model", config["model"],
        "--days", str(config["days"])
    ]
    
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running analysis: {e}")
    except FileNotFoundError:
        print("Error: run_customizable_analysis.py not found")

if __name__ == "__main__":
    main()