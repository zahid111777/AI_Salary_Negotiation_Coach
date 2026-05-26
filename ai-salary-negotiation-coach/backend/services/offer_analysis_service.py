import json
from sqlalchemy.orm import Session
from models.offer_analysis import OfferAnalysis
from schemas.offer import OfferCreate
from services.market_benchmark_service import get_market_benchmark
from services.negotiation_strategy_service import generate_negotiation_strategy


def calculate_fairness(offered: float, low: float, mid: float, high: float) -> tuple:
    """Calculate fairness score (0-100) and rating."""
    salary_range = high - low
    if salary_range <= 0:
        return 50, "fair"

    position = (offered - low) / salary_range
    score = max(0, min(100, int(position * 100)))

    if score < 25:
        rating = "underpaid"
    elif score < 55:
        rating = "fair"
    elif score < 80:
        rating = "above_market"
    else:
        rating = "excellent"

    return score, rating


def analyze_offer(db: Session, user_id: int, offer_data: OfferCreate, preferred_provider: str = "auto") -> OfferAnalysis:
    # Get market benchmark
    benchmark = get_market_benchmark(
        job_title=offer_data.job_title,
        city=offer_data.city,
        country=offer_data.country,
        years_of_experience=offer_data.years_of_experience,
        education_level=offer_data.education_level,
        industry=offer_data.industry,
        skills=offer_data.skills,
        preferred_provider=preferred_provider,
    )

    market_low = benchmark["market_low"]
    market_mid = benchmark["market_mid"]
    market_high = benchmark["market_high"]

    # Calculate fairness
    fairness_score, fairness_rating = calculate_fairness(
        offer_data.offered_salary, market_low, market_mid, market_high
    )

    # Generate negotiation strategy
    strategy = generate_negotiation_strategy(
        job_title=offer_data.job_title,
        offered_salary=offer_data.offered_salary,
        market_low=market_low,
        market_mid=market_mid,
        market_high=market_high,
        fairness_rating=fairness_rating,
        years_of_experience=offer_data.years_of_experience,
        skills=offer_data.skills,
        benefits=offer_data.additional_benefits,
        preferred_provider=preferred_provider,
    )

    # Create DB record
    analysis = OfferAnalysis(
        user_id=user_id,
        job_title=offer_data.job_title,
        company_name=offer_data.company_name,
        industry=offer_data.industry,
        city=offer_data.city,
        country=offer_data.country,
        years_of_experience=offer_data.years_of_experience,
        education_level=offer_data.education_level,
        skills=json.dumps(offer_data.skills),
        offered_salary=offer_data.offered_salary,
        currency=offer_data.currency,
        additional_benefits=json.dumps(offer_data.additional_benefits),
        market_low=market_low,
        market_mid=market_mid,
        market_high=market_high,
        fairness_rating=fairness_rating,
        fairness_score=fairness_score,
        recommended_counter_min=strategy.get("counter_min"),
        recommended_counter_max=strategy.get("counter_max"),
        counter_justification=strategy.get("justification", ""),
        negotiation_scripts=json.dumps(strategy.get("scripts", {})),
        talking_points=json.dumps(strategy.get("talking_points", [])),
        benefits_advice=json.dumps(strategy.get("benefits_advice", {})),
        llm_provider_used=benchmark.get("provider_used", "unknown"),
    )

    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return analysis
