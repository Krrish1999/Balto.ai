import pytest


class TestIndexRoute:
    """Test the index route."""
    
    def test_index_loads(self, client):
        """Test that index page loads successfully."""
        response = client.get('/')
        assert response.status_code == 200
        assert b'Enter the number of rooms' in response.data
    
    def test_index_has_form(self, client):
        """Test that index page has the room input form."""
        response = client.get('/')
        assert b'<form' in response.data
        assert b'name="rooms"' in response.data


class TestDimensionsRoute:
    """Test the dimensions route."""
    
    def test_dimensions_with_one_room(self, client):
        """Test dimensions page with one room."""
        response = client.get('/dimensions?rooms=1')
        assert response.status_code == 200
        assert b'Room Number' in response.data
        assert b'Length' in response.data
        assert b'Width' in response.data
        assert b'Height' in response.data
    
    def test_dimensions_with_multiple_rooms(self, client):
        """Test dimensions page with multiple rooms."""
        response = client.get('/dimensions?rooms=3')
        assert response.status_code == 200
        # Check that we have inputs for 3 rooms (0, 1, 2)
        assert b'name="length-0"' in response.data
        assert b'name="length-1"' in response.data
        assert b'name="length-2"' in response.data
    
    def test_dimensions_sanitizes_negative(self, client):
        """Test that negative room numbers are sanitized."""
        response = client.get('/dimensions?rooms=-5')
        assert response.status_code == 200
        # Should create 5 room inputs (sanitized to positive)
        assert b'name="length-4"' in response.data


class TestResultsRoute:
    """Test the results route."""
    
    def test_results_with_single_room(self, client):
        """Test results page with single room data."""
        data = {
            'length-0': '10',
            'width-0': '12',
            'height-0': '8'
        }
        response = client.post('/results', data=data)
        assert response.status_code == 200
        assert b'Paint Calculation Results' in response.data
        assert b'View Results' in response.data
    
    def test_results_with_multiple_rooms(self, client):
        """Test results page with multiple rooms."""
        data = {
            'length-0': '10',
            'width-0': '12',
            'height-0': '8',
            'length-1': '15',
            'width-1': '20',
            'height-1': '9'
        }
        response = client.post('/results', data=data)
        assert response.status_code == 200
        assert b'room-1' in response.data
        assert b'room-2' in response.data
    
    def test_results_has_modal(self, client):
        """Test that results page has modal for displaying results."""
        data = {
            'length-0': '10',
            'width-0': '12',
            'height-0': '8'
        }
        response = client.post('/results', data=data)
        assert response.status_code == 200
        assert b'resultsModal' in response.data
        assert b'Total Gallons Required' in response.data


class TestFullFlow:
    """Test the complete user flow."""
    
    def test_complete_flow_single_room(self, client):
        """Test complete flow from index to results for single room."""
        # Step 1: Load index
        response = client.get('/')
        assert response.status_code == 200
        
        # Step 2: Submit number of rooms
        response = client.get('/dimensions?rooms=1')
        assert response.status_code == 200
        
        # Step 3: Submit dimensions
        data = {
            'length-0': '10',
            'width-0': '12',
            'height-0': '8'
        }
        response = client.post('/results', data=data)
        assert response.status_code == 200
        assert b'View Results' in response.data
    
    def test_complete_flow_multiple_rooms(self, client):
        """Test complete flow for multiple rooms."""
        # Step 1: Load index
        response = client.get('/')
        assert response.status_code == 200
        
        # Step 2: Submit number of rooms
        response = client.get('/dimensions?rooms=3')
        assert response.status_code == 200
        
        # Step 3: Submit dimensions for all rooms
        data = {
            'length-0': '10',
            'width-0': '12',
            'height-0': '8',
            'length-1': '15',
            'width-1': '20',
            'height-1': '9',
            'length-2': '8',
            'width-2': '10',
            'height-2': '7'
        }
        response = client.post('/results', data=data)
        assert response.status_code == 200
