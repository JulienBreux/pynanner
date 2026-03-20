import pytest
from unittest.mock import patch
from app import create_app

@pytest.fixture
def client():
    app = create_app({"TESTING": True, "GEMINI_API_KEY": "test_key"})
    with app.test_client() as client:
        yield client

@patch('app.routes.generate_image')
def test_generate_route_success(mock_generate, client):
    """Test the /generate route successfully returns an image response and history swap."""
    # Mock the API client response
    mock_generate.return_value = {"status": "success", "image_url": "data:image/png;base64,fake_data"}
    
    # Send a POST request to the endpoint
    response = client.post('/generate', data={"prompt": "A test prompt"})
    
    # We expect an HTML snippet back for HTMX to render
    assert response.status_code == 200
    html = response.data.decode('utf-8')
    assert '<img' in html
    assert 'src="data:image/png;base64,fake_data"' in html
    
    # Check for HTMX out-of-band swap for history
    assert 'hx-swap-oob="afterbegin"' in html
    assert 'id="history-list"' in html
    assert 'A test prompt' in html
    
    # Check for save and copy buttons in hero image
    assert 'button' in html
    assert 'data-action="save"' in html
    assert 'data-action="copy"' in html
    assert 'data-prompt="A test prompt"' in html
    
    mock_generate.assert_called_once_with("A test prompt", "test_key")

@patch('app.routes.generate_image')
def test_generate_route_missing_prompt(mock_generate, client):
    """Test the /generate route without a prompt."""
    response = client.post('/generate', data={"prompt": ""})
    
    assert response.status_code == 400
    assert "Prompt is required" in response.data.decode('utf-8')
    mock_generate.assert_not_called()

@patch('app.routes.generate_image')
def test_generate_route_api_error(mock_generate, client):
    """Test the /generate route when the API client fails."""
    mock_generate.side_effect = Exception("Gemini API Error")
    
    response = client.post('/generate', data={"prompt": "A test prompt"})
    
    assert response.status_code == 500
    assert "Error generating image: Gemini API Error" in response.data.decode('utf-8')
