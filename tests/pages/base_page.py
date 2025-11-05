"""Base Page Object with common functionality for all pages."""
from playwright.sync_api import Page, expect
import allure


class BasePage:
    """Base class for all page objects."""
    
    def __init__(self, page: Page, base_url: str):
        """
        Initialize the base page.
        
        Args:
            page: Playwright page instance
            base_url: Base URL of the application
        """
        self.page = page
        self.base_url = base_url
    
    @allure.step("Navigate to {url}")
    def navigate_to(self, url: str):
        """Navigate to a specific URL."""
        full_url = f"{self.base_url}{url}"
        self.page.goto(full_url)
    
    @allure.step("Verify page title contains '{expected_text}'")
    def verify_title_contains(self, expected_text: str):
        """Verify that the page title contains expected text."""
        expect(self.page.locator("h1")).to_contain_text(expected_text)
    
    @allure.step("Verify footer is displayed")
    def verify_footer_displayed(self):
        """Verify that the footer is visible and contains expected information."""
        footer = self.page.locator('footer')
        expect(footer).to_be_visible()
        expect(footer).to_contain_text('1 gallon of paint')
        expect(footer).to_contain_text('surface area')
    
    @allure.step("Take screenshot: {name}")
    def take_screenshot(self, name: str):
        """Take a screenshot and attach to Allure report."""
        screenshot = self.page.screenshot()
        allure.attach(
            screenshot,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
    
    @allure.step("Wait for {milliseconds}ms")
    def wait(self, milliseconds: int):
        """Wait for specified milliseconds."""
        self.page.wait_for_timeout(milliseconds)
