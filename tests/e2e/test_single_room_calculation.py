"""E2E tests for single room paint calculation."""
import allure
from playwright.sync_api import Page
from tests.pages.home_page import HomePage
from tests.pages.dimensions_page import RoomDimensions


@allure.feature("Paint Calculator")
@allure.story("Single Room Calculation")
class TestSingleRoomCalculation:
    """Tests for calculating paint for a single room."""
    
    @allure.title("Calculate paint for a single room with standard dimensions")
    @allure.description("""
    This test verifies the complete flow for calculating paint requirements for a single room.
    Steps:
    1. Navigate to home page
    2. Enter number of rooms (1)
    3. Enter room dimensions (10x12x8)
    4. View results
    5. Verify calculations are correct
    """)
    @allure.severity(allure.severity_level.CRITICAL)
    def test_single_room_standard_dimensions(self, page: Page, base_url):
        """Test complete flow for calculating paint for a single room."""
        with allure.step("Initialize test data"):
            room_dimensions = RoomDimensions(length=10, width=12, height=8)
            expected_feet = 352  # ((10*2) + (12*2)) * 8 = 352
            expected_gallons = 2  # 352 / 350 = 1.006 rounds up to 2
        
        # Navigate to home page
        home_page = HomePage(page, base_url).open()
        home_page.take_screenshot("01_home_page")
        
        # Enter number of rooms and submit
        dimensions_page = home_page.submit_rooms(1)
        dimensions_page.verify_page_loaded()
        dimensions_page.take_screenshot("02_dimensions_page")
        
        # Enter room dimensions
        dimensions_page.enter_room_dimensions(0, room_dimensions)
        dimensions_page.take_screenshot("03_dimensions_entered")
        
        # Submit and view results
        results_page = dimensions_page.submit_dimensions()
        results_page.verify_page_loaded()
        results_page.take_screenshot("04_results_page")
        
        # Open modal and verify results
        modal = results_page.open_results_modal()
        results_page.take_screenshot("05_results_modal")
        
        modal.verify_room_results(1, expected_feet, expected_gallons)
        modal.verify_total_gallons(expected_gallons)
    
    @allure.title("Calculate paint for a single room with large dimensions")
    @allure.description("Test calculation with large room dimensions to verify edge case handling")
    @allure.severity(allure.severity_level.NORMAL)
    def test_single_room_large_dimensions(self, page: Page, base_url):
        """Test calculation with large room dimensions."""
        with allure.step("Initialize test data"):
            room_dimensions = RoomDimensions(length=50, width=40, height=12)
            expected_feet = 2160  # ((50*2) + (40*2)) * 12 = 2160
            expected_gallons = 7  # 2160 / 350 = 6.17 rounds up to 7
        
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(1)
        dimensions_page.enter_room_dimensions(0, room_dimensions)
        results_page = dimensions_page.submit_dimensions()
        modal = results_page.open_results_modal()
        
        modal.verify_room_results(1, expected_feet, expected_gallons)
        modal.verify_total_gallons(expected_gallons)
        results_page.take_screenshot("large_room_results")
    
    @allure.title("Calculate paint for a single room with minimum dimensions")
    @allure.description("Test calculation with minimum room dimensions (1x1x1)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_single_room_minimum_dimensions(self, page: Page, base_url):
        """Test calculation with minimum room dimensions."""
        with allure.step("Initialize test data"):
            room_dimensions = RoomDimensions(length=1, width=1, height=1)
            expected_feet = 4  # ((1*2) + (1*2)) * 1 = 4
            expected_gallons = 1  # 4 / 350 = 0.011 rounds up to 1
        
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(1)
        dimensions_page.enter_room_dimensions(0, room_dimensions)
        results_page = dimensions_page.submit_dimensions()
        modal = results_page.open_results_modal()
        
        modal.verify_room_results(1, expected_feet, expected_gallons)
        modal.verify_total_gallons(expected_gallons)
        results_page.take_screenshot("minimum_room_results")
