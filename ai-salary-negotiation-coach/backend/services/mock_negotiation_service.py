import json
from typing import List, Dict
from sqlalchemy.orm import Session
from models.negotiation_session import NegotiationSession
from models.session_message import SessionMessage
from models.offer_analysis import OfferAnalysis
from services.llm_service import call_llm_chat


PERSONA_PROMPTS = {
    "flexible": "You are a friendly HR manager who is willing to negotiate. You have budget flexibility and want to make the candidate happy. You can go up to 15% above the initial offer. You're open to discussing benefits, signing bonuses, and flexible work arrangements.",
    "standard": "You are a professional HR manager with some negotiation flexibility. You can offer up to 8-10% above the initial offer. You'll push back on unreasonable demands but are willing to find middle ground. You'll try to sell non-salary benefits when pressed on salary.",
    "tough": "You are a firm HR manager who strongly believes the offer is competitive. You have very limited budget flexibility (max 3-5% increase). You push back on most requests, cite company policy, and try to close the deal at or near the original offer. You're not rude, just firm and business-focused."
}


def get_hr_system_prompt(offer: OfferAnalysis, persona: str, session_type: str) -> str:
    base = PERSONA_PROMPTS.get(persona, PERSONA_PROMPTS["standard"])

    return f"""{base}

ROLE: You are playing the role of an HR Manager / Recruiter at {offer.company_name or 'the company'}.
CONTEXT: You have extended a job offer for the position of {offer.job_title}.
OFFERED SALARY: ${offer.offered_salary:,.0f} {offer.currency}
INDUSTRY: {offer.industry}
LOCATION: {offer.city}, {offer.country}

RULES:
- Stay in character at all times as the HR manager
- Be realistic — respond naturally to good arguments with flexibility, push back on weak ones
- Ask clarifying questions when the candidate is vague
- Try to sell non-salary benefits when salary is firmly pushed
- Keep responses concise (2-4 paragraphs max)
- If the candidate makes a strong case with market data, acknowledge it
- Try to reach a conclusion within 10-15 exchanges
- Never break character or mention you're an AI
- End the negotiation naturally when appropriate (offer accepted, final counter, or impasse)

SESSION TYPE: {session_type}"""


def start_negotiation(db: Session, user_id: int, offer_id: int,
                      session_type: str, persona: str,
                      preferred_provider: str = "auto") -> NegotiationSession:
    offer = db.query(OfferAnalysis).filter(
        OfferAnalysis.id == offer_id,
        OfferAnalysis.user_id == user_id
    ).first()
    if not offer:
        raise ValueError("Offer not found")

    session = NegotiationSession(
        user_id=user_id,
        offer_id=offer_id,
        session_type=session_type,
        company_persona=persona,
    )
    db.add(session)
    db.commit()
    db.refresh(session)

    # Generate HR opening message
    system_prompt = get_hr_system_prompt(offer, persona, session_type)
    opening_prompt = [{"role": "user", "content": "Start the negotiation. Make your opening statement presenting the offer to the candidate."}]

    hr_response, _ = call_llm_chat(system_prompt, opening_prompt, preferred=preferred_provider)

    # Save HR opening message
    hr_message = SessionMessage(
        session_id=session.id,
        role="hr",
        content=hr_response,
    )
    db.add(hr_message)
    session.total_messages = 1
    db.commit()
    db.refresh(session)

    return session


def send_message(db: Session, user_id: int, session_id: int, user_content: str,
                 preferred_provider: str = "auto") -> SessionMessage:
    session = db.query(NegotiationSession).filter(
        NegotiationSession.id == session_id,
        NegotiationSession.user_id == user_id,
        NegotiationSession.status == "in_progress"
    ).first()
    if not session:
        raise ValueError("Session not found or already ended")

    offer = db.query(OfferAnalysis).filter(OfferAnalysis.id == session.offer_id).first()
    if not offer:
        raise ValueError("Offer not found")

    # Save user message
    user_msg = SessionMessage(
        session_id=session.id,
        role="user",
        content=user_content,
    )
    db.add(user_msg)
    session.total_messages += 1
    session.user_messages += 1
    db.commit()

    # Build conversation history
    messages = db.query(SessionMessage).filter(
        SessionMessage.session_id == session.id
    ).order_by(SessionMessage.created_at).all()

    chat_messages = []
    for msg in messages:
        role = "assistant" if msg.role == "hr" else "user"
        chat_messages.append({"role": role, "content": msg.content})

    system_prompt = get_hr_system_prompt(offer, session.company_persona, session.session_type)
    hr_response, _ = call_llm_chat(system_prompt, chat_messages, preferred=preferred_provider)

    # Save HR response
    hr_msg = SessionMessage(
        session_id=session.id,
        role="hr",
        content=hr_response,
    )
    db.add(hr_msg)
    session.total_messages += 1
    db.commit()
    db.refresh(hr_msg)

    return hr_msg
