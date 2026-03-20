from flask import Blueprint, render_template, request, current_app
from app.api_client import generate_image

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/generate', methods=['POST'])
def generate():
    prompt = request.form.get('prompt', '').strip()
    
    if not prompt:
        return "Prompt is required", 400
        
    api_key = current_app.config.get("GEMINI_API_KEY")
    
    try:
        result = generate_image(prompt, api_key)
        # Expected response: {"status": "success", "image_url": "..."}
        # In this implementation, we map Gemini behavior (even if mocked as Nano Banana code from previous phase)
        # Wait, the previous test was mocked with {"status": "success", "image_url": "http://example.com/test.png"}
        # Let's use this.
        image_url = result.get('image_url')
        
        return f'<img src="{image_url}" alt="Generated Image" class="max-w-full rounded-lg shadow-md mt-4">'
    except Exception as e:
        return f'<div class="text-red-500 mt-4">Error generating image: {str(e)}</div>', 500
