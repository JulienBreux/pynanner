import os
from flask import Flask
from dotenv import load_dotenv

def create_app(test_config=None):
    load_dotenv()
    
    app = Flask(__name__, instance_relative_config=True)
    
    # Load configuration
    app.config.from_mapping(
        SECRET_KEY=os.getenv("FLASK_SECRET_KEY", "dev"),
        GEMINI_API_KEY=os.getenv("GEMINI_API_KEY"),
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
