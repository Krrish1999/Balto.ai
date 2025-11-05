"""Dimensions Page Object for the Paint Calculator."""
from playwright.sync_api import expect
import allure
from tests.pages.base_page import BasePage
from typing import List, Dict


class RoomDimensions:
    """Data class for room dimensions."""
    
    def __init__(self, length: int, width: int, height: int):
        """
        Initialize room dimensions.
        
        Args:
            length: Room length in feet
            width: Room width in feet
            height: Room height in feet
        """
        self.length = length
        self.width = width
        self.height = height
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'length': self.length,
            'width': self.width,
            'height': self.height
        }


class DimensionsPage(BasePage):
    """Page Object for the Dimensions input page."""
    
    # Locators
    DIMENSIONS_TABLE = 'table[name="dimensions_table"]'
    SUBMIT_BUTTON = 'input[type="submit"]'
    
    def __init__(self, page, base_url):
        """Initialize the Dimensions page."""
        super().__init__(page, base_url)
        self.url = "/dimensions"
    
    @allure.step("Verify dimensions page is loaded")
    def verify_page_loaded(self):
        """Verify that the dimensions page has loaded correctly."""
        self.verify_title_contains("Calculating Paint Required")
        expect(self.page.locator(self.DIMENSIONS_TABLE)).to_be_visible()
    
    def enter_room_dimensions(self, room_index: int, dimensions: RoomDimensions):
        """
        Enter dimensions for a specific room.
        
        Args:
            room_index: Zero-based room index
            dimensions: RoomDimensions object with length, width, height
        """
        with allure.step(f"Enter dimensions for room {room_index}: L={dimensions.length}, W={dimensions.width}, H={dimensions.height}"):
            self.page.fill(f'input[name="length-{room_index}"]', str(dimensions.length))
            self.page.fill(f'input[name="width-{room_index}"]', str(dimensions.width))
            self.page.fill(f'input[name="height-{room_index}"]', str(dimensions.height))
            
            # Attach dimensions to Allure report
            allure.attach(
                f"Room {room_index + 1}: Length={dimensions.length}ft, Width={dimensions.width}ft, Height={dimensions.height}ft",
                name=f"Room {room_index + 1} Dimensions",
                attachment_type=allure.attachment_type.TEXT
            )
    
    @allure.step("Enter dimensions for all rooms")
    def enter_all_rooms_dimensions(self, rooms_dimensions: List[RoomDimensions]):
        """
        Enter dimensions for multiple rooms.
        
        Args:
            rooms_dimensions: List of RoomDimensions objects
        """
        for index, dimensions in enumerate(rooms_dimensions):
            self.enter_room_dimensions(index, dimensions)
    
    @allure.step("Click submit button")
    def click_submit(self):
        """Click the submit button to proceed to results page."""
        self.page.click(self.SUBMIT_BUTTON)
    
    @allure.step("Submit dimensions and navigate to results")
    def submit_dimensions(self):
        """
        Submit the dimensions form.
        
        Returns:
            ResultsPage instance
        """
        from tests.pages.results_page import ResultsPage
        
        self.click_submit()
        # Wait for navigation
        self.page.wait_for_load_state('networkidle')
        results_page = ResultsPage(self.page, self.base_url)
        results_page.verify_page_loaded()
        return results_page
    
    @allure.step("Verify room input exists for room {room_index}")
    def verify_room_input_exists(self, room_index: int):
        """Verify that input fields exist for a specific room."""
        expect(self.page.locator(f'input[name="length-{room_index}"]')).to_be_visible()
        expect(self.page.locator(f'input[name="width-{room_index}"]')).to_be_visible()
        expect(self.page.locator(f'input[name="height-{room_index}"]')).to_be_visible()
    
    @allure.step("Verify {expected_count} room inputs are displayed")
    def verify_room_count(self, expected_count: int):
        """Verify that the correct number of room inputs are displayed."""
        for i in range(expected_count):
            self.verify_room_input_exists(i)
