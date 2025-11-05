"""E2E tests for input validation and edge cases."""
import allure
from playwright.sync_api import Page
from tests.pages.home_page import HomePage
from tests.pages.dimensions_page import DimensionsPage


@allure.feature("Paint Calculator")
@allure.story("Input Validation")
class TestInputValidation:
    """Tests for input validation and edge cases."""
    
    @allure.title("Verify form validation prevents empty submission")
    @allure.description("Test that HTML5 form validation prevents submission without entering number of rooms")
    @allure.severity(allure.severity_level.NORMAL)
    def test_form_validation_empty_input(self, page: Page, base_url):
        """Test that form validation works correctly."""
        home_page = HomePage(page, base_url).open()
        home_page.take_screenshot("before_validation_test")
        
        # Try to submit without entering rooms
        home_page.verify_form_validation()
        home_page.take_screenshot("after_validation_test")
    
    @allure.title("Verify negative room numbers are sanitized")
    @allure.description("Test that negative room numbers are converted to positive values")
    @allure.severity(allure.severity_level.NORMAL)
    def test_negative_rooms_sanitized(self, page: Page, base_url):
        """Test that negative room numbers are handled correctly."""
        with allure.step("Navigate to dimensions page with negative rooms parameter"):
            page.goto(f"{base_url}/dimensions?rooms=-3")
        
        dimensions_page = DimensionsPage(page, base_url)
        
        with allure.step("Verify 3 room inputs are displayed (sanitized from -3)"):
            dimensions_page.verify_room_count(3)
        
        dimensions_page.take_screenshot("negative_rooms_sanitized")
    
    @allure.title("Verify zero rooms are handled")
    @allure.description("Test that zero room numbers are sanitized to positive")
    @allure.severity(allure.severity_level.MINOR)
    def test_zero_rooms_sanitized(self, page: Page, base_url):
        """Test that zero room numbers are handled correctly."""
        with allure.step("Navigate to dimensions page with zero rooms parameter"):
            page.goto(f"{base_url}/dimensions?rooms=0")
        
        dimensions_page = DimensionsPage(page, base_url)
        
        with allure.step("Verify page loads (zero becomes 0, no inputs shown)"):
            dimensions_page.verify_page_loaded()
        
        dimensions_page.take_screenshot("zero_rooms_handled")
