from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from database import get_db
from models.user import User
from models.offer_analysis import OfferAnalysis
from models.negotiation_session import NegotiationSession
from schemas.user import UserResponse
from services.auth_service import get_current_admin

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/stats")
def get_stats(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin),
):
    total_users = db.query(func.count(User.id)).scalar()
    active_users = db.query(func.count(User.id)).filter(User.is_active == True).scalar()
    total_analyses = db.query(func.count(OfferAnalysis.id)).scalar()
    total_sessions = db.query(func.count(NegotiationSession.id)).scalar()
    completed_sessions = db.query(func.count(NegotiationSession.id)).filter(
        NegotiationSession.status == "completed"
    ).scalar()
    avg_score = db.query(func.avg(NegotiationSession.performance_score)).filter(
        NegotiationSession.performance_score.isnot(None)
    ).scalar()

    return {
        "total_users": total_users,
        "active_users": active_users,
        "total_analyses": total_analyses,
        "total_sessions": total_sessions,
        "completed_sessions": completed_sessions,
        "average_performance_score": round(avg_score, 1) if avg_score else None,
    }


@router.get("/users", response_model=List[UserResponse])
def list_users(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin),
):
    users = db.query(User).order_by(User.created_at.desc()).all()
    return users


@router.put("/users/{user_id}/deactivate")
def deactivate_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.id == admin.id:
        raise HTTPException(status_code=400, detail="Cannot deactivate yourself")

    user.is_active = not user.is_active
    db.commit()
    return {"message": f"User {'deactivated' if not user.is_active else 'activated'}", "is_active": user.is_active}
