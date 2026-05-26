import json
from services.llm_service import call_llm


def get_market_benchmark(job_title: str, city: str, country: str, years_of_experience: int,
                         education_level: str, industry: str, skills: list,
                         preferred_provider: str = "auto") -> dict:
    system_prompt = """You are a salary market research analyst. Given job details, estimate the market salary range.
Return ONLY valid JSON with no extra text, in this exact format:
{
    "market_low": <number>,
    "market_mid": <number>,
    "market_high": <number>,
    "confidence": "<high|medium|low>",
    "notes": "<brief note about the estimate>"
}
All salary values should be annual amounts in USD. Base estimates on typical market data for the given role, location, experience, and industry."""

    user_content = f"""Job Title: {job_title}
City: {city}, Country: {country}
Industry: {industry}
Years of Experience: {years_of_experience}
Education: {education_level}
Key Skills: {', '.join(skills) if skills else 'Not specified'}"""

    response, provider = call_llm(system_prompt, user_content, preferred=preferred_provider)

    # Parse JSON from response
    try:
        # Try to extract JSON from response
        text = response.strip()
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        data = json.loads(text.strip())
        data["provider_used"] = provider
        return data
    except json.JSONDecodeError:
        # Retry with a stricter prompt
        retry_prompt = system_prompt + "\nIMPORTANT: Return ONLY the JSON object, no markdown, no explanation."
        response2, provider2 = call_llm(retry_prompt, user_content, preferred=preferred_provider)
        text2 = response2.strip()
        if text2.startswith("```"):
            text2 = text2.split("```")[1]
            if text2.startswith("json"):
                text2 = text2[4:]
        data = json.loads(text2.strip())
        data["provider_used"] = provider2
        return data
