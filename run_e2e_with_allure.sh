#!/bin/bash

# Paint Calculator E2E Tests with Allure Reporting
# This script runs E2E tests and generates an Allure report

set -e

echo "================================"
echo "Paint Calculator E2E Tests"
echo "with Allure Reporting"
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

# Check if Playwright browsers are installed
if [ ! -d "$HOME/Library/Caches/ms-playwright" ] && [ ! -d "$HOME/.cache/ms-playwright" ]; then
    echo "Installing Playwright browsers..."
    playwright install chromium
fi

# Check if Allure is installed
if ! command -v allure &> /dev/null; then
    echo ""
    echo "⚠️  Allure command-line tool is not installed!"
    echo ""
    echo "To install Allure on macOS:"
    echo "  brew install allure"
    echo ""
    echo "For other platforms, visit: https://docs.qameta.io/allure/#_installing_a_commandline"
    echo ""
    echo "Tests will run, but you won't be able to view the HTML report."
    echo ""
    read -p "Press Enter to continue without Allure report generation, or Ctrl+C to cancel..."
fi

# Check if application is running
echo ""
echo "Checking if application is running on port 9200..."
if ! curl -s http://localhost:9200 > /dev/null 2>&1; then
    echo ""
    echo "⚠️  Application is not running!"
    echo ""
    echo "Please start the application in another terminal:"
    echo "  python3 paint_calculator/run.py"
    echo ""
    read -p "Press Enter when the application is running, or Ctrl+C to cancel..."
fi

# Clean previous allure results
echo ""
echo "Cleaning previous Allure results..."
rm -rf allure-results allure-report

echo ""
echo "================================"
echo "Running E2E Tests with POM"
echo "================================"
echo ""

# Run E2E tests with Allure
pytest tests/e2e/ -v --alluredir=allure-results

echo ""
echo "================================"
echo "Tests Complete!"
echo "================================"
echo ""

# Generate and open Allure report if allure is installed
if command -v allure &> /dev/null; then
    echo "Generating Allure report..."
    allure generate allure-results -o allure-report --clean
    
    echo ""
    echo "✅ Allure report generated successfully!"
    echo ""
    echo "To view the report, run:"
    echo "  allure open allure-report"
    echo ""
    read -p "Open report now? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        allure open allure-report
    fi
else
    echo "Allure results saved to: allure-results/"
    echo "Install Allure CLI to generate HTML reports."
fi
