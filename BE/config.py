"""
Backend API Server Configuration
Model: OpenAI gpt-4o-mini
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from parent .env
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# OpenAI API
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Default Model
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o-mini")

# Server Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))
API_DEBUG = os.getenv("API_DEBUG", "true").lower() == "true"

# CORS
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")
