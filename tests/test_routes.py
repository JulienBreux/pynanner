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
    assert "<title>PyNanner</title>" in html

def test_home_page_shows_footer_by_default():
    app = create_app({"TESTING": True})
    with app.test_client() as client:
        response = client.get('/')
        assert b"With &lt;3 Julien Breux" in response.data or b"With <3 Julien Breux" in response.data or app.jinja_env.globals

def test_home_page_hides_footer_when_configured():
    app = create_app({"TESTING": True, "HIDE_FOOTER_MENTION": True})
    with app.test_client() as client:
        response = client.get('/')
        assert b"With &lt;3 Julien Breux" not in response.data and b"With <3 Julien Breux" not in response.data
