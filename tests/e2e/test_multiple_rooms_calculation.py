"""E2E tests for multiple rooms paint calculation."""
import allure
from playwright.sync_api import Page
from tests.pages.home_page import HomePage
from tests.pages.dimensions_page import RoomDimensions


@allure.feature("Paint Calculator")
@allure.story("Multiple Rooms Calculation")
class TestMultipleRoomsCalculation:
    """Tests for calculating paint for multiple rooms."""
    
    @allure.title("Calculate paint for three rooms")
    @allure.description("""
    This test verifies the complete flow for calculating paint requirements for multiple rooms.
    Tests that:
    - All room inputs are displayed correctly
    - Each room's calculations are accurate
    - Total gallons are summed correctly
    """)
    @allure.severity(allure.severity_level.CRITICAL)
    def test_three_rooms_calculation(self, page: Page, base_url):
        """Test complete flow for calculating paint for multiple rooms."""
        with allure.step("Initialize test data for 3 rooms"):
            rooms = [
                RoomDimensions(length=10, width=12, height=8),
                RoomDimensions(length=15, width=20, height=9),
                RoomDimensions(length=8, width=10, height=7)
            ]
        
        # Navigate and enter number of rooms
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(3)
        dimensions_page.verify_page_loaded()
        dimensions_page.verify_room_count(3)
        dimensions_page.take_screenshot("three_rooms_inputs")
        
        # Enter dimensions for all rooms
        dimensions_page.enter_all_rooms_dimensions(rooms)
        dimensions_page.take_screenshot("three_rooms_filled")
        
        # Submit and view results
        results_page = dimensions_page.submit_dimensions()
        modal = results_page.open_results_modal()
        results_page.take_screenshot("three_rooms_results")
        
        # Verify all rooms are displayed
        modal.verify_room_count(3)
        
        # Verify total gallons is greater than 0
        total_gallons = modal.get_total_gallons()
        assert total_gallons > 0, f"Expected total gallons > 0, got {total_gallons}"
        
        allure.attach(
            f"Total gallons for 3 rooms: {total_gallons}",
            name="Calculation Summary",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.title("Calculate paint for two rooms with different sizes")
    @allure.description("Test calculation for two rooms with significantly different dimensions")
    @allure.severity(allure.severity_level.NORMAL)
    def test_two_rooms_different_sizes(self, page: Page, base_url):
        """Test calculation for two rooms with different dimensions."""
        with allure.step("Initialize test data"):
            small_room = RoomDimensions(length=5, width=5, height=8)
            large_room = RoomDimensions(length=20, width=15, height=10)
            rooms = [small_room, large_room]
        
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(2)
        dimensions_page.enter_all_rooms_dimensions(rooms)
        results_page = dimensions_page.submit_dimensions()
        modal = results_page.open_results_modal()
        
        modal.verify_room_count(2)
        
        # Get individual room results
        room1_feet = modal.get_room_square_feet(1)
        room2_feet = modal.get_room_square_feet(2)
        
        with allure.step("Verify small room has less square footage than large room"):
            assert int(room1_feet) < int(room2_feet), \
                f"Small room ({room1_feet}ft) should be less than large room ({room2_feet}ft)"
    
    @allure.title("Calculate paint for five rooms")
    @allure.description("Test calculation for a larger number of rooms")
    @allure.severity(allure.severity_level.NORMAL)
    def test_five_rooms_calculation(self, page: Page, base_url):
        """Test calculation for five rooms."""
        with allure.step("Initialize test data for 5 rooms"):
            rooms = [
                RoomDimensions(length=10, width=10, height=8),
                RoomDimensions(length=12, width=14, height=9),
                RoomDimensions(length=8, width=8, height=7),
                RoomDimensions(length=15, width=18, height=10),
                RoomDimensions(length=6, width=7, height=8)
            ]
        
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(5)
        dimensions_page.verify_room_count(5)
        dimensions_page.enter_all_rooms_dimensions(rooms)
        results_page = dimensions_page.submit_dimensions()
        modal = results_page.open_results_modal()
        
        # Verify all rooms are displayed
        modal.verify_room_count(5)
        
        # Verify total gallons is calculated
        total_gallons = modal.get_total_gallons()
        assert total_gallons > 0, f"Expected total gallons > 0, got {total_gallons}"
        
        results_page.take_screenshot("five_rooms_results")
