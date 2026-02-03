from flask import Flask, render_template, jsonify
from datetime import datetime, timedelta
import random

app = Flask(__name__)

class TradingAccount:
    def __init__(self):
        self.cash_balance = 50000.00
        self.initial_balance = 100000.00
        self.holdings = [
            {
                'symbol': 'AAPL',
                'name': 'Apple Inc.',
                'shares': 50,
                'avg_price': 175.50,
                'current_price': 182.30,
                'sector': 'Technology'
            },
            {
                'symbol': 'GOOGL',
                'name': 'Alphabet Inc.',
                'shares': 30,
                'avg_price': 140.25,
                'current_price': 145.80,
                'sector': 'Technology'
            },
            {
                'symbol': 'MSFT',
                'name': 'Microsoft Corporation',
                'shares': 40,
                'avg_price': 380.00,
                'current_price': 395.20,
                'sector': 'Technology'
            },
            {
                'symbol': 'JPM',
                'name': 'JPMorgan Chase & Co.',
                'shares': 25,
                'avg_price': 155.00,
                'current_price': 162.45,
                'sector': 'Financial'
            },
            {
                'symbol': 'JNJ',
                'name': 'Johnson & Johnson',
                'shares': 35,
                'avg_price': 160.50,
                'current_price': 158.90,
                'sector': 'Healthcare'
            }
        ]
        
        self.recent_trades = [
            {
                'date': '2026-02-01',
                'time': '10:30 AM',
                'symbol': 'AAPL',
                'action': 'BUY',
                'shares': 10,
                'price': 182.30,
                'total': 1823.00
            },
            {
                'date': '2026-01-28',
                'time': '2:15 PM',
                'symbol': 'MSFT',
                'action': 'BUY',
                'shares': 5,
                'price': 395.20,
                'total': 1976.00
            },
            {
                'date': '2026-01-25',
                'time': '11:45 AM',
                'symbol': 'JNJ',
                'action': 'SELL',
                'shares': 10,
                'price': 158.90,
                'total': 1589.00
            },
            {
                'date': '2026-01-22',
                'time': '9:30 AM',
                'symbol': 'GOOGL',
                'action': 'BUY',
                'shares': 15,
                'price': 145.80,
                'total': 2187.00
            },
            {
                'date': '2026-01-18',
                'time': '3:45 PM',
                'symbol': 'JPM',
                'action': 'BUY',
                'shares': 10,
                'price': 162.45,
                'total': 1624.50
            }
        ]
    
    def calculate_portfolio_value(self):
        holdings_value = sum(h['shares'] * h['current_price'] for h in self.holdings)
        return holdings_value + self.cash_balance
    
    def calculate_holdings_value(self):
        return sum(h['shares'] * h['current_price'] for h in self.holdings)
    
    def calculate_gain_loss(self, holding):
        cost_basis = holding['shares'] * holding['avg_price']
        current_value = holding['shares'] * holding['current_price']
        gain_loss = current_value - cost_basis
        gain_loss_percent = (gain_loss / cost_basis) * 100
        return {
            'amount': gain_loss,
            'percent': gain_loss_percent
        }
    
    def calculate_total_return(self):
        current_value = self.calculate_portfolio_value()
        return_amount = current_value - self.initial_balance
        return_percent = (return_amount / self.initial_balance) * 100
        return {
            'amount': return_amount,
            'percent': return_percent
        }
    
    def get_sector_allocation(self):
        sector_values = {}
        for holding in self.holdings:
            sector = holding['sector']
            value = holding['shares'] * holding['current_price']
            if sector in sector_values:
                sector_values[sector] += value
            else:
                sector_values[sector] = value
        
        total_value = sum(sector_values.values())
        return [
            {
                'sector': sector,
                'value': value,
                'percentage': (value / total_value) * 100
            }
            for sector, value in sector_values.items()
        ]
    
    def get_portfolio_history(self, days=30):
        history = []
        current_value = self.calculate_portfolio_value()
        
        for i in range(days, -1, -1):
            date = datetime.now() - timedelta(days=i)
            variation = random.uniform(-0.02, 0.02)
            value = current_value * (1 - (variation * i / days))
            history.append({
                'date': date.strftime('%Y-%m-%d'),
                'value': round(value, 2)
            })
        
        return history

account = TradingAccount()

@app.route('/')
def dashboard():
    portfolio_value = account.calculate_portfolio_value()
    holdings_value = account.calculate_holdings_value()
    total_return = account.calculate_total_return()
    
    holdings_with_metrics = []
    for holding in account.holdings:
        gain_loss = account.calculate_gain_loss(holding)
        holdings_with_metrics.append({
            **holding,
            'total_value': holding['shares'] * holding['current_price'],
            'gain_loss': gain_loss['amount'],
            'gain_loss_percent': gain_loss['percent']
        })
    
    return render_template('dashboard.html',
                         portfolio_value=portfolio_value,
                         cash_balance=account.cash_balance,
                         holdings_value=holdings_value,
                         total_return=total_return,
                         holdings=holdings_with_metrics,
                         recent_trades=account.recent_trades,
                         sector_allocation=account.get_sector_allocation())

@app.route('/api/portfolio-history')
def portfolio_history():
    return jsonify(account.get_portfolio_history())

@app.route('/api/account-summary')
def account_summary():
    return jsonify({
        'portfolio_value': account.calculate_portfolio_value(),
        'cash_balance': account.cash_balance,
        'holdings_value': account.calculate_holdings_value(),
        'total_return': account.calculate_total_return()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
