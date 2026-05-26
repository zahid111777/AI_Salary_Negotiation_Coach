from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base


class NegotiationSession(Base):
    __tablename__ = "negotiation_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    offer_id = Column(Integer, ForeignKey("offer_analyses.id"), nullable=False)

    session_type = Column(String(30), default="full_negotiation")  # full_negotiation|quick_practice|benefits_focus
    company_persona = Column(String(20), default="standard")  # flexible|tough|standard
    total_messages = Column(Integer, default=0)
    user_messages = Column(Integer, default=0)
    final_outcome = Column(String(30), nullable=True)  # accepted|rejected|counter_offered|still_negotiating

    performance_score = Column(Integer, nullable=True)  # 0-100
    assertiveness_score = Column(Integer, nullable=True)
    professionalism_score = Column(Integer, nullable=True)
    clarity_score = Column(Integer, nullable=True)
    strategy_score = Column(Integer, nullable=True)
    feedback_summary = Column(Text, nullable=True)
    strong_moments = Column(Text, nullable=True)  # JSON array
    weak_moments = Column(Text, nullable=True)  # JSON array

    status = Column(String(20), default="in_progress")  # in_progress|completed|abandoned
    started_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    ended_at = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="negotiation_sessions")
    offer = relationship("OfferAnalysis", back_populates="negotiation_sessions")
    messages = relationship("SessionMessage", back_populates="session", cascade="all, delete-orphan", order_by="SessionMessage.created_at")
