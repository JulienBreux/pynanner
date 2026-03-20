import os
import logging
from flask import Flask
from dotenv import load_dotenv

def create_app(test_config=None):
    load_dotenv()
    
    # Configure basic logging for Docker/Cloud environments
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    app = Flask(__name__, instance_relative_config=True)
    
    # Load configuration
    app.config.from_mapping(
        SECRET_KEY=os.getenv("FLASK_SECRET_KEY", "dev"),
        GEMINI_API_KEY=os.getenv("GEMINI_API_KEY"),
        HIDE_FOOTER_MENTION=os.getenv("HIDE_FOOTER_MENTION", "false").lower() in ("true", "1", "t", "y", "yes")
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile("config.py", silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)
        
    from app.routes import main_bp
    app.register_blueprint(main_bp)
    
    return app
