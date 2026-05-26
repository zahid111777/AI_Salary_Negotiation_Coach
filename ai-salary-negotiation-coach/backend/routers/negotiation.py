from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.user import User
from models.negotiation_session import NegotiationSession
from models.session_message import SessionMessage
from schemas.negotiation import (
    NegotiationStart, MessageSend, MessageResponse,
    SessionResponse, SessionDetailResponse, SessionListResponse,
    PerformanceScoreResponse
)
from services.auth_service import get_current_user
from services.mock_negotiation_service import start_negotiation, send_message
from services.performance_scoring_service import score_performance

router = APIRouter(prefix="/negotiate", tags=["Negotiation"])


@router.post("/start", response_model=SessionDetailResponse, status_code=201)
def start_session(
    data: NegotiationStart,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        session = start_negotiation(
            db, current_user.id, data.offer_id,
            data.session_type, data.company_persona,
            current_user.preferred_provider
        )
        # Reload with messages
        db.refresh(session)
        return session
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))


@router.get("/sessions", response_model=List[SessionListResponse])
def list_sessions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    sessions = db.query(NegotiationSession).filter(
        NegotiationSession.user_id == current_user.id
    ).order_by(NegotiationSession.started_at.desc()).all()
    return sessions


@router.get("/sessions/{session_id}", response_model=SessionDetailResponse)
def get_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    session = db.query(NegotiationSession).filter(
        NegotiationSession.id == session_id,
        NegotiationSession.user_id == current_user.id,
    ).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session


@router.post("/sessions/{session_id}/message", response_model=MessageResponse)
def post_message(
    session_id: int,
    data: MessageSend,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        hr_response = send_message(
            db, current_user.id, session_id, data.content,
            current_user.preferred_provider
        )
        return hr_response
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))


@router.post("/sessions/{session_id}/end", response_model=SessionResponse)
def end_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        session = score_performance(db, current_user.id, session_id, current_user.preferred_provider)
        return session
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))


@router.get("/sessions/{session_id}/score", response_model=PerformanceScoreResponse)
def get_score(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    session = db.query(NegotiationSession).filter(
        NegotiationSession.id == session_id,
        NegotiationSession.user_id == current_user.id,
    ).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return PerformanceScoreResponse(
        performance_score=session.performance_score,
        assertiveness_score=session.assertiveness_score,
        professionalism_score=session.professionalism_score,
        clarity_score=session.clarity_score,
        strategy_score=session.strategy_score,
        feedback_summary=session.feedback_summary,
        strong_moments=session.strong_moments,
        weak_moments=session.weak_moments,
    )
