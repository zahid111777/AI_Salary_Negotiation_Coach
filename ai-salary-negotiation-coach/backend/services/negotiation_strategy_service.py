import json
from services.llm_service import call_llm


def generate_negotiation_strategy(job_title: str, offered_salary: float,
                                   market_low: float, market_mid: float, market_high: float,
                                   fairness_rating: str, years_of_experience: int,
                                   skills: list, benefits: list,
                                   preferred_provider: str = "auto") -> dict:
    system_prompt = """You are an expert salary negotiation coach. Generate a complete negotiation strategy.
Return ONLY valid JSON with no extra text, in this exact format:
{
    "counter_min": <number - minimum counter offer>,
    "counter_max": <number - maximum counter offer>,
    "justification": "<detailed reasoning for the counter offer>",
    "scripts": {
        "confident": "<full negotiation script in a confident tone>",
        "diplomatic": "<full negotiation script in a diplomatic tone>",
        "collaborative": "<full negotiation script in a collaborative tone>"
    },
    "talking_points": [
        "<talking point 1>",
        "<talking point 2>",
        "<talking point 3>"
    ],
    "benefits_advice": {
        "if_salary_firm": "<what to negotiate instead if salary ceiling is hit>",
        "recommended_asks": ["<benefit 1>", "<benefit 2>", "<benefit 3>"],
        "red_lines": ["<dealbreaker 1>", "<dealbreaker 2>"],
        "timing_advice": "<when and how to bring up negotiation>"
    }
}"""

    user_content = f"""Job: {job_title}
Offered Salary: ${offered_salary:,.0f}
Market Range: ${market_low:,.0f} (low) - ${market_mid:,.0f} (mid) - ${market_high:,.0f} (high)
Fairness: {fairness_rating}
Experience: {years_of_experience} years
Key Skills: {', '.join(skills) if skills else 'Not specified'}
Current Benefits: {', '.join(benefits) if benefits else 'Not specified'}

Generate a strategy to negotiate the best possible compensation package."""

    response, provider = call_llm(system_prompt, user_content, preferred=preferred_provider)

    try:
        text = response.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        return json.loads(text.strip())
    except json.JSONDecodeError:
        # Fallback with calculated values
        counter_min = max(offered_salary, market_mid)
        counter_max = market_high
        return {
            "counter_min": counter_min,
            "counter_max": counter_max,
            "justification": response,
            "scripts": {
                "confident": f"Based on my research, the market rate for this role is ${market_mid:,.0f}-${market_high:,.0f}. I'd like to discuss a salary of ${counter_max:,.0f}.",
                "diplomatic": f"I'm very excited about this opportunity. I've researched the market and found the typical range is ${market_mid:,.0f}-${market_high:,.0f}. Could we explore a salary closer to ${counter_min:,.0f}?",
                "collaborative": f"I want to make sure we find a number that works for both of us. Market data suggests ${market_mid:,.0f}-${market_high:,.0f} for this role. What flexibility is there?"
            },
            "talking_points": [
                f"Market data shows the typical range is ${market_low:,.0f}-${market_high:,.0f}",
                f"My {years_of_experience} years of experience adds significant value",
                "I'm confident I can deliver strong results in this role"
            ],
            "benefits_advice": {
                "if_salary_firm": "Negotiate signing bonus, equity, remote flexibility, or additional PTO",
                "recommended_asks": ["Signing bonus", "Stock options", "Remote work flexibility"],
                "red_lines": ["Below market minimum", "No benefits"],
                "timing_advice": "Negotiate after receiving the written offer, never during interviews"
            }
        }
