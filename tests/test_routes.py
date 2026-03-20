import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app({"TESTING": True})
    with app.test_client() as client:
        yield client

def test_home_page_returns_200(client):
    """Test that the home page returns a successful 200 response."""
    response = client.get('/')
    assert response.status_code == 200

def test_home_page_content(client):
    """Test that the home page contains basic HTML structure."""
    response = client.get('/')
    html = response.data.decode('utf-8')
    assert "<!DOCTYPE html>" in html
    assert "<title>pynanner</title>" in html
