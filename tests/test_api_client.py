import pytest
from unittest.mock import patch, MagicMock
from app.api_client import generate_image

@patch('app.api_client.genai.Client')
def test_generate_image_success(mock_client_class):
    """Test generating an image using Gemini API."""
    mock_client = MagicMock()
    mock_client_class.return_value = mock_client
    
    mock_image = MagicMock()
    mock_image.image.image_bytes = b"fake_image_bytes"
    mock_image.image.mime_type = "image/png"
    
    mock_result = MagicMock()
    mock_result.generated_images = [mock_image]
    
    mock_client.models.generate_images.return_value = mock_result
    
    result = generate_image("A futuristic city", "fake_key")
    
    assert result["status"] == "success"
    # Ensure it returns a data URL or valid representation
    assert result["image_url"].startswith("data:image/png;base64,")
    
    mock_client_class.assert_called_once_with(api_key="fake_key")
    mock_client.models.generate_images.assert_called_once_with(
        model='imagen-3.0-generate-002',
        prompt="A futuristic city",
        number_of_images=1,
        output_mime_type="image/jpeg",
        aspect_ratio="1:1"
    )

@patch('app.api_client.genai.Client')
def test_generate_image_failure(mock_client_class):
    """Test that a failure in the API raises an exception or returns an error."""
    mock_client = MagicMock()
    mock_client_class.return_value = mock_client
    mock_client.models.generate_images.side_effect = Exception("Gemini API Error")

    with pytest.raises(Exception, match="API Error: Gemini API Error"):
        generate_image("A failed prompt", "fake_key")
