import requests
import os
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()


def call_groq(system_prompt: str, user_content: str, api_key: Optional[str] = None, model: Optional[str] = None) -> str:
    key = api_key or os.getenv("GROQ_API_KEY", "")
    mdl = model or os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    if not key:
        raise ValueError("Groq API key not configured")

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        json={
            "model": mdl,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            "temperature": 0.7,
            "max_tokens": 4096,
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def call_groq_chat(system_prompt: str, messages: List[Dict], api_key: Optional[str] = None, model: Optional[str] = None) -> str:
    key = api_key or os.getenv("GROQ_API_KEY", "")
    mdl = model or os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    if not key:
        raise ValueError("Groq API key not configured")

    all_messages = [{"role": "system", "content": system_prompt}] + messages

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        json={
            "model": mdl,
            "messages": all_messages,
            "temperature": 0.7,
            "max_tokens": 4096,
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def test_groq(api_key: Optional[str] = None) -> bool:
    try:
        result = call_groq("You are a test.", "Say 'ok'", api_key=api_key)
        return len(result) > 0
    except Exception:
        return False
