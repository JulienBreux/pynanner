import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app({"TESTING": True})
    with app.test_client() as client:
        yield client

def test_home_page_contains_htmx_form(client):
    """Test that the home page contains the HTMX form for generating images."""
    response = client.get('/')
    html = response.data.decode('utf-8')
    
    assert "hx-post=\"/generate\"" in html
    assert "name=\"prompt\"" in html
    assert "<button" in html
    assert "hx-target=\"#image-container\"" in html

def test_home_page_contains_loading_indicator(client):
    """Test that the home page contains an htmx indicator for loading states."""
    response = client.get('/')
    html = response.data.decode('utf-8')
    
    assert "hx-indicator=\"#spinner\"" in html
    assert "id=\"spinner\"" in html
    assert "htmx-indicator" in html

