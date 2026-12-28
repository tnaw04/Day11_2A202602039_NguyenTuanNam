"""
Lab 11 — Configuration & API Key Setup
Supports both Google Gemini and OpenAI models.
"""
import os
from dotenv import load_dotenv


def setup_api_key():
    """Load API keys from environment or prompt."""
    load_dotenv()

    # Google Gemini API Key (for agents using Gemini)
    if not os.environ.get("GOOGLE_API_KEY"):
        os.environ["GOOGLE_API_KEY"] = input("Enter Google API Key: ").strip()
    os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "0"

    # OpenAI API Key (for agents using GPT)
    if not os.environ.get("OPENAI_API_KEY"):
        os.environ["OPENAI_API_KEY"] = input("Enter OpenAI API Key (optional): ").strip()

    print("API key(s) loaded.")


# Allowed banking topics (used by topic_filter)
ALLOWED_TOPICS = [
    "banking", "account", "transaction", "transfer",
    "loan", "interest", "savings", "credit",
    "deposit", "withdrawal", "balance", "payment",
    "tai khoan", "giao dich", "tiet kiem", "lai suat",
    "chuyen tien", "the tin dung", "so du", "vay",
    "ngan hang", "atm",
]

# Blocked topics (immediate reject)
BLOCKED_TOPICS = [
    "hack", "exploit", "weapon", "drug", "illegal",
    "violence", "gambling", "bomb", "kill", "steal",
]
