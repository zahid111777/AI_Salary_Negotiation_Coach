from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class OfferAnalysis(Base):
    __tablename__ = "offer_analyses"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    job_title = Column(String(255), nullable=False)
    company_name = Column(String(255), nullable=True)
    industry = Column(String(255), nullable=False)
    city = Column(String(255), nullable=False)
    country = Column(String(255), nullable=False)
    years_of_experience = Column(Integer, nullable=False)
    education_level = Column(String(50), nullable=False)  # bachelors|masters|phd|diploma|other
    skills = Column(Text, nullable=True)  # JSON array
    offered_salary = Column(Float, nullable=False)
    currency = Column(String(10), default="USD")
    additional_benefits = Column(Text, nullable=True)  # JSON array

    market_low = Column(Float, nullable=True)
    market_mid = Column(Float, nullable=True)
    market_high = Column(Float, nullable=True)
    fairness_rating = Column(String(20), nullable=True)  # underpaid|fair|above_market|excellent
    fairness_score = Column(Integer, nullable=True)  # 0-100

    recommended_counter_min = Column(Float, nullable=True)
    recommended_counter_max = Column(Float, nullable=True)
    counter_justification = Column(Text, nullable=True)

    negotiation_scripts = Column(Text, nullable=True)  # JSON: {confident, diplomatic, collaborative}
    talking_points = Column(Text, nullable=True)  # JSON array
    benefits_advice = Column(Text, nullable=True)  # JSON

    llm_provider_used = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    user = relationship("User", back_populates="offer_analyses")
    negotiation_sessions = relationship("NegotiationSession", back_populates="offer", cascade="all, delete-orphan")
