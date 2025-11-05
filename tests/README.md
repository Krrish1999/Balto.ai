# Test Framework Documentation

## Overview

This directory contains comprehensive tests for the Paint Calculator application using pytest, Playwright, and Allure reporting.

## Test Structure

```
tests/
├── conftest.py              # Shared pytest fixtures
├── test_api.py              # Unit tests for API (18 tests)
├── test_routes.py           # Unit tests for Flask routes (10 tests)
├── test_e2e.py              # Original E2E tests (7 tests)
├── e2e/                     # Modular E2E tests (15 tests)
│   ├── conftest.py          # E2E-specific fixtures
│   ├── test_single_room_calculation.py
│   ├── test_multiple_rooms_calculation.py
│   ├── test_input_validation.py
│   ├── test_user_interface.py
│   └── test_calculation_accuracy.py
└── pages/                   # Page Object Model
    ├── base_page.py         # Base page class
    ├── home_page.py         # Home page object
    ├── dimensions_page.py   # Dimensions page object
    └── results_page.py      # Results page object
```

## Test Types

### Unit Tests (28 tests)

**test_api.py** - API and calculation logic tests
- `TestCalculateFeet` - Surface area calculations (4 tests)
- `TestCalculateGallonsRequired` - Paint gallon calculations (5 tests)
- `TestSanitizeInput` - Input validation (6 tests)
- `TestCalculateEndpoint` - API endpoint tests (3 tests)

**test_routes.py** - Flask route tests
- `TestIndexRoute` - Home page tests (2 tests)
- `TestDimensionsRoute` - Dimensions page tests (3 tests)
- `TestResultsRoute` - Results page tests (3 tests)
- `TestFullFlow` - Complete workflow tests (2 tests)

### E2E Tests (22 tests)

**test_e2e.py** - Original E2E tests (7 tests)
- Basic user workflows
- Kept for reference

**e2e/** - Modular E2E tests with Page Object Model (15 tests)
- `test_single_room_calculation.py` - Single room workflows (3 tests)
- `test_multiple_rooms_calculation.py` - Multiple rooms workflows (3 tests)
- `test_input_validation.py` - Form validation & edge cases (3 tests)
- `test_user_interface.py` - UI elements & interactions (3 tests)
- `test_calculation_accuracy.py` - Formula verification (3 tests)

## Running Tests

### Prerequisites

```bash
# Install dependencies
pip install -e .
pip install -r requirements-dev.txt

# Install Playwright browsers (for E2E tests)
playwright install chromium
```

### Unit Tests

```bash
# Run all unit tests
pytest tests/test_api.py tests/test_routes.py -v

# Run with coverage
pytest tests/test_api.py tests/test_routes.py -v --cov=paint_calculator --cov-report=term-missing

# Run specific test file
pytest tests/test_api.py -v

# Run specific test class
pytest tests/test_api.py::TestCalculateFeet -v

# Run specific test
pytest tests/test_api.py::TestCalculateFeet::test_basic_calculation -v

# Quick script
../run_tests.sh
```

### E2E Tests (Playwright)

**Important**: E2E tests require the application to be running!

```bash
# Terminal 1: Start the application
python paint_calculator/run.py

# Terminal 2: Run E2E tests
pytest tests/e2e/ -v

# Run with visible browser (headed mode)
pytest tests/e2e/ -v --headed

# Run specific feature
pytest tests/e2e/test_single_room_calculation.py -v

# Run specific test
pytest tests/e2e/test_single_room_calculation.py::TestSingleRoomCalculation::test_single_room_standard_dimensions -v
```

### All Tests

```bash
# Start application in background
python paint_calculator/run.py &

# Run all tests
pytest tests/ -v

# Stop application
pkill -f "python.*run.py"
```

## Allure Reporting

### Generate Allure Reports

```bash
# 1. Run tests with Allure
pytest tests/e2e/ -v --alluredir=allure-results

# 2. Generate HTML report
allure generate allure-results -o allure-report --clean

# 3. Open report in browser
allure open allure-report
```

### Quick Script

```bash
# Automated E2E tests with Allure
../run_e2e_with_allure.sh
```

This script will:
1. Set up the environment
2. Check if the application is running
3. Run E2E tests with Allure
4. Generate the HTML report
5. Offer to open the report

### Install Allure CLI

**macOS:**
```bash
brew install allure
```

**Linux:**
```bash
# Debian/Ubuntu
sudo apt-add-repository ppa:qameta/allure
sudo apt-get update
sudo apt-get install allure
```

**Windows:**
```powershell
scoop install allure
```

### Allure Report Features

- **Overview**: Test statistics and trends
- **Suites**: Tests organized by test classes
- **Graphs**: Visual charts and timelines
- **Behaviors**: Tests grouped by features and stories
- **Packages**: Tests organized by modules
- **Timeline**: Test execution timeline
- **Categories**: Test categorization
- **Screenshots**: Attached screenshots at each step

## Page Object Model

The E2E tests use the Page Object Model pattern for better maintainability.

### Page Objects

**BasePage** - Common functionality for all pages
- `navigate_to(url)` - Navigate to URL
- `verify_title_contains(text)` - Verify page title
- `verify_footer_displayed()` - Verify footer
- `take_screenshot(name)` - Take screenshot for Allure
- `wait(milliseconds)` - Wait for specified time

**HomePage** - Home page interactions
- `open()` - Navigate to home page
- `verify_page_loaded()` - Verify page loaded
- `enter_number_of_rooms(n)` - Enter number of rooms
- `click_submit()` - Click submit button
- `submit_rooms(n)` - Complete flow: enter + submit
- `verify_form_validation()` - Verify HTML5 validation

**DimensionsPage** - Dimensions input page
- `verify_page_loaded()` - Verify page loaded
- `enter_room_dimensions(index, dimensions)` - Enter dimensions for one room
- `enter_all_rooms_dimensions(rooms_list)` - Enter dimensions for all rooms
- `click_submit()` - Click submit
- `submit_dimensions()` - Submit and navigate to results
- `verify_room_input_exists(index)` - Verify room input exists
- `verify_room_count(count)` - Verify number of room inputs

**ResultsPage** - Results page and modal
- `verify_page_loaded()` - Verify page loaded
- `click_view_results()` - Click "View Results" button
- `wait_for_calculation()` - Wait for AJAX call
- `open_results_modal()` - Open modal and wait for data
- `get_modal()` - Get modal instance

**ResultsModal** - Modal interactions
- `verify_visible()` - Verify modal is visible
- `verify_hidden()` - Verify modal is hidden
- `get_room_square_feet(room_num)` - Get square feet for room
- `get_room_gallons(room_num)` - Get gallons for room
- `get_total_gallons()` - Get total gallons
- `verify_room_results(room, feet, gallons)` - Verify room results
- `verify_total_gallons(total)` - Verify total
- `verify_room_count(count)` - Verify room count
- `close()` - Close modal

**RoomDimensions** - Data class for room dimensions
- `RoomDimensions(length, width, height)` - Create room dimensions
- `to_dict()` - Convert to dictionary

### Example Test Using POM

```python
from tests.pages.home_page import HomePage
from tests.pages.dimensions_page import RoomDimensions

def test_single_room(page, base_url):
    # Create test data
    room = RoomDimensions(length=10, width=12, height=8)
    
    # Use page objects
    home_page = HomePage(page, base_url).open()
    dimensions_page = home_page.submit_rooms(1)
    dimensions_page.enter_room_dimensions(0, room)
    results_page = dimensions_page.submit_dimensions()
    modal = results_page.open_results_modal()
    
    # Verify results
    modal.verify_room_results(1, 352, 2)
```

## Test Coverage

### Current Coverage

- **Unit Tests**: 100% of API module, 95%+ overall
- **E2E Tests**: Complete user workflows
- **Total Tests**: 50 tests (28 unit + 22 E2E)

### Coverage Report

```bash
# Generate coverage report
pytest tests/test_api.py tests/test_routes.py --cov=paint_calculator --cov-report=html

# Open report
open htmlcov/index.html
```

## Fixtures

### Shared Fixtures (conftest.py)

```python
@pytest.fixture
def app():
    """Flask application instance for testing."""
    
@pytest.fixture
def client(app):
    """Flask test client."""
    
@pytest.fixture
def runner(app):
    """Flask CLI test runner."""
```

### E2E Fixtures (e2e/conftest.py)

```python
@pytest.fixture(scope="session")
def base_url():
    """Base URL for the application."""
    return "http://localhost:9200"
```

## Best Practices

### Unit Tests

1. **Test one thing** - Each test should verify one behavior
2. **Use descriptive names** - Test names should explain what they test
3. **Arrange-Act-Assert** - Follow the AAA pattern
4. **Use fixtures** - Reuse common setup code
5. **Mock external dependencies** - Isolate the code under test

### E2E Tests

1. **Use Page Objects** - Never use direct Playwright calls in tests
2. **Take screenshots** - Capture key moments for debugging
3. **Add Allure decorators** - Feature, story, title, description, severity
4. **Keep tests independent** - Tests should not depend on each other
5. **Use meaningful waits** - Wait for specific conditions, not arbitrary timeouts

### General

1. **Run tests before committing** - Ensure all tests pass
2. **Write tests first** - Follow TDD when possible
3. **Keep tests fast** - Unit tests should be very fast
4. **Update tests with code** - Keep tests in sync with implementation
5. **Document complex tests** - Add comments for non-obvious logic

## Troubleshooting

### Unit Tests Fail

```bash
# Check for syntax errors
pytest tests/test_api.py --collect-only

# Run with verbose output
pytest tests/test_api.py -vv

# Run with full traceback
pytest tests/test_api.py --tb=long
```

### E2E Tests Fail

**Application not running:**
```bash
# Check if app is running
curl http://localhost:9200

# Start the application
python paint_calculator/run.py
```

**Browser issues:**
```bash
# Reinstall Playwright browsers
playwright install chromium --force
```

**Timeout issues:**
```bash
# Run with headed mode to see what's happening
pytest tests/e2e/ -v --headed
```

### Allure Report Issues

**Allure command not found:**
```bash
# Install Allure CLI
brew install allure  # macOS
```

**No test results:**
```bash
# Check if allure-results directory exists
ls -la allure-results/

# Run tests again with --alluredir flag
pytest tests/e2e/ -v --alluredir=allure-results
```

## CI/CD Integration

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: |
          pip install -e .
          pip install -r requirements-dev.txt
          playwright install chromium
      
      - name: Run unit tests
        run: pytest tests/test_api.py tests/test_routes.py -v --cov=paint_calculator
      
      - name: Start application
        run: python paint_calculator/run.py &
        
      - name: Wait for application
        run: sleep 5
      
      - name: Run E2E tests
        run: pytest tests/e2e/ -v --alluredir=allure-results
      
      - name: Generate Allure report
        if: always()
        run: allure generate allure-results -o allure-report
      
      - name: Upload Allure report
        if: always()
        uses: actions/upload-artifact@v2
        with:
          name: allure-report
          path: allure-report/
```

## Quick Reference

### Common Commands

```bash
# Unit tests
pytest tests/test_api.py tests/test_routes.py -v

# E2E tests (app must be running)
pytest tests/e2e/ -v

# With Allure
pytest tests/e2e/ -v --alluredir=allure-results
allure generate allure-results -o allure-report --clean
allure open allure-report

# Coverage
pytest tests/test_api.py tests/test_routes.py --cov=paint_calculator --cov-report=term-missing

# Specific test
pytest tests/e2e/test_single_room_calculation.py::TestSingleRoomCalculation::test_single_room_standard_dimensions -v

# Headed mode (see browser)
pytest tests/e2e/ -v --headed
```

### Test Execution Levels

**Level 1: Pre-commit (Fast - ~1 second)**
```bash
pytest tests/test_api.py -v
```

**Level 2: Pre-push (Medium - ~3 seconds)**
```bash
pytest tests/test_api.py tests/test_routes.py -v --cov=paint_calculator
```

**Level 3: Pre-release (Slow - ~45 seconds)**
```bash
# Start app, run all tests including E2E
python paint_calculator/run.py &
pytest tests/ -v
```

## Support

For issues or questions:
1. Check this README
2. Review test examples in the codebase
3. Check Playwright documentation: https://playwright.dev/
4. Check Allure documentation: https://docs.qameta.io/allure/
5. Check pytest documentation: https://docs.pytest.org/
