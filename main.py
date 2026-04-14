# === file: main.py ===
import argparse
import yaml
import threading
import uvicorn
import sys
import os

from src.trader import TradingEngine
from src.logger import trading_logger
from dashboard_server import app

def load_config(config_path="config/config.yaml"):
    if not os.path.exists(config_path):
        trading_logger.error(f"Configuration file not found at {config_path}")
        sys.exit(1)
        
    with open(config_path, 'r') as file:
        config = yaml.safe_load(file)
        
    # Check for dedicated risk profile override
    profile_path = "config/risk_profile.yaml"
    if os.path.exists(profile_path):
        try:
            with open(profile_path, 'r') as file:
                profile = yaml.safe_load(file)
                if profile:
                    # Update Strategy & Risk sections with profile values
                    if 'risk_reward_ratio' in profile:
                        config['strategy']['risk_reward_ratio'] = float(profile['risk_reward_ratio'])
                    if 'trailing_start_percent' in profile:
                        config['strategy']['trailing_start_percent'] = float(profile['trailing_start_percent'])
                    if 'trailing_step_percent' in profile:
                        config['strategy']['trailing_step_percent'] = float(profile['trailing_step_percent'])
                    if 'risk_per_trade_percent' in profile:
                        config['risk_management']['risk_per_trade_percent'] = float(profile['risk_per_trade_percent'])
                    
                    trading_logger.info(f"Successfully applied custom Risk/Reward profile from {profile_path}")
        except Exception as e:
            trading_logger.warning(f"Could not load {profile_path} due to error: {e}. Using defaults from config.yaml.")
            
    return config

def run_trading_engine(config):
    """Entry point for the background trading engine thread."""
    engine = TradingEngine(
        symbols=config.get('symbols', []),
        strategy_params=config.get('strategy', {}),
        risk_params=config.get('risk_management', {}),
        mt5_params=config.get('mt5', {}),
        ai_params=config.get('ai_config', {})
    )
    # This will block the thread and run continuously
    engine.run()

def main():
    parser = argparse.ArgumentParser(description="Institutional AI Trading Terminal")
    parser.add_argument("--config", default="config/config.yaml", help="Path to config file")
    parser.add_argument("--port", type=int, default=8056, help="Port for the live web dashboard")
    args = parser.parse_args()

    config = load_config(args.config)
    trading_logger.info("Starting Institutional AI Trading System...")

    # 1. Start the trading engine in a background daemon thread
    engine_thread = threading.Thread(
        target=run_trading_engine, 
        args=(config,), 
        daemon=True,
        name="TradingEngineThread"
    )
    engine_thread.start()
    trading_logger.info("Trading Engine background thread started successfully.")

    # 2. Start the FastAPI web dashboard on the main thread
    trading_logger.info(f"Starting Live Dashboard Server on http://localhost:{args.port}/")
    try:
        # We run uvicorn programmatically
        uvicorn.run(app, host="0.0.0.0", port=args.port, log_level="error")
    except KeyboardInterrupt:
        trading_logger.info("Shutting down the Trading System...")
        sys.exit(0)

if __name__ == "__main__":
    main()
