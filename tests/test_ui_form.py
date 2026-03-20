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
    
    assert "hx-indicator=\"#generate-btn\"" in html
    assert "htmx-indicator" in html
    assert "generating-text" in html

def test_home_page_is_responsive(client):
    """Test that the home page includes Tailwind responsive classes for a modern look."""
    response = client.get('/')
    html = response.data.decode('utf-8')
    
    assert "max-w-2xl" in html
    assert "w-full" in html
    assert "rounded-xl" in html
    assert "shadow-lg" in html

def test_home_page_disables_button_on_submit(client):
    """Test that the form disables the submit button during requests to prevent double submission."""
    response = client.get('/')
    html = response.data.decode('utf-8')
    
    # We will use hx-disabled-elt to disable the submit button during requests
    assert "hx-disabled-elt" in html
    assert "id=\"generate-btn\"" in html
