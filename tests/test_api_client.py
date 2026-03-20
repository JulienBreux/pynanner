import pytest
from unittest.mock import patch, MagicMock
from app.api_client import generate_image

@patch('app.api_client.requests.post')
def test_generate_image_success(mock_post):
    """Test generating an image successfully returns the expected payload."""
    mock_response = MagicMock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"status": "success", "image_url": "http://example.com/image.png"}
    mock_post.return_value = mock_response

    result = generate_image("A futuristic city", "fake_key")
    
    assert result == {"status": "success", "image_url": "http://example.com/image.png"}
    mock_post.assert_called_once_with(
        "https://api.nanobanana.example/v1/generate",
        json={"prompt": "A futuristic city"},
        headers={"Authorization": "Bearer fake_key"}
    )

@patch('app.api_client.requests.post')
def test_generate_image_failure(mock_post):
    """Test that a failure in the API raises an exception or returns an error."""
    mock_response = MagicMock()
    # Simulate an error
    mock_response.raise_for_status.side_effect = Exception("API Error")
    mock_post.return_value = mock_response

    with pytest.raises(Exception, match="API Error"):
        generate_image("A failed prompt", "fake_key")
