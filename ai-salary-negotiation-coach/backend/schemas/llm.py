from pydantic import BaseModel
from typing import Optional


class LLMMessage(BaseModel):
    role: str  # system | user | assistant
    content: str


class ProviderStatusResponse(BaseModel):
    groq: bool = False
    openrouter: bool = False
    openai: bool = False
    gemini: bool = False
    preferred: str = "auto"


class ProviderUpdateRequest(BaseModel):
    preferred_provider: Optional[str] = None
    groq_api_key: Optional[str] = None
    openrouter_api_key: Optional[str] = None
    openai_api_key: Optional[str] = None
    gemini_api_key: Optional[str] = None


class ProviderTestRequest(BaseModel):
    provider: str
    api_key: Optional[str] = None
