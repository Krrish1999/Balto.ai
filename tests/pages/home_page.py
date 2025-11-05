"""Home Page Object for the Paint Calculator."""
from playwright.sync_api import expect
import allure
from tests.pages.base_page import BasePage


class HomePage(BasePage):
    """Page Object for the Home/Index page."""
    
    # Locators
    ROOMS_INPUT = 'input[name="rooms"]'
    SUBMIT_BUTTON = 'input[type="submit"]'
    LEAD_TEXT = '.lead'
    
    def __init__(self, page, base_url):
        """Initialize the Home page."""
        super().__init__(page, base_url)
        self.url = "/"
    
    @allure.step("Open home page")
    def open(self):
        """Navigate to the home page."""
        self.navigate_to(self.url)
        self.verify_page_loaded()
        return self
    
    @allure.step("Verify home page is loaded")
    def verify_page_loaded(self):
        """Verify that the home page has loaded correctly."""
        self.verify_title_contains("Calculating Paint Required")
        expect(self.page.locator(self.LEAD_TEXT)).to_contain_text("Enter the number of rooms")
    
    @allure.step("Enter number of rooms: {number_of_rooms}")
    def enter_number_of_rooms(self, number_of_rooms: int):
        """
        Enter the number of rooms.
        
        Args:
            number_of_rooms: Number of rooms to calculate
        """
        self.page.fill(self.ROOMS_INPUT, str(number_of_rooms))
        allure.attach(
            str(number_of_rooms),
            name="Number of Rooms",
            attachment_type=allure.attachment_type.TEXT
        )
    
    @allure.step("Click submit button")
    def click_submit(self):
        """Click the submit button to proceed to dimensions page."""
        self.page.click(self.SUBMIT_BUTTON)
    
    @allure.step("Submit number of rooms: {number_of_rooms}")
    def submit_rooms(self, number_of_rooms: int):
        """
        Complete flow: enter number of rooms and submit.
        
        Args:
            number_of_rooms: Number of rooms to calculate
            
        Returns:
            DimensionsPage instance
        """
        from tests.pages.dimensions_page import DimensionsPage
        
        self.enter_number_of_rooms(number_of_rooms)
        self.click_submit()
        # Wait for navigation
        self.page.wait_for_load_state('networkidle')
        dimensions_page = DimensionsPage(self.page, self.base_url)
        dimensions_page.verify_page_loaded()
        return dimensions_page
    
    @allure.step("Verify form validation prevents empty submission")
    def verify_form_validation(self):
        """Verify that form validation prevents submission without input."""
        self.click_submit()
        # Should still be on home page due to HTML5 validation
        expect(self.page.locator(self.LEAD_TEXT)).to_contain_text("Enter the number of rooms")
