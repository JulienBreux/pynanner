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
    show_footer = not current_app.config.get('HIDE_FOOTER_MENTION', False)
    return render_template('index.html', show_footer=show_footer)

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
        
        buttons_html = f'''
        <div class="absolute top-2 right-2 flex gap-2 opacity-0 group-hover:opacity-100 transition-opacity z-10">
            <button type="button" data-action="copy" data-prompt="{prompt}" class="bg-white/90 hover:bg-white text-gray-700 p-2 rounded-md shadow-sm transition-colors" title="Copy Image">
                <svg width="16" height="16" class="icon-default"><use href="#icon-copy"></use></svg>
                <svg width="16" height="16" class="icon-success hidden text-green-600"><use href="#icon-check"></use></svg>
            </button>
            <button type="button" data-action="save" data-prompt="{prompt}" class="bg-white/90 hover:bg-white text-gray-700 p-2 rounded-md shadow-sm transition-colors" title="Save Image">
                <svg width="16" height="16" class="icon-default"><use href="#icon-save"></use></svg>
                <svg width="16" height="16" class="icon-success hidden text-green-600"><use href="#icon-check"></use></svg>
            </button>
        </div>
        '''
        
        hero_image = f'<div class="relative group inline-block mt-4"><img src="{image_url}" alt="Generated Image" class="max-w-full rounded-lg shadow-md block">{buttons_html}</div>'
        
        history_item = f'''
        <div id="history-list" hx-swap-oob="afterbegin">
            <div class="relative group flex-shrink-0 w-48 bg-white border border-gray-200 rounded-lg overflow-hidden shadow-sm transition-all duration-300">
                <img src="{image_url}" alt="History Image" class="w-full h-32 object-cover">
                {buttons_html}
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
