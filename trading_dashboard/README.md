# Trading Account Dashboard

A comprehensive web-based dashboard for monitoring your trading account portfolio, holdings, and performance metrics.

## Features

- **Portfolio Overview**: Real-time display of total portfolio value, cash balance, and holdings value
- **Performance Tracking**: Visual representation of portfolio performance over time with interactive charts
- **Holdings Management**: Detailed view of current positions with gain/loss calculations
- **Recent Trades**: Complete history of recent buy/sell transactions
- **Sector Allocation**: Visual breakdown of portfolio allocation by sector
- **Real-time Updates**: Live clock and dynamic data updates

## Installation

### Quick Setup (Recommended)

Run the automated setup script:
```bash
./setup.sh
```

This will create a virtual environment and install all required dependencies.

### Manual Setup

1. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Activate the virtual environment (if not already activated):
```bash
source venv/bin/activate
```

2. Start the dashboard server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

The dashboard will display:
- Total portfolio value
- Cash balance
- Holdings value
- Total return (amount and percentage)
- Interactive portfolio performance chart
- Sector allocation breakdown
- Current holdings table with individual position gains/losses
- Recent trades history

## API Endpoints

The dashboard also provides RESTful API endpoints:

- `GET /api/portfolio-history` - Returns historical portfolio values
- `GET /api/account-summary` - Returns current account summary

## Customization

You can customize the dashboard by modifying:

- **app.py**: Add your own holdings, trades, and account data
- **templates/dashboard.html**: Customize the look and feel
- Chart configuration in the JavaScript section

## Sample Data

The dashboard comes pre-populated with sample trading data including:
- 5 different stock holdings (AAPL, GOOGL, MSFT, JPM, JNJ)
- Recent trade history
- 30-day portfolio performance history

Replace this sample data with your actual trading account data to use with a real account.

## Technologies Used

- **Flask**: Python web framework
- **Chart.js**: Interactive charting library
- **HTML/CSS**: Modern, responsive UI design
- **JavaScript**: Dynamic data updates and chart rendering

## Notes

This is a demonstration dashboard. For production use:
- Add authentication and security measures
- Connect to real trading account APIs
- Implement data persistence (database)
- Add more advanced analytics and reporting features
