#!/bin/bash

# Setup script for Trading Dashboard

echo "Setting up Trading Account Dashboard..."

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -q Flask==3.0.0 Werkzeug==3.0.1

echo "Setup complete!"
echo ""
echo "To start the dashboard:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Run the application: python app.py"
echo "3. Open your browser to: http://localhost:5000"
