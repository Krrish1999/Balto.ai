"""Results Page Object for the Paint Calculator."""
from playwright.sync_api import expect
import allure
import re
from tests.pages.base_page import BasePage


class ResultsModal:
    """Helper class for interacting with the results modal."""
    
    def __init__(self, page):
        """Initialize the results modal."""
        self.page = page
        self.modal_selector = '#resultsModal'
    
    @allure.step("Verify modal is visible")
    def verify_visible(self):
        """Verify that the modal is visible."""
        expect(self.page.locator(self.modal_selector)).to_be_visible()
    
    @allure.step("Verify modal is hidden")
    def verify_hidden(self):
        """Verify that the modal is hidden."""
        expect(self.page.locator(self.modal_selector)).not_to_be_visible()
    
    @allure.step("Get room {room_number} square feet")
    def get_room_square_feet(self, room_number: int) -> str:
        """Get the square feet value for a specific room."""
        room_row = self.page.locator(f'#room-{room_number}')
        feet_text = room_row.locator('.room-feet').text_content()
        allure.attach(
            feet_text,
            name=f"Room {room_number} Square Feet",
            attachment_type=allure.attachment_type.TEXT
        )
        return feet_text
    
    @allure.step("Get room {room_number} gallons required")
    def get_room_gallons(self, room_number: int) -> str:
        """Get the gallons required for a specific room."""
        room_row = self.page.locator(f'#room-{room_number}')
        gallons_text = room_row.locator('.room-total-gallons').text_content()
        allure.attach(
            gallons_text,
            name=f"Room {room_number} Gallons",
            attachment_type=allure.attachment_type.TEXT
        )
        return gallons_text
    
    @allure.step("Get total gallons required")
    def get_total_gallons(self) -> int:
        """Get the total gallons required for all rooms."""
        total_text = self.page.locator('#sumGallons').text_content()
        match = re.search(r'Total Gallons Required:\s*(\d+)', total_text)
        if match:
            total = int(match.group(1))
            allure.attach(
                str(total),
                name="Total Gallons Required",
                attachment_type=allure.attachment_type.TEXT
            )
            return total
        return 0
    
    @allure.step("Verify room {room_number} results: {expected_feet}ft, {expected_gallons} gallons")
    def verify_room_results(self, room_number: int, expected_feet: int, expected_gallons: int):
        """
        Verify the results for a specific room.
        
        Args:
            room_number: Room number (1-based)
            expected_feet: Expected square feet
            expected_gallons: Expected gallons required
        """
        room_row = self.page.locator(f'#room-{room_number}')
        expect(room_row.locator('.room-number')).to_contain_text(str(room_number))
        expect(room_row.locator('.room-feet')).to_contain_text(str(expected_feet))
        expect(room_row.locator('.room-total-gallons')).to_contain_text(str(expected_gallons))
    
    @allure.step("Verify total gallons is {expected_total}")
    def verify_total_gallons(self, expected_total: int):
        """Verify the total gallons required."""
        expect(self.page.locator('#sumGallons')).to_contain_text(f'Total Gallons Required: {expected_total}')
    
    @allure.step("Verify {expected_count} rooms are displayed")
    def verify_room_count(self, expected_count: int):
        """Verify that the correct number of rooms are displayed."""
        room_numbers = self.page.locator('.room-number')
        expect(room_numbers).to_have_count(expected_count)
    
    @allure.step("Close modal")
    def close(self):
        """Close the modal using the close button."""
        self.page.click('.modal-footer button.close')
        self.page.wait_for_timeout(500)


class ResultsPage(BasePage):
    """Page Object for the Results page."""
    
    # Locators
    VIEW_RESULTS_BUTTON = 'button:has-text("View Results")'
    
    def __init__(self, page, base_url):
        """Initialize the Results page."""
        super().__init__(page, base_url)
        self.url = "/results"
        self.modal = ResultsModal(page)
    
    @allure.step("Verify results page is loaded")
    def verify_page_loaded(self):
        """Verify that the results page has loaded correctly."""
        self.verify_title_contains("Calculating Paint Required")
        expect(self.page.locator(self.VIEW_RESULTS_BUTTON)).to_be_visible()
    
    @allure.step("Click 'View Results' button")
    def click_view_results(self):
        """Click the 'View Results' button to open the modal."""
        self.page.click(self.VIEW_RESULTS_BUTTON)
    
    @allure.step("Wait for AJAX calculation to complete")
    def wait_for_calculation(self, timeout_ms: int = 6000):
        """
        Wait for the AJAX call to complete and populate results.
        
        Args:
            timeout_ms: Timeout in milliseconds (default 6000ms)
        """
        self.wait(timeout_ms)
    
    @allure.step("Open results modal and wait for data")
    def open_results_modal(self):
        """
        Open the results modal and wait for AJAX data to load.
        
        Returns:
            ResultsModal instance
        """
        self.click_view_results()
        self.wait_for_calculation()
        self.modal.verify_visible()
        return self.modal
    
    @allure.step("Get results modal")
    def get_modal(self) -> ResultsModal:
        """Get the results modal instance."""
        return self.modal
