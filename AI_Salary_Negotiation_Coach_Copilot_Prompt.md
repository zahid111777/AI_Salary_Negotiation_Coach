# 💰 AI Salary Negotiation Coach — Copilot Build Prompt

> **How to use:** Open this file in VS Code, select all content, and paste it into GitHub Copilot Chat (`Ctrl+Shift+I`) with the message: _"Build this project step by step, starting with the folder structure and then each module."_

---

## 🎯 Project Overview

Build a full-stack **AI-Powered Salary Negotiation Coach** that evaluates job offers against market benchmarks, generates personalized counter-offer strategies with scripts, conducts interactive mock negotiation sessions where AI plays the hiring manager, scores the user's negotiation performance, and produces a downloadable negotiation cheat sheet.

| Layer      | Technology                                          |
|------------|------------------------------------------------------|
| Frontend   | Next.js 14 (App Router) + Tailwind CSS + shadcn/ui  |
| Charts     | Recharts                                             |
| Backend    | FastAPI (Python 3.11+)                               |
| Database   | SQLite via SQLAlchemy ORM                            |
| Auth       | JWT (JSON Web Tokens)                                |
| AI / LLM   | Multi-provider: Groq, OpenRouter, OpenAI, Gemini    |
| PDF Export | reportlab                                            |

---

## 🤖 Multi-LLM Provider System

### Supported Providers & Recommended Free Models

| Provider | Recommended Free Models | Env Variable |
|----------|------------------------|--------------|
| **Groq** | `llama-3.3-70b-versatile`, `llama-3.1-8b-instant`, `gemma2-9b-it` | `GROQ_API_KEY` |
| **OpenRouter** | `meta-llama/llama-3-70b-instruct:free`, `qwen/qwen-2.5-72b-instruct:free`, `google/gemma-2-9b-it:free` | `OPENROUTER_API_KEY` |
| **OpenAI** | `gpt-4o-mini`, `gpt-3.5-turbo` | `OPENAI_API_KEY` |
| **Google Gemini** | `gemini-1.5-flash`, `gemini-1.5-pro` | `GEMINI_API_KEY` |

### Provider Selection Logic
- Unified `llm_service.py` with base `LLMProvider` abstract class
- Priority: Groq → OpenRouter → Gemini → OpenAI
- Auto-fallback on failure, retry once on 429
- Gemini format translation handled internally in `gemini_provider.py`
- API keys stored encrypted (Fernet) in database
- Frontend provider settings page with test connection

### `.env` Configuration
```
SECRET_KEY=
ALGORITHM=HS256
DATABASE_URL=sqlite:///./salary_coach.db
FERNET_KEY=

GROQ_API_KEY=
OPENROUTER_API_KEY=
OPENAI_API_KEY=
GEMINI_API_KEY=
```

---

## 📁 Project Folder Structure

```
ai-salary-negotiation-coach/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models/
│   │   ├── user.py
│   │   ├── offer_analysis.py
│   │   ├── negotiation_session.py
│   │   └── session_message.py
│   ├── schemas/
│   │   ├── user.py
│   │   ├── offer.py
│   │   ├── negotiation.py
│   │   ├── message.py
│   │   └── llm.py
│   ├── routers/
│   │   ├── auth.py
│   │   ├── offers.py
│   │   ├── negotiation.py
│   │   ├── export.py
│   │   ├── settings.py
│   │   └── admin.py
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── llm_service.py
│   │   ├── groq_provider.py
│   │   ├── openrouter_provider.py
│   │   ├── openai_provider.py
│   │   ├── gemini_provider.py
│   │   ├── encryption_service.py
│   │   ├── offer_analysis_service.py
│   │   ├── market_benchmark_service.py
│   │   ├── negotiation_strategy_service.py
│   │   ├── mock_negotiation_service.py
│   │   ├── performance_scoring_service.py
│   │   └── cheatsheet_service.py
│   ├── .env
│   └── requirements.txt
│
├── frontend/
│   ├── app/
│   │   ├── page.tsx
│   │   ├── layout.tsx
│   │   ├── (auth)/
│   │   │   ├── login/page.tsx
│   │   │   └── register/page.tsx
│   │   ├── dashboard/
│   │   │   ├── layout.tsx
│   │   │   ├── page.tsx
│   │   │   ├── analyze/page.tsx
│   │   │   ├── results/[id]/page.tsx
│   │   │   ├── negotiate/[id]/page.tsx
│   │   │   ├── history/page.tsx
│   │   │   └── settings/page.tsx
│   │   └── admin/
│   │       ├── page.tsx
│   │       └── users/page.tsx
│   ├── components/
│   │   ├── ui/
│   │   ├── OfferForm.tsx
│   │   ├── FairnessGauge.tsx
│   │   ├── SalaryRangeChart.tsx
│   │   ├── BenchmarkCard.tsx
│   │   ├── CounterOfferCard.tsx
│   │   ├── NegotiationScriptCard.tsx
│   │   ├── MockNegotiationChat.tsx
│   │   ├── HRBubble.tsx
│   │   ├── UserInput.tsx
│   │   ├── PerformanceScoreCard.tsx
│   │   ├── CheatSheetPreview.tsx
│   │   ├── SessionHistoryCard.tsx
│   │   ├── ProcessingAnimation.tsx
│   │   ├── ProviderStatus.tsx
│   │   ├── ProviderSettings.tsx
│   │   ├── Navbar.tsx
│   │   ├── Sidebar.tsx
│   │   └── RoleGuard.tsx
│   ├── lib/
│   │   ├── api.ts
│   │   ├── auth.ts
│   │   └── utils.ts
│   ├── hooks/
│   │   ├── useAuth.ts
│   │   ├── useOffers.ts
│   │   └── useNegotiation.ts
│   ├── .env.local
│   └── tailwind.config.ts
│
└── README.md
```

---

## 🔐 Authentication & Role System

### Roles
| Role    | Access Level |
|---------|-------------|
| `user`  | Submit offers, get analysis, run mock negotiations, view history, export cheat sheet, LLM settings |
| `admin` | Everything + user management, platform analytics |

### Implementation
- bcrypt password hashing, JWT (access: 30 min, refresh: 7 days)
- Role in JWT payload, middleware validates on every protected route
- Frontend RoleGuard + Axios interceptor

---

## 🗃️ Database Models (SQLAlchemy + SQLite)

### `User`
- id, full_name, email, hashed_password, role (user|admin)
- preferred_provider (auto|groq|openrouter|openai|gemini), default="auto"
- encrypted_groq_key, encrypted_openrouter_key, encrypted_openai_key, encrypted_gemini_key
- is_active, created_at

### `OfferAnalysis`
- id, user_id (FK)
- job_title (String), company_name (String, nullable)
- industry (String), city (String), country (String)
- years_of_experience (Integer)
- education_level (bachelors|masters|phd|diploma|other)
- skills (TEXT — JSON array)
- offered_salary (Float), currency (String, default="USD")
- additional_benefits (TEXT — JSON array: bonus, stock, insurance, remote, etc.)
- market_low (Float, nullable), market_mid (Float, nullable), market_high (Float, nullable)
- fairness_rating (underpaid|fair|above_market|excellent)
- fairness_score (Integer, 0–100)
- recommended_counter_min (Float, nullable)
- recommended_counter_max (Float, nullable)
- counter_justification (TEXT — reasoning for counter offer)
- llm_provider_used (String)
- created_at

### `NegotiationSession`
- id, user_id (FK), offer_id (FK)
- session_type (full_negotiation|quick_practice|benefits_focus)
- company_persona (String — how the HR is playing: flexible|tough|standard)
- total_messages (Integer, default=0)
- user_messages (Integer, default=0)
- final_outcome (String, nullable — accepted|rejected|counter_offered|still_negotiating)
- performance_score (Integer, 0–100, nullable)
- assertiveness_score (Integer, nullable)
- professionalism_score (Integer, nullable)
- clarity_score (Integer, nullable)
- strategy_score (Integer, nullable)
- feedback_summary (TEXT, nullable)
- strong_moments (TEXT — JSON array)
- weak_moments (TEXT — JSON array)
- status (in_progress|completed|abandoned)
- started_at, ended_at (nullable)

### `SessionMessage`
- id, session_id (FK)
- role (hr|user)
- content (TEXT)
- created_at

### Relationships
- User has many OfferAnalysis, NegotiationSession
- OfferAnalysis has many NegotiationSession
- NegotiationSession has many SessionMessage

---

## 🤖 AI Module Specifications

### Module 1: Unified LLM Service (`llm_service.py`)
- Same architecture as described in provider section
- Single `call_llm(system_prompt, user_content)` function
- Chat function `call_llm_chat(system_prompt, messages_list)` for mock negotiation sessions
- Fallback chain + retry logic

### Module 2: Offer Analysis + Market Benchmarking (`offer_analysis_service.py` + `market_benchmark_service.py`)
- User submits offer details (job title, experience, location, industry, offered amount)
- AI uses its knowledge base to estimate market salary ranges (low/mid/high) for that role/location/experience combo
- Important: clearly state "These are AI-estimated benchmarks and may not reflect current market conditions. Always verify with Glassdoor, LinkedIn Salary, or Levels.fyi"
- Calculate fairness score (0–100) and fairness rating (underpaid/fair/above_market/excellent)
- Fairness score formula: position within the estimated salary range
- Identify total compensation value (include benefits in comparison)

### Module 3: Negotiation Strategy (`negotiation_strategy_service.py`)
- Based on offer analysis, AI generates:
  - Recommended counter-offer range (min and max)
  - Justification points for the counter (experience, skills, market rate, value to company)
  - 3 pre-written negotiation scripts: Confident, Diplomatic, and Collaborative tone variants
  - Specific talking points for each benefit category if salary ceiling is firm
  - Red lines: what to accept vs what's a dealbreaker
  - Timing advice: when to negotiate (after offer, not during interview)

### Module 4: Mock Negotiation (`mock_negotiation_service.py`)
- AI plays the role of an HR manager/recruiter
- Three HR personas: Flexible (willing to negotiate), Standard (some flexibility), Tough (holds firm)
- User selected persona at session start
- HR makes opening statement based on the actual offer in the database
- User types their response (negotiation attempt)
- AI evaluates the response quality before generating HR's next reply:
  - Was it assertive enough?
  - Was it professional?
  - Did it use the right justification?
  - Did it ask for a specific number or just complain?
- HR responds realistically based on persona + user's negotiation quality
- Session continues until: user accepts, user rejects, HR closes the door, or user ends session
- After session: generate full performance report

**HR System Prompt structure:**
- HR should be realistic — neither a pushover nor impossible
- Should respond to good arguments with flexibility
- Should push back on weak arguments
- Should ask clarifying questions
- Should try to sell the company's non-salary benefits when pressed
- Should reach a conclusion within 10–15 exchanges

### Module 5: Performance Scoring (`performance_scoring_service.py`)
- After session ends, AI reviews the full conversation
- Score 4 dimensions (0–100 each):
  - Assertiveness: Did user ask for what they want clearly?
  - Professionalism: Maintained respectful, confident tone throughout?
  - Clarity: Were their arguments specific and well-structured?
  - Strategy: Did they use market data, value proposition, and proper sequencing?
- Overall score = weighted average
- Identify strong moments (specific messages that were excellent)
- Identify weak moments (specific messages that hurt the negotiation)
- Generate improvement tips per dimension

### Module 6: Cheat Sheet Generation (`cheatsheet_service.py`)
- Generate a 1-page downloadable PDF negotiation cheat sheet
- Contains: offer summary, market benchmark, recommended counter range, 3 key talking points, HR objections + responses, what NOT to say list
- Clean, professional design using reportlab

---

## 🔌 Full API Contract

| Method | Endpoint | Role | Description |
|--------|----------|------|-------------|
| POST | `/auth/register` | Public | Registration |
| POST | `/auth/login` | Public | Returns JWT |
| POST | `/auth/refresh` | Public | Refresh |
| GET | `/auth/me` | User | Profile |
| POST | `/offers/analyze` | User | Submit offer → full analysis + strategy |
| GET | `/offers` | User | List past analyses |
| GET | `/offers/{id}` | User | Get full offer analysis |
| DELETE | `/offers/{id}` | User | Delete analysis + sessions |
| GET | `/offers/{id}/strategy` | User | Get negotiation scripts + talking points |
| POST | `/negotiate/start` | User | Start mock negotiation session |
| GET | `/negotiate/sessions` | User | List past sessions |
| GET | `/negotiate/sessions/{id}` | User | Get session + all messages |
| POST | `/negotiate/sessions/{id}/message` | User | Send message → get HR response |
| POST | `/negotiate/sessions/{id}/end` | User | End session → generate performance report |
| GET | `/negotiate/sessions/{id}/score` | User | Get performance score + feedback |
| GET | `/export/{offer_id}/cheatsheet` | User | Download negotiation cheat sheet PDF |
| GET | `/settings/providers` | User | Provider status |
| PUT | `/settings/providers` | User | Update keys + preferred |
| POST | `/settings/providers/test` | User | Test connection |
| GET | `/admin/stats` | Admin | Analytics |
| GET | `/admin/users` | Admin | User list |
| PUT | `/admin/users/{id}/deactivate` | Admin | Deactivate |

---

## 🖥️ Frontend — Screen-by-Screen Specs

### 1. Landing Page (`app/page.tsx`)
- Hero: "Stop Leaving Money on the Table — AI Coaches You Through Every Negotiation"
- Subtext: "Know your worth, craft the perfect counter-offer, and practice with an AI that pushes back like a real HR manager"
- CTA: "Analyze My Offer" → register
- 3 step visual: Submit Offer → Get Strategy → Practice Negotiation
- Sample fairness gauge showing "You're being underpaid by 18%"

### 2. Offer Analysis Form (`app/dashboard/analyze/page.tsx`)
- `OfferForm.tsx`: step-by-step form:
  - Step 1: Job title, company, industry, city, country
  - Step 2: Years of experience, education level, key skills (tag input)
  - Step 3: Offered salary + currency, additional benefits (checkboxes: bonus/stock/insurance/remote/flexible hours/pension)
- Progress indicator (Step 1 of 3)
- "Analyze Offer" → `ProcessingAnimation.tsx`

### 3. Results Page (`app/dashboard/results/[id]/page.tsx`)
- `FairnessGauge.tsx`: large visual showing where the offer sits vs market
  - Underpaid (red) | Fair (yellow) | Above Market (green) | Excellent (blue)
- `SalaryRangeChart.tsx`: Recharts bar chart showing market low/mid/high vs offered amount
- `BenchmarkCard.tsx`: market estimate with disclaimer note
- `CounterOfferCard.tsx`: recommended counter range (bold, prominent)
- `NegotiationScriptCard.tsx`: 3 tabs — Confident | Diplomatic | Collaborative — each with full script to read/copy
- Talking points list: bulleted, ready-to-use statements
- Benefits negotiation section: if salary ceiling hit, what to ask for instead
- "Start Mock Negotiation" CTA button (primary, large)

### 4. Mock Negotiation (`app/dashboard/negotiate/[id]/page.tsx`)
- Session setup modal: Choose HR Persona (Flexible / Standard / Tough) + session type
- Full-screen focused interface (no sidebar)
- `HRBubble.tsx`: HR messages left-aligned with company/HR avatar
- `UserInput.tsx`: user messages right-aligned, textarea at bottom
- Typing indicator when AI is "thinking"
- Message count indicator
- Tips sidebar (collapsible): quick reminders of key talking points
- "End Negotiation" button → confirmation dialog → performance report
- After ending: `PerformanceScoreCard.tsx` with 4 dimension scores + overall

### 5. Performance Report (shown after session)
- Overall score gauge
- 4 score bars: Assertiveness, Professionalism, Clarity, Strategy
- Strong moments: specific messages highlighted in green with explanation
- Weak moments: specific messages highlighted in red with what should have been said instead
- Improvement tips per dimension
- "Practice Again" button + "Download Cheat Sheet" button

### 6. History + Settings + Admin
- History: list of offer analyses + negotiation sessions with scores
- Settings: provider cards, API keys, test connection
- Admin: stats, user management

---

## 🎨 UI/UX Design System

| Element | Value |
|---------|-------|
| **Primary** | `#059669` (emerald green — money, growth) |
| **Secondary** | `#1E293B` (dark navy) |
| **Danger** | `#EF4444` (underpaid) |
| **Warning** | `#EAB308` (fair) |
| **Success** | `#22C55E` (above market) |
| **Premium** | `#3B82F6` (excellent) |
| **Background** | `#F8FAFC` |
| **HR bubble** | Light grey background |
| **User bubble** | Emerald background, white text |
| **Font** | Inter |
| **Border radius** | `rounded-lg` |
| **Negotiation screen** | Full-width, no sidebar — immersive |
| **Mobile** | Fully responsive |

---

## 🛠️ Backend Setup Instructions

```bash
python -m venv venv
source venv/bin/activate

pip install fastapi uvicorn sqlalchemy python-jose passlib python-dotenv requests cryptography reportlab google-generativeai

uvicorn main:app --reload --port 8000
```

Generate `requirements.txt` with `pip freeze > requirements.txt` after all packages installed.

---

## 🖥️ Frontend Setup Instructions

```bash
npx create-next-app@latest frontend --typescript --tailwind --app
cd frontend
npm install axios @tanstack/react-query zustand lucide-react date-fns recharts
npx shadcn-ui@latest init
npx shadcn-ui@latest add button card dialog badge tabs input label textarea separator select progress

NEXT_PUBLIC_API_URL=http://localhost:8000
npm run dev
```

---

## ⚠️ Edge Cases to Handle

| Scenario | Response |
|----------|----------|
| No LLM provider configured | Block analysis, show settings wizard |
| All providers fail | "AI unavailable. Check API keys." |
| Unrealistic salary entered (< $1000/year) | HTTP 400: "Please enter a realistic annual salary" |
| Very rare job title | AI still estimates — marks confidence as "Low — niche role, limited data" |
| User tries to access another user's offer | HTTP 403: Forbidden |
| Session abandoned (browser closed) | Status stays "in_progress" — user can end from history page |
| LLM returns invalid JSON | Retry once, try next provider, return error if all fail |
| JWT expired | Auto-refresh, redirect to login if fails |
| User deletes offer while session in progress | Delete offer + all sessions + messages |
| AI market estimate wildly off | Disclaimer: "Always verify with Glassdoor, LinkedIn Salary, Levels.fyi" — prominently shown |

---

## ✅ Implementation Order

1. Backend: Database + all models
2. Backend: Auth
3. Backend: Encryption
4. Backend: All 4 LLM providers + unified service
5. Backend: Offer analysis + market benchmark
6. Backend: Negotiation strategy + script generation
7. Backend: Mock negotiation (chat-style)
8. Backend: Performance scoring
9. Backend: Cheat sheet PDF (reportlab)
10. Backend: All routers + admin
11. Frontend: Auth pages
12. Frontend: Settings (LLM providers)
13. Frontend: Landing page
14. Frontend: Offer form (3-step)
15. Frontend: Results page (fairness gauge, salary chart, counter, scripts)
16. Frontend: Mock negotiation (immersive chat interface)
17. Frontend: Performance report
18. Frontend: History page
19. Frontend: Admin panel
20. Integration testing: full flow end-to-end

---

## 📌 Notes for Copilot

- Generate every file fully — no `# TODO` or `// implement later`
- Pydantic schemas for every request/response
- `Depends(get_db)` and `Depends(get_current_user)` on all protected routes
- SQLAlchemy relationships, never raw SQL
- All API calls through Axios instance in `lib/api.ts`
- Controlled forms with validation everywhere
- Never store plain-text passwords or API keys
- JSON-only AI responses — wrap all `json.loads()` in try/except
- CORS allowing `http://localhost:3000`
- Gemini provider handles its own format translation
- Market salary estimates must always show a disclaimer
- HR persona must behave realistically — not too easy, not impossible
- Performance scores must reference specific messages from the conversation
- Negotiation screen hides sidebar for immersive focus
- Cheat sheet PDF must be clean, professional, 1 page
- `pip freeze > requirements.txt` to lock dependencies at end