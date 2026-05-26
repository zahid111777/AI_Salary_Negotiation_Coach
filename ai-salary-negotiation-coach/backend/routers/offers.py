from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.user import User
from models.offer_analysis import OfferAnalysis
from schemas.offer import OfferCreate, OfferResponse, OfferListResponse
from services.auth_service import get_current_user
from services.offer_analysis_service import analyze_offer

router = APIRouter(prefix="/offers", tags=["Offers"])


@router.post("/analyze", response_model=OfferResponse, status_code=201)
def create_analysis(
    data: OfferCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        analysis = analyze_offer(db, current_user.id, data, current_user.preferred_provider)
        return analysis
    except RuntimeError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("", response_model=List[OfferListResponse])
def list_offers(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    offers = db.query(OfferAnalysis).filter(
        OfferAnalysis.user_id == current_user.id
    ).order_by(OfferAnalysis.created_at.desc()).all()
    return offers


@router.get("/{offer_id}", response_model=OfferResponse)
def get_offer(
    offer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    offer = db.query(OfferAnalysis).filter(
        OfferAnalysis.id == offer_id,
        OfferAnalysis.user_id == current_user.id,
    ).first()
    if not offer:
        raise HTTPException(status_code=404, detail="Offer not found")
    return offer


@router.delete("/{offer_id}", status_code=204)
def delete_offer(
    offer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    offer = db.query(OfferAnalysis).filter(
        OfferAnalysis.id == offer_id,
        OfferAnalysis.user_id == current_user.id,
    ).first()
    if not offer:
        raise HTTPException(status_code=404, detail="Offer not found")
    db.delete(offer)
    db.commit()


@router.get("/{offer_id}/strategy")
def get_strategy(
    offer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    offer = db.query(OfferAnalysis).filter(
        OfferAnalysis.id == offer_id,
        OfferAnalysis.user_id == current_user.id,
    ).first()
    if not offer:
        raise HTTPException(status_code=404, detail="Offer not found")

    import json
    return {
        "counter_min": offer.recommended_counter_min,
        "counter_max": offer.recommended_counter_max,
        "justification": offer.counter_justification,
        "scripts": json.loads(offer.negotiation_scripts) if offer.negotiation_scripts else {},
        "talking_points": json.loads(offer.talking_points) if offer.talking_points else [],
        "benefits_advice": json.loads(offer.benefits_advice) if offer.benefits_advice else {},
    }
