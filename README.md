## Synopsis

The **Paint Calculator** is a hypothetical project that calculates how many gallons of paint would be required to paint a number of rooms.

## Requirements

* Python 3
* Pip

## Installation

```bash
# Install application
pip3 install -e .

# Run the application
python3 paint_calculator/run.py
```

Access the application at http://localhost:9200

## Running Tests

```bash
# Install test dependencies
pip3 install -r requirements-dev.txt

# Run unit tests
./run_tests.sh

# Run E2E tests with Allure reporting
./run_e2e_with_allure.sh
```

**For detailed testing instructions**, see [tests/README.md](tests/README.md)

## Bugs Fixed

During test development, the following critical bugs were discovered and fixed:

### 1. Incorrect Surface Area Calculation (CRITICAL)
**Issue**: The `calculate_feet()` function was calculating volume (L × W × H) instead of surface area.

**Expected**: `((Length × 2) + (Width × 2)) × Height`

**Fixed**: Corrected the formula in `paint_calculator/api.py`

### 2. Wrong Rounding Direction (CRITICAL)
**Issue**: `calculate_gallons_required()` used `math.floor()` instead of `math.ceil()`, causing insufficient paint calculations.

**Expected**: Round UP to ensure enough paint

**Fixed**: Changed to `math.ceil()` in `paint_calculator/api.py`

### 3. Syntax Error in API (CRITICAL)
**Issue**: Line break in regex pattern caused syntax error in the API endpoint.

**Fixed**: Corrected to single line in `paint_calculator/api.py`

### 4. Coverage Value Mismatch
**Issue**: Footer says "400ft per gallon" but code uses 350ft

**Status**: Code uses 350ft (kept as-is)

## Test Coverage

- **Unit Tests**: 28 tests (100% API coverage)
- **E2E Tests**: 22 tests (7 original + 15 POM-based)
- **Total**: 50 tests, all passing ✅

## Project Structure

```
paint-calculator/
├── paint_calculator/        # Application source
├── tests/                   # Test suite (see tests/README.md)
│   ├── e2e/                # E2E tests with Page Object Model
│   ├── pages/              # Page objects
│   ├── test_api.py         # API unit tests
│   └── test_routes.py      # Route unit tests
├── run_tests.sh            # Unit test runner
└── run_e2e_with_allure.sh  # E2E test runner with Allure
```

## Documentation

- **[tests/README.md](tests/README.md)** - Complete testing documentation
  - Test framework structure
  - Running unit tests
  - Running Playwright E2E tests
  - Generating Allure reports
  - Page Object Model usage
  - Troubleshooting
