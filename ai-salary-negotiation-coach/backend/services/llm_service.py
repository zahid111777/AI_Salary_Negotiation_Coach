import os
import time
from typing import List, Dict, Optional, Tuple
from dotenv import load_dotenv
from services.groq_provider import call_groq, call_groq_chat, test_groq
from services.openrouter_provider import call_openrouter, call_openrouter_chat, test_openrouter
from services.openai_provider import call_openai, call_openai_chat, test_openai
from services.gemini_provider import call_gemini, call_gemini_chat, test_gemini

load_dotenv()

PROVIDER_ORDER = ["groq", "openrouter", "gemini", "openai"]

PROVIDER_CALL_MAP = {
    "groq": call_groq,
    "openrouter": call_openrouter,
    "openai": call_openai,
    "gemini": call_gemini,
}

PROVIDER_CHAT_MAP = {
    "groq": call_groq_chat,
    "openrouter": call_openrouter_chat,
    "openai": call_openai_chat,
    "gemini": call_gemini_chat,
}

PROVIDER_TEST_MAP = {
    "groq": test_groq,
    "openrouter": test_openrouter,
    "openai": test_openai,
    "gemini": test_gemini,
}

PROVIDER_KEY_ENV = {
    "groq": "GROQ_API_KEY",
    "openrouter": "OPENROUTER_API_KEY",
    "openai": "OPENAI_API_KEY",
    "gemini": "GEMINI_API_KEY",
}


def _get_provider_order(preferred: str = "auto") -> List[str]:
    if preferred != "auto" and preferred in PROVIDER_ORDER:
        order = [preferred] + [p for p in PROVIDER_ORDER if p != preferred]
        return order
    return PROVIDER_ORDER.copy()


def _is_provider_available(provider: str) -> bool:
    env_key = PROVIDER_KEY_ENV.get(provider, "")
    return bool(os.getenv(env_key, ""))


def call_llm(system_prompt: str, user_content: str, preferred: str = "auto") -> Tuple[str, str]:
    """Call LLM with fallback chain. Returns (response_text, provider_used)."""
    order = _get_provider_order(preferred)
    errors = []

    for provider in order:
        if not _is_provider_available(provider):
            continue
        call_fn = PROVIDER_CALL_MAP[provider]
        for attempt in range(2):
            try:
                result = call_fn(system_prompt, user_content)
                return result, provider
            except Exception as e:
                error_str = str(e)
                if "429" in error_str and attempt == 0:
                    time.sleep(2)
                    continue
                errors.append(f"{provider}: {error_str}")
                break

    raise RuntimeError(f"All LLM providers failed: {'; '.join(errors)}")


def call_llm_chat(system_prompt: str, messages: List[Dict], preferred: str = "auto") -> Tuple[str, str]:
    """Call LLM chat with fallback chain. Returns (response_text, provider_used)."""
    order = _get_provider_order(preferred)
    errors = []

    for provider in order:
        if not _is_provider_available(provider):
            continue
        chat_fn = PROVIDER_CHAT_MAP[provider]
        for attempt in range(2):
            try:
                result = chat_fn(system_prompt, messages)
                return result, provider
            except Exception as e:
                error_str = str(e)
                if "429" in error_str and attempt == 0:
                    time.sleep(2)
                    continue
                errors.append(f"{provider}: {error_str}")
                break

    raise RuntimeError(f"All LLM providers failed: {'; '.join(errors)}")


def test_provider(provider: str, api_key: Optional[str] = None) -> bool:
    test_fn = PROVIDER_TEST_MAP.get(provider)
    if not test_fn:
        return False
    return test_fn(api_key=api_key)


def get_provider_status() -> Dict[str, bool]:
    return {p: _is_provider_available(p) for p in PROVIDER_ORDER}
