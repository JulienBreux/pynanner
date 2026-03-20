from flask import Blueprint, render_template, request, current_app, jsonify
from app.api_client import generate_image
import logging

logger = logging.getLogger(__name__)
main_bp = Blueprint('main', __name__)

@main_bp.route('/health')
def health_check():
    """Simple health check endpoint for container orchestrators."""
    return jsonify({"status": "healthy"}), 200

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/generate', methods=['POST'])
def generate():
    prompt = request.form.get('prompt', '').strip()
    
    if not prompt:
        logger.warning("Generate image request received with empty prompt")
        return "Prompt is required", 400
        
    api_key = current_app.config.get("GEMINI_API_KEY")
    
    try:
        logger.info("Submitting image generation prompt to the API")
        result = generate_image(prompt, api_key)
        image_url = result.get('image_url')
        
        logger.info("Successfully generated image")
        hero_image = f'<img src="{image_url}" alt="Generated Image" class="max-w-full rounded-lg shadow-md mt-4">'
        history_item = f'''
        <div id="history-list" hx-swap-oob="afterbegin">
            <div class="flex-shrink-0 w-48 bg-white border border-gray-200 rounded-lg overflow-hidden shadow-sm transition-all duration-300">
                <img src="{image_url}" alt="History Image" class="w-full h-32 object-cover">
                <div class="p-2">
                    <p class="text-xs text-gray-600 truncate" title="{prompt}">{prompt}</p>
                </div>
            </div>
        </div>
        '''
        return hero_image + history_item
    except Exception as e:
        logger.error(f"Image generation failed: {str(e)}", exc_info=True)
        return f'<div class="text-red-500 mt-4">Error generating image: {str(e)}</div>', 500
