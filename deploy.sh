#!/bin/bash

# Nepal Interest Rates - Deployment Script
echo "🏦 Nepal Interest Rates - Deployment Script"
echo "============================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Start the application
echo "🚀 Starting the application..."
echo "📱 The application will be available at: http://localhost:5000"
echo "🔄 Press Ctrl+C to stop the server"
python app.py
