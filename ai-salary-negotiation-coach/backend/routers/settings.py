from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from schemas.llm import ProviderStatusResponse, ProviderUpdateRequest, ProviderTestRequest
from services.auth_service import get_current_user
from services.encryption_service import encrypt_value, decrypt_value
from services.llm_service import test_provider, get_provider_status

router = APIRouter(prefix="/settings", tags=["Settings"])


@router.get("/providers", response_model=ProviderStatusResponse)
def get_providers(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    status = get_provider_status()
    # Check user-specific keys too
    has_groq = bool(current_user.encrypted_groq_key) or status.get("groq", False)
    has_openrouter = bool(current_user.encrypted_openrouter_key) or status.get("openrouter", False)
    has_openai = bool(current_user.encrypted_openai_key) or status.get("openai", False)
    has_gemini = bool(current_user.encrypted_gemini_key) or status.get("gemini", False)

    return ProviderStatusResponse(
        groq=has_groq,
        openrouter=has_openrouter,
        openai=has_openai,
        gemini=has_gemini,
        preferred=current_user.preferred_provider,
    )


@router.put("/providers", response_model=ProviderStatusResponse)
def update_providers(
    data: ProviderUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if data.preferred_provider:
        current_user.preferred_provider = data.preferred_provider
    if data.groq_api_key:
        current_user.encrypted_groq_key = encrypt_value(data.groq_api_key)
    if data.openrouter_api_key:
        current_user.encrypted_openrouter_key = encrypt_value(data.openrouter_api_key)
    if data.openai_api_key:
        current_user.encrypted_openai_key = encrypt_value(data.openai_api_key)
    if data.gemini_api_key:
        current_user.encrypted_gemini_key = encrypt_value(data.gemini_api_key)

    db.commit()
    db.refresh(current_user)

    return ProviderStatusResponse(
        groq=bool(current_user.encrypted_groq_key),
        openrouter=bool(current_user.encrypted_openrouter_key),
        openai=bool(current_user.encrypted_openai_key),
        gemini=bool(current_user.encrypted_gemini_key),
        preferred=current_user.preferred_provider,
    )


@router.post("/providers/test")
def test_connection(
    data: ProviderTestRequest,
    current_user: User = Depends(get_current_user),
):
    api_key = data.api_key
    if not api_key:
        # Try to use stored key
        key_map = {
            "groq": current_user.encrypted_groq_key,
            "openrouter": current_user.encrypted_openrouter_key,
            "openai": current_user.encrypted_openai_key,
            "gemini": current_user.encrypted_gemini_key,
        }
        encrypted = key_map.get(data.provider)
        if encrypted:
            api_key = decrypt_value(encrypted)

    success = test_provider(data.provider, api_key=api_key)
    return {"provider": data.provider, "success": success}
