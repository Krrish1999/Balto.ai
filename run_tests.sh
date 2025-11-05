#!/bin/bash

# Paint Calculator Test Runner
# This script helps run unit tests and E2E tests

set -e

echo "================================"
echo "Paint Calculator Test Suite"
echo "================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -e .
pip install -q -r requirements-dev.txt

# Install Playwright browsers if not already installed
if [ ! -d "$HOME/Library/Caches/ms-playwright" ] && [ ! -d "$HOME/.cache/ms-playwright" ]; then
    echo "Installing Playwright browsers..."
    playwright install chromium
fi

echo ""
echo "================================"
echo "Running Unit Tests"
echo "================================"
echo ""

# Run unit tests with coverage
pytest tests/test_api.py tests/test_routes.py -v --cov=paint_calculator --cov-report=term-missing

echo ""
echo "================================"
echo "Unit Tests Complete!"
echo "================================"
echo ""
echo "To run E2E tests:"
echo "1. Start the application in another terminal:"
echo "   python3 paint_calculator/run.py"
echo ""
echo "2. Then run E2E tests:"
echo "   pytest tests/test_e2e.py -v"
echo "   (or with visible browser: pytest tests/test_e2e.py -v --headed)"
echo ""
