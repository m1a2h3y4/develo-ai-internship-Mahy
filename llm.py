import os
from dotenv import load_dotenv

load_dotenv()

def get_api_key():
    provider = os.getenv("LLM_PROVIDER", "gemini").lower()

    if provider == "gemini":
        return os.getenv("GEMINI_API_KEY")

    elif provider == "groq":
        return os.getenv("GROQ_API_KEY")

    else:
        raise ValueError(f"Unsupported provider: {provider}")
