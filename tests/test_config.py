import os
import pytest
from app import create_app

def test_app_loads_nano_banana_key_from_env(monkeypatch):
    """Test that the application configures the NANO_BANANA_KEY from the environment."""
    test_key = "test_super_secret_nano_banana_key"
    monkeypatch.setenv("NANO_BANANA_KEY", test_key)
    
    app = create_app()
    assert app.config["NANO_BANANA_KEY"] == test_key

def test_app_warns_or_fails_without_key():
    """Test that the application raises an error or sets it to None if key is missing."""
    # Ensure it's not set
    if "NANO_BANANA_KEY" in os.environ:
        del os.environ["NANO_BANANA_KEY"]
    
    app = create_app()
    assert app.config.get("NANO_BANANA_KEY") is None

def test_create_app_with_test_config():
    """Test creating the app with a specific test config."""
    app = create_app({"TESTING": True, "NANO_BANANA_KEY": "override"})
    assert app.config["TESTING"] is True
    assert app.config["NANO_BANANA_KEY"] == "override"
