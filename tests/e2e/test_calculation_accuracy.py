"""E2E tests for calculation accuracy verification."""
import allure
from playwright.sync_api import Page
from tests.pages.home_page import HomePage
from tests.pages.dimensions_page import RoomDimensions


@allure.feature("Paint Calculator")
@allure.story("Calculation Accuracy")
class TestCalculationAccuracy:
    """Tests to verify calculation accuracy."""
    
    @allure.title("Verify calculation formula is correct")
    @allure.description("""
    Test that the surface area calculation uses the correct formula:
    Surface Area = ((Length × 2) + (Width × 2)) × Height
    And gallons are rounded up correctly.
    """)
    @allure.severity(allure.severity_level.CRITICAL)
    def test_calculation_formula_accuracy(self, page: Page, base_url):
        """Test that calculations use the correct formula."""
        with allure.step("Test with known dimensions"):
            # Room: 10x12x8
            # Surface area = ((10*2) + (12*2)) * 8 = (20 + 24) * 8 = 44 * 8 = 352 sq ft
            # Gallons = 352 / 350 = 1.006 → rounds up to 2
            room = RoomDimensions(length=10, width=12, height=8)
            expected_feet = 352
            expected_gallons = 2
        
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(1)
        dimensions_page.enter_room_dimensions(0, room)
        results_page = dimensions_page.submit_dimensions()
        modal = results_page.open_results_modal()
        
        # Verify exact values
        actual_feet = modal.get_room_square_feet(1)
        actual_gallons = modal.get_room_gallons(1)
        
        with allure.step(f"Verify square feet: expected {expected_feet}, actual {actual_feet}"):
            assert str(expected_feet) == actual_feet, \
                f"Expected {expected_feet} sq ft, got {actual_feet} sq ft"
        
        with allure.step(f"Verify gallons: expected {expected_gallons}, actual {actual_gallons}"):
            assert str(expected_gallons) == actual_gallons, \
                f"Expected {expected_gallons} gallons, got {actual_gallons} gallons"
        
        results_page.take_screenshot("calculation_verification")
    
    @allure.title("Verify rounding up behavior")
    @allure.description("Test that gallons are always rounded up, never down")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_rounding_up_behavior(self, page: Page, base_url):
        """Test that gallons are rounded up correctly."""
        with allure.step("Test with dimensions that require rounding"):
            # Room that results in 351 sq ft (just over 1 gallon)
            # Should round up to 2 gallons
            room = RoomDimensions(length=10, width=12, height=8)
            # ((10*2) + (12*2)) * 8 = 352 sq ft
            # 352 / 350 = 1.006 → should round up to 2
            expected_gallons = 2
        
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(1)
        dimensions_page.enter_room_dimensions(0, room)
        results_page = dimensions_page.submit_dimensions()
        modal = results_page.open_results_modal()
        
        actual_gallons = modal.get_room_gallons(1)
        
        with allure.step(f"Verify gallons rounded up: expected {expected_gallons}, actual {actual_gallons}"):
            assert str(expected_gallons) == actual_gallons, \
                f"Expected {expected_gallons} gallons (rounded up), got {actual_gallons} gallons"
        
        results_page.take_screenshot("rounding_verification")
    
    @allure.title("Verify exact gallon boundary")
    @allure.description("Test calculation when square feet exactly divides by coverage")
    @allure.severity(allure.severity_level.NORMAL)
    def test_exact_gallon_boundary(self, page: Page, base_url):
        """Test calculation when result is exactly on gallon boundary."""
        with allure.step("Test with dimensions that result in exact gallons"):
            # Need exactly 350 sq ft for 1 gallon
            # ((L*2) + (W*2)) * H = 350
            # Let's use: ((10*2) + (15*2)) * 7 = (20 + 30) * 7 = 350
            room = RoomDimensions(length=10, width=15, height=7)
            expected_feet = 350
            expected_gallons = 1
        
        home_page = HomePage(page, base_url).open()
        dimensions_page = home_page.submit_rooms(1)
        dimensions_page.enter_room_dimensions(0, room)
        results_page = dimensions_page.submit_dimensions()
        modal = results_page.open_results_modal()
        
        actual_feet = modal.get_room_square_feet(1)
        actual_gallons = modal.get_room_gallons(1)
        
        with allure.step(f"Verify exact boundary: {expected_feet} sq ft = {expected_gallons} gallon"):
            assert str(expected_feet) == actual_feet
            assert str(expected_gallons) == actual_gallons
        
        results_page.take_screenshot("exact_boundary_verification")
