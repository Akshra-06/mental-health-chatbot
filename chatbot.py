import os
import requests
from dotenv import load_dotenv
from safety import detect_crisis

# Load environment variables
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def generate_response(user_input):

    # --- Crisis Handling ---
    if detect_crisis(user_input):
        return """
I'm really sorry you're feeling this way.
You are not alone. Please consider contacting:

Kiran Mental Health Helpline (India): 1800-599-0019 (24/7)

If you're in immediate danger, please contact emergency services.
"""

    # --- Check API Key ---
    if not OPENROUTER_API_KEY:
        return "⚠️ API key not configured. Please check your .env file."

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a compassionate mental health support assistant. "
                    "Respond empathetically, calmly, and offer supportive suggestions. "
                    "Do not provide medical diagnosis. Encourage professional help when needed."
                )
            },
            {"role": "user", "content": user_input}
        ],
        "temperature": 0.7,
        "max_tokens": 300
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=headers, json=data)

        # Check HTTP errors
        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]

    except requests.exceptions.RequestException as e:
        return f"⚠️ API request failed: {str(e)}"

    except KeyError:
        return "⚠️ Unexpected API response format."