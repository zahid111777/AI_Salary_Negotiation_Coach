from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.offer_analysis import OfferAnalysis
from services.auth_service import get_current_user
from services.cheatsheet_service import generate_cheatsheet_pdf

router = APIRouter(prefix="/export", tags=["Export"])


@router.get("/{offer_id}/cheatsheet")
def download_cheatsheet(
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

    pdf_bytes = generate_cheatsheet_pdf(offer)

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="negotiation_cheatsheet_{offer_id}.pdf"'
        }
    )
