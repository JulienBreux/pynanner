import requests

def generate_image(prompt: str, api_key: str) -> dict:
    """
    Submits a prompt to the Nano Banana API to generate an image.
    
    Args:
        prompt (str): The text prompt for image generation.
        api_key (str): The Nano Banana security key.
        
    Returns:
        dict: The JSON payload containing the generated image details or error info.
        
    Raises:
        Exception: If the API request fails.
    """
    url = "https://api.nanobanana.example/v1/generate"
    headers = {
        "Authorization": f"Bearer {api_key}"
    }
    payload = {
        "prompt": prompt
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        raise Exception(f"API Error: {str(e)}") from e
