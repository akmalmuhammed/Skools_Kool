# Quick Start Guide

## Running the Trading Dashboard in 3 Easy Steps

### Step 1: Navigate to the directory
```bash
cd trading_dashboard
```

### Step 2: Run the setup script (first time only)
```bash
./setup.sh
```

This will create a virtual environment and install all dependencies.

### Step 3: Start the dashboard
```bash
./run.sh
```

Or manually:
```bash
source venv/bin/activate
python app.py
```

### Step 4: View the Dashboard
Open your web browser and go to: **http://localhost:5000**

---

## What You'll See

The dashboard displays:
- 💰 **Portfolio Value**: Total value of all holdings + cash
- 💵 **Cash Balance**: Available cash for trading
- 📊 **Holdings**: Current stock positions with gains/losses
- 📈 **Performance Chart**: 30-day portfolio history
- 🥧 **Sector Allocation**: Breakdown by industry sector
- 📝 **Recent Trades**: History of buy/sell transactions

---

## Sample Data

The dashboard comes with sample data including:
- 5 stock holdings (AAPL, GOOGL, MSFT, JPM, JNJ)
- $50,000 cash balance
- Recent trade history
- Performance tracking

---

## Customization

To use your own trading data, edit the `TradingAccount` class in `app.py`:
- Modify `self.holdings` with your stock positions
- Update `self.cash_balance` with your actual balance
- Add your trades to `self.recent_trades`

---

## Stopping the Server

Press `Ctrl+C` in the terminal to stop the Flask server.
