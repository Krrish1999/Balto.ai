import pytest
import sys
import os
import json

# Add the parent directory to the path so we can import paint_calculator
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, render_template, request
from flask_bootstrap import Bootstrap
from paint_calculator.api import api, sanitize_input


@pytest.fixture
def app():
    """Create and configure a test instance of the Flask app."""
    test_app = Flask(__name__, 
                     template_folder='../paint_calculator/templates',
                     static_folder='../paint_calculator/static')
    test_app.register_blueprint(api)
    test_app.config['BOOTSTRAP_SERVE_LOCAL'] = True
    test_app.config['TESTING'] = True
    Bootstrap(test_app)
    
    # Register routes
    @test_app.route('/')
    def index():
        return render_template("index.html")

    @test_app.route('/dimensions', methods=['GET'])
    def dimensions():
        rooms = sanitize_input(request.args.get("rooms"))
        return render_template("dimensions.html", rooms=rooms)

    @test_app.route('/results', methods=['POST'])
    def results():
        dimensions_data = {}
        number_of_data_sets = int(len(request.form) / 3)
        for i in range(number_of_data_sets):
            dimensions_data[f'room-{i+1}'] = {
                f'length': request.form[f'length-{i}'],
                f'width': request.form[f'width-{i}'],
                f'height': request.form[f'height-{i}']
            }
        return render_template("results.html", dimensions_data=dimensions_data, stored_data=json.dumps(dimensions_data))
    
    yield test_app


@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()


@pytest.fixture
def runner(app):
    """A test runner for the app's Click commands."""
    return app.test_cli_runner()
