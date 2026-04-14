# SMA/RSI MT5 Trading Terminal Implementation

This repository contains a complete MetaTrader 5 (MT5) trading terminal implementation using a SMA/RSI strategy with advanced risk management features like trailing stops and daily loss limits.

## Strategy Specifications

### Long Position Rules
- **Entry**: Price crosses above 50-period Simple Moving Average (SMA) AND RSI < 60.
- **Stop-Loss**: Low of the signal candle.
- **Take-Profit**: 1:3 risk-to-reward ratio.
- **Trailing Stop**: After price moves 50% to TP, trail by 50% of the profit achieved.

### Short Position Rules
- **Entry**: Price crosses below 50-period Simple Moving Average (SMA) AND RSI > 20.
- **Stop-Loss**: High of the signal candle.
- **Take-Profit**: 1:3 risk-to-reward ratio.
- **Trailing Stop**: After price moves 50% to TP, trail by 50% of the profit achieved.

## Enhanced Security & Connection Features
- **Credential Encryption**: MT5 passwords are encrypted in memory using Fernet (Symmetric Encryption).
- **Session Persistence**: Automatic reconnection and connection state verification.
- **Path Management**: Supports custom MT5 terminal installation paths.
- **Robust Error Handling**: Handles authentication failures, server unavailability, and network issues.
- **Comprehensive Logging**: Detailed connection event logs using `loguru`.

## Project Structure
```text
trading_terminal/
├── src/                    # Core trading and logic files
│   ├── mt5_connector.py    # MT5 connection and execution
│   ├── strategy.py         # SMA/RSI strategy implementation
│   ├── risk_manager.py     # Position sizing and risk logic
│   ├── trader.py           # Main trading loop for multiple symbols
│   ├── backtester.py       # Historical data simulation
│   ├── logger.py           # Logging system (loguru)
│   ├── performance.py      # Reporting and metrics
│   └── utils.py            # Utility functions
├── config/                 # Strategy and system configuration
│   └── config.yaml         # Configuration file
├── tests/                  # Unit and integration tests
├── main.py                 # Application entry point
├── requirements.txt        # Dependency manifest
├── .env.example            # Environment variables template
├── Dockerfile              # Docker build configuration
├── docker-compose.yml      # Docker service configuration
└── README.md               # Setup and deployment instructions
```

## Setup Instructions

### Prerequisites
1.  **MetaTrader 5 Terminal**: Installed on your machine.
2.  **MT5 Account**: Demo or real account with credentials.
3.  **Python 3.11+**: Installed on your system.

### Installation
1.  Clone the repository:
    ```bash
    git clone https://github.com/your-repo/mt5-sma-rsi-bot.git
    cd mt5-sma-rsi-bot
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Configure environment variables:
    ```bash
    cp .env.example .env
    # Edit .env with your MT5 login, password, and server details
    ```
4.  Configure strategy parameters in `config/config.yaml`.

## Running the Terminal

### Live Trading Mode
```bash
python main.py --mode live
```

### Backtesting Mode
```bash
python main.py --mode backtest
```

### Transition from Backtest to Live Trading
To seamlessly transition from a backtest configuration to live trading, use the `--transition-to-live` flag. This will prompt for confirmation, check live connection status, and validate account permissions before starting the live trading engine.
```bash
python main.py --mode backtest --transition-to-live
```

### Generating and Viewing the Dashboard
1.  Run backtest with dashboard output:
    ```bash
    python main.py --mode backtest --output-dashboard
    ```
    This will generate a `backtest_results.json` file in the project root.
2.  Open the dashboard in your browser:
    ```bash
    start dashboard.html
    ```
    (On Linux/macOS, replace `start` with `xdg-open` or `open` respectively)

## Development and Testing
- **Run Unit Tests**:
  ```bash
  python -m pytest tests/
  ```
- **Logging**: Logs are stored in the `logs/` directory (`trading.log` and `error.log`).
- **Reports**: Backtesting results and equity curves are saved in the `reports/` directory.

## Deployment with Docker
```bash
docker-compose up --build
```

## Security Note
Never commit your `.env` file or hardcode credentials. Use the provided environment variable system for sensitive information.
