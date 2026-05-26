from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class OfferCreate(BaseModel):
    job_title: str = Field(..., min_length=2, max_length=255)
    company_name: Optional[str] = None
    industry: str = Field(..., min_length=2, max_length=255)
    city: str = Field(..., min_length=2, max_length=255)
    country: str = Field(..., min_length=2, max_length=255)
    years_of_experience: int = Field(..., ge=0, le=50)
    education_level: str = Field(..., pattern="^(bachelors|masters|phd|diploma|other)$")
    skills: List[str] = []
    offered_salary: float = Field(..., gt=1000)
    currency: str = Field(default="USD", max_length=10)
    additional_benefits: List[str] = []


class OfferResponse(BaseModel):
    id: int
    user_id: int
    job_title: str
    company_name: Optional[str]
    industry: str
    city: str
    country: str
    years_of_experience: int
    education_level: str
    skills: Optional[str]
    offered_salary: float
    currency: str
    additional_benefits: Optional[str]
    market_low: Optional[float]
    market_mid: Optional[float]
    market_high: Optional[float]
    fairness_rating: Optional[str]
    fairness_score: Optional[int]
    recommended_counter_min: Optional[float]
    recommended_counter_max: Optional[float]
    counter_justification: Optional[str]
    negotiation_scripts: Optional[str]
    talking_points: Optional[str]
    benefits_advice: Optional[str]
    llm_provider_used: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class OfferListResponse(BaseModel):
    id: int
    job_title: str
    company_name: Optional[str]
    offered_salary: float
    currency: str
    fairness_rating: Optional[str]
    fairness_score: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True
