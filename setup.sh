#!/bin/bash

echo "================================================"
echo "Digital Court Hearing Scheduling Platform"
echo "Setup Script"
echo "================================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

if [ $? -eq 0 ]; then
    echo "✓ Virtual environment created successfully"
else
    echo "❌ Failed to create virtual environment"
    exit 1
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

if [ $? -eq 0 ]; then
    echo "✓ Virtual environment activated"
else
    echo "❌ Failed to activate virtual environment"
    exit 1
fi

# Install requirements
echo ""
echo "Installing required packages..."
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ All packages installed successfully"
else
    echo "❌ Failed to install packages"
    exit 1
fi

# Create uploads directory
echo ""
echo "Creating uploads directory..."
mkdir -p uploads

if [ $? -eq 0 ]; then
    echo "✓ Uploads directory created"
else
    echo "❌ Failed to create uploads directory"
    exit 1
fi

echo ""
echo "================================================"
echo "✅ Setup completed successfully!"
echo "================================================"
echo ""
echo "To start the application:"
echo "1. Activate virtual environment: source venv/bin/activate"
echo "2. Run the app: python app.py"
echo "3. Open browser: http://localhost:5000"
echo ""
echo "For Windows users, use: venv\\Scripts\\activate"
echo "================================================"
