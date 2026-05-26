import requests
import os
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()


def call_openrouter(system_prompt: str, user_content: str, api_key: Optional[str] = None, model: Optional[str] = None) -> str:
    key = api_key or os.getenv("OPENROUTER_API_KEY", "")
    mdl = model or os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3-70b-instruct:free")
    if not key:
        raise ValueError("OpenRouter API key not configured")

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:3000",
            "X-Title": "AI Salary Negotiation Coach",
        },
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


def call_openrouter_chat(system_prompt: str, messages: List[Dict], api_key: Optional[str] = None, model: Optional[str] = None) -> str:
    key = api_key or os.getenv("OPENROUTER_API_KEY", "")
    mdl = model or os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3-70b-instruct:free")
    if not key:
        raise ValueError("OpenRouter API key not configured")

    all_messages = [{"role": "system", "content": system_prompt}] + messages

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost:3000",
            "X-Title": "AI Salary Negotiation Coach",
        },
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


def test_openrouter(api_key: Optional[str] = None) -> bool:
    try:
        result = call_openrouter("You are a test.", "Say 'ok'", api_key=api_key)
        return len(result) > 0
    except Exception:
        return False
