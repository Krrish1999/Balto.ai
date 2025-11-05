"""E2E tests for user interface elements and interactions."""
import allure
from playwright.sync_api import Page
from tests.pages.home_page import HomePage
from tests.pages.dimensions_page import RoomDimensions


@allure.feature("Paint Calculator")
@allure.story("User Interface")
class TestUserInterface:
    """Tests for UI elements and interactions."""
    
    @allure.title("Verify footer information is displayed on all pages")
    @allure.description("Test that footer with paint calculation information is visible on all pages")
    @allure.severity(allure.severity_level.MINOR)
    def test_footer_on_all_pages(self, page: Page, base_url):
        """Test that footer information is displayed on all pages."""
        # Check on home page
        home_page = HomePage(page, base_url).open()
        home_page.verify_footer_displayed()
        home_page.take_screenshot("footer_home_page")
        
        # Check on dimensions page
        dimensions_page = home_page.submit_rooms(1)
        dimensions_page.verify_footer_displayed()
        dimensions_page.take_screenshot("footer_dimensions_page")
        
        # Check on results page
        room = RoomDimensions(length=10, width=10, height=8)
        dimensions_page.enter_room_dimensions(0, room)
        results_page = dimensions_page.submit_dimensions()
        results_page.verify_footer_displayed()
        results_page.take_screenshot("footer_results_page")
    
    @allure.title("Verify modal can be opened and closed")
    @allure.description("Test that the results modal can be opened and closed using the close button")
    @allure.severity(allure.severity_level.NORMAL)
    def test_modal_open_and_close(self, page: Page, base_url):
        """Test that modal can be opened and closed."""
        # Complete flow to results page
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(1)
        room = RoomDimensions(length=10, width=10, height=8)
        dimensions_page.enter_room_dimensions(0, room)
        results_page = dimensions_page.submit_dimensions()
        
        # Open modal
        results_page.click_view_results()
        results_page.wait(1000)
        modal = results_page.get_modal()
        modal.verify_visible()
        results_page.take_screenshot("modal_opened")
        
        # Close modal
        modal.close()
        modal.verify_hidden()
        results_page.take_screenshot("modal_closed")
    
    @allure.title("Verify page titles are correct")
    @allure.description("Test that all pages have the correct title")
    @allure.severity(allure.severity_level.MINOR)
    def test_page_titles(self, page: Page, base_url):
        """Test that page titles are correct on all pages."""
        # Home page
        home_page = HomePage(page, base_url).open()
        home_page.verify_title_contains("Calculating Paint Required")
        
        # Dimensions page
        dimensions_page = home_page.submit_rooms(1)
        dimensions_page.verify_title_contains("Calculating Paint Required")
        
        # Results page
        room = RoomDimensions(length=10, width=10, height=8)
        dimensions_page.enter_room_dimensions(0, room)
        results_page = dimensions_page.submit_dimensions()
        results_page.verify_title_contains("Calculating Paint Required")
