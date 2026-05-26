import os
from typing import List, Dict, Optional
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


def _init_gemini(api_key: Optional[str] = None):
    key = api_key or os.getenv("GEMINI_API_KEY", "")
    if not key:
        raise ValueError("Gemini API key not configured")
    genai.configure(api_key=key)
    return key


def _convert_messages_to_gemini(system_prompt: str, messages: List[Dict]) -> tuple:
    """Convert OpenAI-format messages to Gemini format."""
    history = []
    for msg in messages[:-1]:
        role = "user" if msg["role"] == "user" else "model"
        history.append({"role": role, "parts": [msg["content"]]})

    last_message = messages[-1]["content"] if messages else ""
    return history, last_message


def call_gemini(system_prompt: str, user_content: str, api_key: Optional[str] = None, model: Optional[str] = None) -> str:
    _init_gemini(api_key)
    mdl = model or os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    gem_model = genai.GenerativeModel(
        model_name=mdl,
        system_instruction=system_prompt,
    )

    response = gem_model.generate_content(user_content)
    return response.text


def call_gemini_chat(system_prompt: str, messages: List[Dict], api_key: Optional[str] = None, model: Optional[str] = None) -> str:
    _init_gemini(api_key)
    mdl = model or os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    gem_model = genai.GenerativeModel(
        model_name=mdl,
        system_instruction=system_prompt,
    )

    history, last_message = _convert_messages_to_gemini(system_prompt, messages)

    chat = gem_model.start_chat(history=history)
    response = chat.send_message(last_message)
    return response.text


def test_gemini(api_key: Optional[str] = None) -> bool:
    try:
        result = call_gemini("You are a test.", "Say 'ok'", api_key=api_key)
        return len(result) > 0
    except Exception:
        return False
