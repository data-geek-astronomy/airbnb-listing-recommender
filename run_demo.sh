#!/bin/bash

# Airbnb Listing Recommender - Quick Demo Script

echo "🏠 Airbnb Listing Recommendation Engine"
echo "========================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

echo "✓ Python found"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "📚 Installing dependencies..."
pip install -q -r requirements.txt

# Generate data if not exists
if [ ! -f "data/listings.csv" ]; then
    echo "🔄 Generating synthetic data..."
    python3 src/data_generator.py
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "🚀 Starting Streamlit app..."
echo "Open http://localhost:8501 in your browser"
echo ""

streamlit run app.py
