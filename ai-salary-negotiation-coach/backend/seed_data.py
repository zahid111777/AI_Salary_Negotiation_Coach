"""
Seed Data Script — AI Salary Negotiation Coach
Populates the database with Pakistani professional dummy data for demonstration.

Usage:
    cd backend
    .venv/Scripts/activate   (Windows)
    python seed_data.py
"""

import json
from datetime import datetime, timezone, timedelta
from passlib.context import CryptContext
from database import engine, SessionLocal, Base
from models.user import User
from models.offer_analysis import OfferAnalysis
from models.negotiation_session import NegotiationSession
from models.session_message import SessionMessage

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        # Check if data already exists
        if db.query(User).filter(User.email == "ahmed@example.com").first():
            print("Seed data already exists. Skipping.")
            db.close()
            return

        now = datetime.now(timezone.utc)
        hashed = pwd_context.hash("password123")

        # ── Users ───────────────────────────────────────────────
        admin_user = User(
            full_name="Muhammad Ahmed Khan",
            email="ahmed@example.com",
            hashed_password=hashed,
            role="admin",
            preferred_provider="auto",
            is_active=True,
            created_at=now - timedelta(days=30),
        )

        fatima = User(
            full_name="Fatima Zahra Syed",
            email="fatima@example.com",
            hashed_password=hashed,
            role="user",
            preferred_provider="auto",
            is_active=True,
            created_at=now - timedelta(days=20),
        )

        ali = User(
            full_name="Ali Hassan Raza",
            email="ali@example.com",
            hashed_password=hashed,
            role="user",
            preferred_provider="auto",
            is_active=True,
            created_at=now - timedelta(days=10),
        )

        db.add_all([admin_user, fatima, ali])
        db.flush()

        # ── Offer Analyses ──────────────────────────────────────

        offer1 = OfferAnalysis(
            user_id=fatima.id,
            job_title="Senior Software Engineer",
            company_name="Systems Limited",
            industry="Information Technology",
            city="Lahore",
            country="Pakistan",
            years_of_experience=5,
            education_level="masters",
            skills=json.dumps(["Python", "Django", "React", "PostgreSQL", "Docker"]),
            offered_salary=3200000,
            currency="PKR",
            additional_benefits=json.dumps(["Health Insurance", "Remote Work", "Annual Bonus"]),
            market_low=2400000,
            market_mid=3500000,
            market_high=5000000,
            fairness_rating="fair",
            fairness_score=42,
            recommended_counter_min=3500000,
            recommended_counter_max=4200000,
            counter_justification="Based on market analysis for Senior Software Engineers in Lahore with 5 years of experience and a Master's degree, your offer of PKR 3,200,000 falls slightly below the market median of PKR 3,500,000. Given your strong skill set in Python, Django, and React, combined with Docker expertise, a counter-offer in the PKR 3,500,000–4,200,000 range is well-justified.",
            negotiation_scripts=json.dumps({
                "confident": "Thank you for the offer. I've done extensive research on compensation for Senior Software Engineers in Lahore's IT sector, and based on my 5 years of experience with Python, Django, React, and DevOps skills, the market range is PKR 3,500,000 to 5,000,000. I'd like to discuss a salary of PKR 4,200,000 which reflects both the market rate and the value I'll bring to Systems Limited.",
                "diplomatic": "I appreciate the offer and I'm very excited about the opportunity at Systems Limited. After reviewing market data for similar roles in Lahore, I noticed the compensation for this position typically ranges between PKR 3,500,000 and 5,000,000. Given my Master's degree and hands-on experience with your tech stack, would it be possible to explore a figure closer to PKR 3,800,000?",
                "collaborative": "I'm thrilled about joining Systems Limited and contributing to the team. I want to make sure we find a number that works for both of us. Based on my research, the market median for this role is around PKR 3,500,000. I was hoping we could discuss something in the PKR 3,500,000–4,000,000 range. I'm also open to discussing other components like stock options or a signing bonus if the base salary is firm."
            }),
            talking_points=json.dumps([
                "Market data shows PKR 3,500,000 as the median for Senior SWEs in Lahore with 5 years experience",
                "My Master's degree and full-stack expertise (Python + React + Docker) add significant value",
                "I have proven experience delivering production-grade applications in similar tech stacks",
                "Systems Limited's growth trajectory makes this a strategic hire worth investing in",
                "I'm prepared to demonstrate ROI within the first 90 days"
            ]),
            benefits_advice=json.dumps({
                "if_salary_firm": "If the base salary cannot be increased, consider negotiating for a performance-based bonus structure, additional remote work days, or a signing bonus of PKR 200,000–300,000.",
                "recommended_asks": ["Performance bonus (15-20%)", "Remote work flexibility (3 days/week)", "Professional development budget", "Stock options/ESOP"],
                "red_lines": ["Below PKR 2,800,000 base", "No health insurance"],
                "timing_advice": "Respond within 48-72 hours. Express enthusiasm first, then present your counter."
            }),
            llm_provider_used="groq",
            created_at=now - timedelta(days=15),
        )

        offer2 = OfferAnalysis(
            user_id=fatima.id,
            job_title="Data Scientist",
            company_name="Netsol Technologies",
            industry="Information Technology",
            city="Lahore",
            country="Pakistan",
            years_of_experience=3,
            education_level="masters",
            skills=json.dumps(["Python", "TensorFlow", "SQL", "Pandas", "Tableau"]),
            offered_salary=2800000,
            currency="PKR",
            additional_benefits=json.dumps(["Health Insurance", "Gym Membership"]),
            market_low=2500000,
            market_mid=3800000,
            market_high=5200000,
            fairness_rating="underpaid",
            fairness_score=18,
            recommended_counter_min=3400000,
            recommended_counter_max=4200000,
            counter_justification="Your offer of PKR 2,800,000 for a Data Scientist role at Netsol Technologies is significantly below the market median of PKR 3,800,000 for Lahore. With a Master's degree and 3 years of experience in machine learning and data engineering, you should be targeting at least PKR 3,400,000. The data science talent market in Pakistan is extremely competitive right now.",
            negotiation_scripts=json.dumps({
                "confident": "Thank you for the offer. However, I've researched the market extensively and Data Scientists with my qualifications in Lahore typically command PKR 3,800,000 to 5,200,000. Given my expertise in TensorFlow and production ML pipelines, I believe PKR 4,000,000 more accurately reflects my market value.",
                "diplomatic": "I'm grateful for the opportunity at Netsol. After careful consideration and market research, I've found that the typical range for this role is PKR 3,400,000 to 4,500,000. Could we revisit the compensation to better align with these benchmarks?",
                "collaborative": "I'm excited about Netsol's data initiatives and would love to contribute. I want to ensure the compensation reflects the value I'll bring. The market median is around PKR 3,800,000 — could we explore meeting somewhere closer to that range?"
            }),
            talking_points=json.dumps([
                "Data science talent in Pakistan is in high demand — retention risk if underpaid",
                "My TensorFlow and production ML pipeline experience is a specialized skill set",
                "Master's degree with published research in machine learning adds academic credibility",
                "PKR 2,800,000 is 26% below market median — significant gap to close",
                "Willing to agree to performance milestones tied to salary increases"
            ]),
            benefits_advice=json.dumps({
                "if_salary_firm": "Push hard for a 6-month salary review clause. Also negotiate for conference attendance budget and a GPU-equipped workstation for ML work.",
                "recommended_asks": ["6-month salary review", "Conference/training budget", "GPU workstation", "Flexible hours"],
                "red_lines": ["Below PKR 2,500,000", "No growth path defined"],
                "timing_advice": "This offer is below market. Counter immediately but professionally."
            }),
            llm_provider_used="groq",
            created_at=now - timedelta(days=8),
        )

        offer3 = OfferAnalysis(
            user_id=ali.id,
            job_title="Full Stack Developer",
            company_name="10Pearls",
            industry="Software Services",
            city="Islamabad",
            country="Pakistan",
            years_of_experience=4,
            education_level="bachelors",
            skills=json.dumps(["JavaScript", "TypeScript", "Node.js", "React", "MongoDB", "AWS"]),
            offered_salary=2500000,
            currency="PKR",
            additional_benefits=json.dumps(["Health Insurance", "Annual Bonus", "Remote Work"]),
            market_low=2000000,
            market_mid=3200000,
            market_high=4500000,
            fairness_rating="fair",
            fairness_score=35,
            recommended_counter_min=3000000,
            recommended_counter_max=3600000,
            counter_justification="For a Full Stack Developer in Islamabad with 4 years of experience and a solid MERN + AWS stack, PKR 2,500,000 is below the median of PKR 3,200,000. 10Pearls is a premium employer, and your skills in TypeScript and cloud services command a premium.",
            negotiation_scripts=json.dumps({
                "confident": "I appreciate the offer from 10Pearls. Based on market data, Full Stack Developers with my experience and AWS expertise in Islamabad earn between PKR 3,000,000 and PKR 4,500,000. I'd like to discuss a salary of PKR 3,500,000.",
                "diplomatic": "Thank you for this opportunity. I've been researching compensation for similar roles and found the market midpoint is around PKR 3,200,000. Given my TypeScript and AWS specialization, could we discuss a figure closer to PKR 3,200,000?",
                "collaborative": "I'm really impressed by 10Pearls' work culture and projects. I want to find a compensation package that works for both of us. The market suggests PKR 3,000,000–3,500,000 for my profile. Can we explore that range together?"
            }),
            talking_points=json.dumps([
                "Full-stack TypeScript + AWS is a rare combination in the Pakistani market",
                "4 years of production experience with MERN stack",
                "10Pearls' clients (US-based) pay premium rates — fair to share that value",
                "Market median for Islamabad is PKR 3,200,000 for this role",
                "Ready to contribute to client-facing projects from day one"
            ]),
            benefits_advice=json.dumps({
                "if_salary_firm": "Negotiate for equity participation, annual bonus guarantee, or a relocation allowance if commuting.",
                "recommended_asks": ["Annual bonus guarantee (10-15%)", "Remote-first arrangement", "Training budget for AWS certifications", "Laptop upgrade"],
                "red_lines": ["Below PKR 2,000,000", "Mandatory 6-day work week"],
                "timing_advice": "Counter within 3 days. Express genuine interest in 10Pearls first."
            }),
            llm_provider_used="groq",
            created_at=now - timedelta(days=5),
        )

        offer4 = OfferAnalysis(
            user_id=ali.id,
            job_title="DevOps Engineer",
            company_name="Arbisoft",
            industry="Information Technology",
            city="Lahore",
            country="Pakistan",
            years_of_experience=6,
            education_level="bachelors",
            skills=json.dumps(["Kubernetes", "Docker", "Terraform", "AWS", "CI/CD", "Python"]),
            offered_salary=3800000,
            currency="PKR",
            additional_benefits=json.dumps(["Health Insurance", "Stock Options", "Remote Work", "Annual Bonus", "Gym Membership"]),
            market_low=2800000,
            market_mid=3600000,
            market_high=5000000,
            fairness_rating="above_market",
            fairness_score=68,
            recommended_counter_min=4000000,
            recommended_counter_max=4600000,
            counter_justification="Your offer of PKR 3,800,000 is already above the market median of PKR 3,600,000 for DevOps Engineers in Lahore. However, with 6 years of experience and expertise in Kubernetes + Terraform + AWS, you're in the upper quartile. A modest counter of PKR 4,000,000–4,600,000 is reasonable, especially given the stock options already in play.",
            negotiation_scripts=json.dumps({
                "confident": "Thank you — this is a strong offer. I know Arbisoft values top DevOps talent, and with my 6 years of experience managing Kubernetes clusters and Terraform IaC at scale, I'd like to discuss PKR 4,500,000 as a base.",
                "diplomatic": "I'm very impressed by Arbisoft's offer. The package is competitive. One area I'd like to explore is whether the base could move closer to PKR 4,200,000, given my specialized skill set in cloud infrastructure.",
                "collaborative": "This is an exciting offer and I love Arbisoft's culture. The base is competitive, and I'd like to see if we can stretch it to PKR 4,000,000–4,300,000. I'm also very interested in the stock options component."
            }),
            talking_points=json.dumps([
                "Already above market median — frame counter as recognition of top-tier skills",
                "Kubernetes + Terraform expertise reduces infrastructure costs significantly",
                "6 years with zero downtime track record in production environments",
                "DevOps engineers with cloud certifications are scarce in Pakistan",
                "Stock options alignment shows long-term commitment to Arbisoft"
            ]),
            benefits_advice=json.dumps({
                "if_salary_firm": "The offer is already strong. Focus on accelerating stock vesting schedule or negotiating for a higher annual bonus target (20%+).",
                "recommended_asks": ["Accelerated vesting (3 years instead of 4)", "20% annual bonus target", "Cloud certification sponsorship", "Conference travel budget"],
                "red_lines": ["Removing stock options", "Mandatory on-site 5 days"],
                "timing_advice": "No rush — this is a good offer. Take 3-5 days to respond thoughtfully."
            }),
            llm_provider_used="groq",
            created_at=now - timedelta(days=2),
        )

        db.add_all([offer1, offer2, offer3, offer4])
        db.flush()

        # ── Negotiation Sessions ────────────────────────────────

        session1 = NegotiationSession(
            user_id=fatima.id,
            offer_id=offer1.id,
            session_type="full_negotiation",
            company_persona="standard",
            total_messages=8,
            user_messages=4,
            final_outcome="completed",
            performance_score=78,
            assertiveness_score=72,
            professionalism_score=85,
            clarity_score=80,
            strategy_score=75,
            feedback_summary="Good negotiation overall. You demonstrated strong professionalism and maintained a respectful yet firm tone throughout the conversation. Your use of market data was effective, particularly when you referenced the PKR 3,500,000 median. However, you could have been more specific with your initial counter-offer number rather than presenting a range. The closing was well-handled — you expressed flexibility while maintaining your position.",
            strong_moments=json.dumps([
                {"message_number": 2, "text_excerpt": "Based on my research, the market median for Senior SWEs in Lahore is PKR 3,500,000", "explanation": "Strong opening with specific market data — establishes credibility immediately"},
                {"message_number": 4, "text_excerpt": "My Docker and DevOps experience would reduce your deployment costs significantly", "explanation": "Excellent value proposition — connecting your skills to business impact"}
            ]),
            weak_moments=json.dumps([
                {"message_number": 3, "text_excerpt": "I was thinking somewhere in the range of 3.5 to 4.2 million", "explanation": "Presenting a range weakens your position. Lead with a specific number (e.g., PKR 4,000,000) and negotiate down from there"},
                {"message_number": 6, "text_excerpt": "I understand budgets can be tight", "explanation": "Avoid sympathizing with the employer's budget constraints — it undermines your leverage"}
            ]),
            status="completed",
            started_at=now - timedelta(days=14),
            ended_at=now - timedelta(days=14, hours=-1),
        )

        session2 = NegotiationSession(
            user_id=ali.id,
            offer_id=offer3.id,
            session_type="full_negotiation",
            company_persona="tough",
            total_messages=10,
            user_messages=5,
            final_outcome="completed",
            performance_score=65,
            assertiveness_score=55,
            professionalism_score=80,
            clarity_score=60,
            strategy_score=62,
            feedback_summary="You were professional throughout, which is commendable. However, against a tough negotiator, you needed to be more assertive. You backed down too quickly when the HR manager pushed back on your initial counter. Your arguments lacked specific numbers in the middle of the conversation — you shifted to vague language like 'fair compensation' instead of citing exact figures. For next time, hold your ground for at least two exchanges before making a concession.",
            strong_moments=json.dumps([
                {"message_number": 1, "text_excerpt": "Thank you for the offer. I've researched Full Stack Developer compensation in Islamabad extensively", "explanation": "Professional opening that signals preparation"},
                {"message_number": 5, "text_excerpt": "I understand, and I appreciate your transparency. Let me propose a compromise at PKR 3,000,000", "explanation": "Good pivot to a concrete compromise number"}
            ]),
            weak_moments=json.dumps([
                {"message_number": 3, "text_excerpt": "I see, well, I was hoping for something more fair", "explanation": "Too vague. You should have said: 'The market data shows PKR 3,200,000 as the median — here's why I'm worth that'"},
                {"message_number": 4, "text_excerpt": "Maybe we can work something out", "explanation": "Passive language signals willingness to accept any counter. Be specific about what 'working something out' means"},
                {"message_number": 8, "text_excerpt": "Okay, I can probably work with that", "explanation": "Accepting too quickly. Even if you'll take the offer, ask for a small additional perk to feel like you negotiated"}
            ]),
            status="completed",
            started_at=now - timedelta(days=4),
            ended_at=now - timedelta(days=4, hours=-1),
        )

        db.add_all([session1, session2])
        db.flush()

        # ── Session Messages ────────────────────────────────────

        # Session 1 messages (Fatima @ Systems Limited)
        s1_messages = [
            ("hr", "Assalam-o-Alaikum Fatima! Thank you for your interest in Systems Limited. We're pleased to offer you the position of Senior Software Engineer at a base salary of PKR 3,200,000 per annum along with health insurance, remote work flexibility, and an annual bonus. We believe this is a competitive package. What are your thoughts?"),
            ("user", "Walaikum Assalam! Thank you so much for the offer — I'm genuinely excited about the opportunity at Systems Limited. I've done extensive research on compensation for Senior Software Engineers in Lahore, and based on my 5 years of experience with Python, Django, React, and DevOps skills, the market median is around PKR 3,500,000. Based on my research, the market median for Senior SWEs in Lahore is PKR 3,500,000."),
            ("hr", "I appreciate you sharing that research, Fatima. We do benchmark our salaries competitively. However, our budget for this position is structured around the PKR 3,200,000 figure. Can you help me understand what specific value you'd bring that justifies a higher figure?"),
            ("user", "Absolutely. I was thinking somewhere in the range of 3.5 to 4.2 million. My Docker and DevOps experience would reduce your deployment costs significantly. I've managed CI/CD pipelines that cut deployment time by 60% at my current role. Plus my React expertise means I can contribute to both backend and frontend — you're getting two engineers for one hire."),
            ("hr", "Those are compelling points. I can see the value in your full-stack and DevOps capabilities. Let me be candid — I have some flexibility, but moving to 4.2M would be a stretch. Could you meet us at PKR 3,400,000?"),
            ("user", "I understand budgets can be tight. I appreciate your transparency. However, PKR 3,400,000 is still below the market median. Could we consider PKR 3,600,000? That's in line with the market, and I'm confident I'll deliver ROI within my first quarter."),
            ("hr", "I'll need to discuss this with the compensation committee. I think PKR 3,500,000 might be achievable. Would that work for you if we also include an early performance review at 6 months with potential salary adjustment?"),
            ("user", "That sounds like a fair arrangement. PKR 3,500,000 base with a 6-month performance review and the existing benefits package works for me. I'm excited to get started!"),
        ]

        for i, (role, content) in enumerate(s1_messages):
            db.add(SessionMessage(
                session_id=session1.id,
                role=role,
                content=content,
                created_at=now - timedelta(days=14) + timedelta(minutes=i * 3),
            ))

        # Session 2 messages (Ali @ 10Pearls)
        s2_messages = [
            ("hr", "Hi Ali, thanks for going through our interview process. We'd like to offer you the Full Stack Developer position at PKR 2,500,000 per year. This includes health insurance, remote work, and annual performance bonus. The team is looking forward to having you on board."),
            ("user", "Thank you for the offer. I've researched Full Stack Developer compensation in Islamabad extensively. Based on market data, the median for developers with 4 years of MERN stack and AWS experience is around PKR 3,200,000. I was hoping we could discuss a number closer to that range."),
            ("hr", "I appreciate your research, Ali. However, PKR 2,500,000 is in line with our internal pay bands for this level. We have a structured compensation framework and deviating significantly would create equity issues with existing team members."),
            ("user", "I see, well, I was hoping for something more fair. I have specialized skills in TypeScript and AWS that are quite valuable in today's market."),
            ("hr", "I understand your perspective, but we need to be consistent. Our pay bands are reviewed annually and adjusted for market conditions. What specifically makes you feel PKR 2,500,000 isn't fair?"),
            ("user", "I understand, and I appreciate your transparency. Let me propose a compromise at PKR 3,000,000. That's still below market median but accounts for 10Pearls' excellent benefits and growth opportunities."),
            ("hr", "PKR 3,000,000 is a significant jump from our offer. I can try to get approval for PKR 2,700,000, but that's really the ceiling given our current budget cycle."),
            ("user", "Maybe we can work something out. What about additional benefits — like a signing bonus or guaranteed review in 6 months?"),
            ("hr", "I can offer a 6-month review with a potential adjustment of up to 15% based on performance. The base would be PKR 2,700,000. That's my best offer."),
            ("user", "Okay, I can probably work with that. PKR 2,700,000 with a 6-month review at 15% potential increase. Let's go ahead."),
        ]

        for i, (role, content) in enumerate(s2_messages):
            db.add(SessionMessage(
                session_id=session2.id,
                role=role,
                content=content,
                created_at=now - timedelta(days=4) + timedelta(minutes=i * 3),
            ))

        db.commit()
        print("✅ Seed data created successfully!")
        print()
        print("   Users:")
        print("   ├── ahmed@example.com  / password123  (admin)")
        print("   ├── fatima@example.com / password123  (user)")
        print("   └── ali@example.com    / password123  (user)")
        print()
        print("   Offers:")
        print("   ├── Fatima: Sr. SWE @ Systems Limited (PKR 3.2M, fair)")
        print("   ├── Fatima: Data Scientist @ Netsol (PKR 2.8M, underpaid)")
        print("   ├── Ali: Full Stack Dev @ 10Pearls (PKR 2.5M, fair)")
        print("   └── Ali: DevOps @ Arbisoft (PKR 3.8M, above_market)")
        print()
        print("   Sessions:")
        print("   ├── Fatima vs Standard HR (score: 78)")
        print("   └── Ali vs Tough HR (score: 65)")

    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding data: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
