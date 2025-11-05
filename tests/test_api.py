import pytest
import json
from paint_calculator.api import calculate_feet, calculate_gallons_required, sanitize_input


class TestCalculateFeet:
    """Test the calculate_feet function."""
    
    def test_basic_calculation(self):
        """Test basic surface area calculation."""
        data = {'length': '10', 'width': '12', 'height': '8'}
        result = calculate_feet(data)
        # ((10*2) + (12*2)) * 8 = (20 + 24) * 8 = 44 * 8 = 352
        assert result == 352
    
    def test_small_room(self):
        """Test calculation for a small room."""
        data = {'length': '5', 'width': '5', 'height': '8'}
        result = calculate_feet(data)
        # ((5*2) + (5*2)) * 8 = (10 + 10) * 8 = 20 * 8 = 160
        assert result == 160
    
    def test_large_room(self):
        """Test calculation for a large room."""
        data = {'length': '20', 'width': '15', 'height': '10'}
        result = calculate_feet(data)
        # ((20*2) + (15*2)) * 10 = (40 + 30) * 10 = 70 * 10 = 700
        assert result == 700
    
    def test_minimum_dimensions(self):
        """Test calculation with minimum dimensions."""
        data = {'length': '1', 'width': '1', 'height': '1'}
        result = calculate_feet(data)
        # ((1*2) + (1*2)) * 1 = (2 + 2) * 1 = 4
        assert result == 4


class TestCalculateGallonsRequired:
    """Test the calculate_gallons_required function."""
    
    def test_exact_coverage(self):
        """Test when feet exactly divides by coverage."""
        data = {'ft': 350}
        result = calculate_gallons_required(data)
        assert result == 1
    
    def test_rounds_up(self):
        """Test that gallons are rounded up."""
        data = {'ft': 351}
        result = calculate_gallons_required(data)
        assert result == 2
    
    def test_multiple_gallons(self):
        """Test calculation requiring multiple gallons."""
        data = {'ft': 700}
        result = calculate_gallons_required(data)
        assert result == 2
    
    def test_small_area(self):
        """Test calculation for small area."""
        data = {'ft': 100}
        result = calculate_gallons_required(data)
        assert result == 1
    
    def test_large_area(self):
        """Test calculation for large area."""
        data = {'ft': 1500}
        result = calculate_gallons_required(data)
        # 1500 / 350 = 4.28... rounds up to 5
        assert result == 5


class TestSanitizeInput:
    """Test the sanitize_input function."""
    
    def test_positive_number(self):
        """Test with positive number."""
        assert sanitize_input(5) == 5
    
    def test_negative_number(self):
        """Test with negative number."""
        assert sanitize_input(-5) == 5
    
    def test_zero(self):
        """Test with zero."""
        assert sanitize_input(0) == 0
    
    def test_string_number(self):
        """Test with string number."""
        assert sanitize_input('10') == 10
    
    def test_negative_string(self):
        """Test with negative string number."""
        assert sanitize_input('-10') == 10
    
    def test_float_rounds_down(self):
        """Test that float is converted to int."""
        assert sanitize_input(5.9) == 5


class TestCalculateEndpoint:
    """Test the /api/v1/calculate endpoint."""
    
    def test_single_room(self, client):
        """Test calculation for a single room."""
        data = {
            'room-1': {
                'length': '10',
                'width': '12',
                'height': '8'
            }
        }
        response = client.post('/api/v1/calculate',
                              data=json.dumps(data),
                              content_type='application/json')
        assert response.status_code == 200
        result = response.get_json()
        assert 'room-1' in result
        assert result['room-1']['ft'] == 352
        assert result['room-1']['gallons'] == 2
        assert result['room-1']['room'] == '1'
        assert result['total_gallons'] == 2
    
    def test_multiple_rooms(self, client):
        """Test calculation for multiple rooms."""
        data = {
            'room-1': {
                'length': '10',
                'width': '12',
                'height': '8'
            },
            'room-2': {
                'length': '15',
                'width': '20',
                'height': '9'
            }
        }
        response = client.post('/api/v1/calculate',
                              data=json.dumps(data),
                              content_type='application/json')
        assert response.status_code == 200
        result = response.get_json()
        assert 'room-1' in result
        assert 'room-2' in result
        assert result['room-1']['room'] == '1'
        assert result['room-2']['room'] == '2'
        assert result['total_gallons'] == result['room-1']['gallons'] + result['room-2']['gallons']
    
    def test_empty_request(self, client):
        """Test with empty data."""
        response = client.post('/api/v1/calculate',
                              data=json.dumps({}),
                              content_type='application/json')
        assert response.status_code == 200
        result = response.get_json()
        assert result['total_gallons'] == 0
