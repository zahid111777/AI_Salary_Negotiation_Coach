from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class NegotiationStart(BaseModel):
    offer_id: int
    session_type: str = Field(default="full_negotiation", pattern="^(full_negotiation|quick_practice|benefits_focus)$")
    company_persona: str = Field(default="standard", pattern="^(flexible|tough|standard)$")


class MessageSend(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)


class MessageResponse(BaseModel):
    id: int
    session_id: int
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class SessionResponse(BaseModel):
    id: int
    user_id: int
    offer_id: int
    session_type: str
    company_persona: str
    total_messages: int
    user_messages: int
    final_outcome: Optional[str]
    performance_score: Optional[int]
    assertiveness_score: Optional[int]
    professionalism_score: Optional[int]
    clarity_score: Optional[int]
    strategy_score: Optional[int]
    feedback_summary: Optional[str]
    strong_moments: Optional[str]
    weak_moments: Optional[str]
    status: str
    started_at: datetime
    ended_at: Optional[datetime]

    class Config:
        from_attributes = True


class SessionDetailResponse(SessionResponse):
    messages: List[MessageResponse] = []

    class Config:
        from_attributes = True


class SessionListResponse(BaseModel):
    id: int
    offer_id: int
    session_type: str
    company_persona: str
    status: str
    performance_score: Optional[int]
    total_messages: int
    started_at: datetime
    ended_at: Optional[datetime]

    class Config:
        from_attributes = True


class PerformanceScoreResponse(BaseModel):
    performance_score: Optional[int]
    assertiveness_score: Optional[int]
    professionalism_score: Optional[int]
    clarity_score: Optional[int]
    strategy_score: Optional[int]
    feedback_summary: Optional[str]
    strong_moments: Optional[str]
    weak_moments: Optional[str]
