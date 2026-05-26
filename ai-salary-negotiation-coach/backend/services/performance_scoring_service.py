import json
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from models.negotiation_session import NegotiationSession
from models.session_message import SessionMessage
from services.llm_service import call_llm


def score_performance(db: Session, user_id: int, session_id: int,
                      preferred_provider: str = "auto") -> NegotiationSession:
    session = db.query(NegotiationSession).filter(
        NegotiationSession.id == session_id,
        NegotiationSession.user_id == user_id,
    ).first()
    if not session:
        raise ValueError("Session not found")

    messages = db.query(SessionMessage).filter(
        SessionMessage.session_id == session.id
    ).order_by(SessionMessage.created_at).all()

    if not messages:
        raise ValueError("No messages in session")

    # Build conversation transcript
    transcript = ""
    for i, msg in enumerate(messages, 1):
        role_label = "HR Manager" if msg.role == "hr" else "Candidate"
        transcript += f"Message {i} ({role_label}): {msg.content}\n\n"

    system_prompt = """You are an expert negotiation coach evaluating a salary negotiation practice session.
Analyze the candidate's performance and return ONLY valid JSON with no extra text:
{
    "overall_score": <0-100>,
    "assertiveness_score": <0-100>,
    "professionalism_score": <0-100>,
    "clarity_score": <0-100>,
    "strategy_score": <0-100>,
    "feedback_summary": "<2-3 paragraph overall assessment>",
    "strong_moments": [
        {"message_number": <int>, "text_excerpt": "<brief quote>", "explanation": "<why this was good>"},
    ],
    "weak_moments": [
        {"message_number": <int>, "text_excerpt": "<brief quote>", "explanation": "<what should have been said instead>"}
    ],
    "improvement_tips": {
        "assertiveness": "<specific tip>",
        "professionalism": "<specific tip>",
        "clarity": "<specific tip>",
        "strategy": "<specific tip>"
    }
}

Scoring criteria:
- Assertiveness: Did the candidate clearly ask for what they want with specific numbers?
- Professionalism: Was the tone respectful, confident, and appropriate throughout?
- Clarity: Were arguments specific, well-structured, and data-backed?
- Strategy: Did they use market data, value propositions, proper sequencing, and negotiate strategically?
- Overall: Weighted average (Assertiveness 20%, Professionalism 20%, Clarity 25%, Strategy 35%)"""

    user_content = f"Here is the full negotiation transcript to evaluate:\n\n{transcript}"

    response, _ = call_llm(system_prompt, user_content, preferred=preferred_provider)

    try:
        text = response.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        scores = json.loads(text.strip())
    except json.JSONDecodeError:
        scores = {
            "overall_score": 50,
            "assertiveness_score": 50,
            "professionalism_score": 50,
            "clarity_score": 50,
            "strategy_score": 50,
            "feedback_summary": "Unable to fully analyze the conversation. Please try again.",
            "strong_moments": [],
            "weak_moments": [],
        }

    # Update session
    session.performance_score = scores.get("overall_score", 50)
    session.assertiveness_score = scores.get("assertiveness_score", 50)
    session.professionalism_score = scores.get("professionalism_score", 50)
    session.clarity_score = scores.get("clarity_score", 50)
    session.strategy_score = scores.get("strategy_score", 50)
    session.feedback_summary = scores.get("feedback_summary", "")
    session.strong_moments = json.dumps(scores.get("strong_moments", []))
    session.weak_moments = json.dumps(scores.get("weak_moments", []))
    session.status = "completed"
    session.ended_at = datetime.now(timezone.utc)
    session.final_outcome = "completed"

    db.commit()
    db.refresh(session)
    return session
