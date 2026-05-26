# Code Explainer — AI-Powered Salary Negotiation Coach

**Author:** Muhammad Ahmed Khan  
**Date:** May 2026  
**Version:** 1.0.0

---

## 1. The Problem

Salary negotiation is one of the highest-leverage financial decisions a professional makes, yet most people accept the first offer out of fear, lack of data, or simply not knowing how to negotiate. Research shows that failing to negotiate a starting salary can cost over **$1 million in lifetime earnings**. Existing negotiation coaching is expensive ($200–$500/hr for career coaches), inaccessible, and often not personalized to the candidate's specific situation — their role, location, experience, and market conditions.

This project solves the problem by providing an **AI-Powered Salary Negotiation Coach** — a full-stack web application that analyzes job offers against real-time market benchmarks, generates customized counter-offer strategies with ready-to-use scripts, and lets users **practice negotiation in a realistic mock session** with an AI HR manager that pushes back like a real recruiter. The app scores performance across 4 dimensions (assertiveness, professionalism, clarity, strategy) and generates a downloadable 1-page **negotiation cheat sheet PDF** to bring into the actual meeting.

The system uses a **multi-LLM provider architecture** with automatic failover across 4 AI providers (Groq, OpenRouter, OpenAI, Google Gemini), ensuring high availability and zero vendor lock-in. All API keys are encrypted at rest using Fernet symmetric encryption.

---

## 2. Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Frontend Framework** | Next.js 16 (App Router) | Server/client components, file-based routing |
| **UI Library** | React 19 | Functional components + hooks |
| **Language** | TypeScript 5 | Type-safe JavaScript |
| **Styling** | Tailwind CSS 4 | Utility-first CSS (via `@tailwindcss/postcss` plugin) |
| **State Management** | Zustand 5 | Lightweight global auth state |
| **HTTP Client** | Axios 1.16 | API calls with JWT interceptor |
| **Charts** | Recharts 3 | Salary range bar charts |
| **Icons** | lucide-react 1.16 | SVG icon library |
| **Date Utilities** | date-fns 4 | Date formatting |
| **Backend Framework** | FastAPI 0.104 | Python ASGI web framework |
| **ORM** | SQLAlchemy 2.0 | Database abstraction layer |
| **Database** | SQLite | Zero-config embedded database |
| **Authentication** | python-jose + bcrypt 4.0.1 | JWT tokens + password hashing |
| **Encryption** | cryptography (Fernet) | API key encryption at rest |
| **PDF Generation** | ReportLab | Negotiation cheat sheet PDF |
| **LLM Providers** | Groq, OpenRouter, OpenAI, Gemini | AI-powered analysis and conversation |
| **Server** | Uvicorn 0.24 | ASGI server for FastAPI |

---

## 3. Folder-by-Folder Breakdown

### 3.1 Root Level

```
AI_Salary_Negotiation_Coach/
├── AI_Salary_Negotiation_Coach_Copilot_Prompt.md   ← Original project specification
├── ai-salary-negotiation-coach/                     ← The application
│   ├── .gitignore
│   ├── code_explainer.md                            ← You are reading this
│   ├── backend/                                     ← FastAPI + Python
│   └── frontend/                                    ← Next.js + React
```

---

### 3.2 Backend Structure (`backend/`)

```
backend/
├── .env                          ← Environment variables (12 keys)
├── .venv/                        ← Python virtual environment
├── database.py                   ← SQLAlchemy engine + session factory
├── main.py                       ← FastAPI app entry point
├── requirements.txt              ← 47 Python packages (frozen)
├── salary_coach.db               ← SQLite database file (auto-created)
├── seed_data.py                  ← Dummy data seeder script
├── models/
│   ├── __init__.py               ← Re-exports all ORM models
│   ├── user.py                   ← User model (auth + preferences)
│   ├── offer_analysis.py         ← OfferAnalysis model (job + benchmarks + strategy)
│   ├── negotiation_session.py    ← NegotiationSession model (chat + scores)
│   └── session_message.py        ← SessionMessage model (chat messages)
├── schemas/
│   ├── __init__.py               ← Re-exports all Pydantic schemas
│   ├── user.py                   ← UserRegister, UserLogin, UserResponse, TokenResponse
│   ├── offer.py                  ← OfferCreate, OfferResponse, OfferListResponse
│   ├── negotiation.py            ← NegotiationStart, MessageSend, SessionResponse, etc.
│   └── llm.py                    ← LLMMessage, ProviderStatus, ProviderUpdate
├── routers/
│   ├── __init__.py               ← Re-exports all routers
│   ├── auth.py                   ← POST /register, /login, /refresh; GET /me
│   ├── offers.py                 ← POST /analyze; GET /, /{id}, /{id}/strategy; DELETE /{id}
│   ├── negotiation.py            ← POST /start, /{id}/message, /{id}/end; GET /sessions, /{id}, /{id}/score
│   ├── export.py                 ← GET /{id}/cheatsheet (PDF download)
│   ├── settings.py               ← GET/PUT /providers; POST /providers/test
│   └── admin.py                  ← GET /stats, /users; PUT /users/{id}/deactivate
└── services/
    ├── auth_service.py            ← JWT + bcrypt + dependency injection
    ├── encryption_service.py      ← Fernet encrypt/decrypt for API keys
    ├── llm_service.py             ← Unified LLM routing with fallback chain
    ├── groq_provider.py           ← Groq API (llama-3.3-70b-versatile)
    ├── openrouter_provider.py     ← OpenRouter API (llama-3-70b-instruct:free)
    ├── openai_provider.py         ← OpenAI API (gpt-4o-mini)
    ├── gemini_provider.py         ← Google Gemini API (gemini-2.0-flash)
    ├── offer_analysis_service.py  ← Orchestrates full offer analysis pipeline
    ├── market_benchmark_service.py ← AI-powered market salary estimation
    ├── negotiation_strategy_service.py ← Counter-offer + scripts + talking points
    ├── mock_negotiation_service.py  ← HR persona chat management
    ├── performance_scoring_service.py ← 4-dimension performance evaluation
    └── cheatsheet_service.py       ← 1-page PDF generation with ReportLab
```

---

### 3.3 Frontend Structure (`frontend/src/`)

```
frontend/
├── .env.local                    ← NEXT_PUBLIC_API_URL=http://localhost:8000
├── package.json                  ← 10 dependencies + 6 dev dependencies
├── next.config.ts                ← Next.js configuration
├── tsconfig.json                 ← TypeScript configuration
└── src/
    ├── app/
    │   ├── globals.css            ← Tailwind CSS v4 import + body styling
    │   ├── layout.tsx             ← Root layout (Inter font, metadata)
    │   ├── page.tsx               ← Landing page (hero + 3-step + CTA)
    │   ├── login/page.tsx         ← Login form
    │   ├── register/page.tsx      ← Registration form
    │   ├── admin/
    │   │   ├── page.tsx           ← Admin stats dashboard
    │   │   └── users/page.tsx     ← User management table
    │   └── dashboard/
    │       ├── layout.tsx         ← Dashboard layout (Navbar + Sidebar)
    │       ├── page.tsx           ← Overview (stats + recent offers)
    │       ├── analyze/page.tsx   ← 3-step offer form + processing animation
    │       ├── results/[id]/page.tsx  ← Full analysis results + charts
    │       ├── negotiate/[id]/page.tsx ← Mock negotiation chat + scoring
    │       ├── history/page.tsx   ← Past analyses + sessions (2 tabs)
    │       └── settings/page.tsx  ← LLM provider configuration
    ├── components/
    │   ├── Navbar.tsx             ← Top navigation (auth-aware)
    │   ├── Sidebar.tsx            ← Dashboard sidebar navigation
    │   ├── OfferForm.tsx          ← 3-step multi-field form (213 lines)
    │   ├── FairnessGauge.tsx      ← SVG circular score gauge
    │   ├── SalaryRangeChart.tsx   ← Recharts bar chart (market vs. offer)
    │   ├── BenchmarkCard.tsx      ← Market low/mid/high display
    │   ├── CounterOfferCard.tsx   ← Counter-offer range card
    │   ├── NegotiationScriptCard.tsx ← 3-tab script viewer + copy
    │   ├── MockNegotiationChat.tsx ← Full chat interface + tips sidebar
    │   ├── PerformanceScoreCard.tsx ← Score gauge + dimension bars + feedback
    │   ├── ProcessingAnimation.tsx ← Loading animation overlay
    │   ├── ProviderSettings.tsx   ← LLM provider config UI
    │   └── RoleGuard.tsx          ← Admin role guard wrapper
    ├── hooks/
    │   ├── useAuth.ts             ← Auth guard + admin guard hooks
    │   ├── useOffers.ts           ← Offer CRUD hooks (5 methods)
    │   └── useNegotiation.ts      ← Negotiation session hooks (6 methods)
    └── lib/
        ├── api.ts                 ← Axios instance + JWT auto-refresh interceptor
        ├── auth.ts                ← Zustand auth store (login/register/logout)
        └── utils.ts               ← cn(), formatCurrency(), formatDate(), getFairnessColor()
```

---

## 4. Database Models

### 4.1 Entity Relationship Diagram

```
┌──────────────────┐     ┌────────────────────────┐     ┌─────────────────────────┐     ┌──────────────────┐
│      User        │     │    OfferAnalysis        │     │  NegotiationSession     │     │  SessionMessage  │
│──────────────────│     │────────────────────────│     │─────────────────────────│     │──────────────────│
│ id (PK)          │──┐  │ id (PK)                │──┐  │ id (PK)                 │──┐  │ id (PK)          │
│ full_name        │  │  │ user_id (FK → User)     │  │  │ user_id (FK → User)     │  │  │ session_id (FK)  │
│ email (unique)   │  │  │ job_title               │  │  │ offer_id (FK → Offer)   │  │  │ role             │
│ hashed_password  │  └──│ company_name            │  │  │ session_type            │  └──│ content          │
│ role             │     │ industry, city, country  │  │  │ company_persona         │     │ created_at       │
│ preferred_provider│    │ years_of_experience     │  │  │ total_messages          │     └──────────────────┘
│ encrypted_*_key  │     │ education_level, skills  │  │  │ performance_score       │
│ is_active        │     │ offered_salary, currency │  │  │ assertiveness_score     │
│ created_at       │     │ market_low/mid/high      │  │  │ professionalism_score   │
└──────────────────┘     │ fairness_rating/score    │  │  │ clarity_score           │
                         │ counter_min/max          │  │  │ strategy_score          │
                         │ negotiation_scripts      │  └──│ feedback_summary        │
                         │ talking_points           │     │ strong/weak_moments     │
                         │ benefits_advice          │     │ status, started/ended_at│
                         │ llm_provider_used        │     └─────────────────────────┘
                         │ created_at               │
                         └────────────────────────┘
```

### 4.2 Model Details

| Model | Table | Key Columns | Relationships |
|---|---|---|---|
| **User** | `users` | id, full_name, email (unique), hashed_password, role (user\|admin), preferred_provider, 4× encrypted API keys, is_active, created_at | → OfferAnalysis (1:N, cascade delete), → NegotiationSession (1:N, cascade delete) |
| **OfferAnalysis** | `offer_analyses` | id, user_id (FK), job details (7 fields), compensation (2 fields), market benchmarks (3 fields), fairness (2 fields), counter-offer (3 fields), scripts + talking points + benefits (3 JSON fields), llm_provider_used, created_at | → User (N:1), → NegotiationSession (1:N, cascade delete) |
| **NegotiationSession** | `negotiation_sessions` | id, user_id (FK), offer_id (FK), session_type, company_persona, message counts (2), 5 performance scores, feedback + moments (3 fields), status, timestamps | → User (N:1), → OfferAnalysis (N:1), → SessionMessage (1:N, cascade delete) |
| **SessionMessage** | `session_messages` | id, session_id (FK), role (hr\|user), content (TEXT), created_at | → NegotiationSession (N:1) |

---

## 5. Authentication Architecture

### 5.1 Flow Diagram

```
┌─────────────┐    POST /auth/register     ┌──────────────┐
│   Browser    │ ──────────────────────────→ │   FastAPI     │
│  (Next.js)   │                            │   Backend     │
│              │    POST /auth/login        │              │
│              │ ──────────────────────────→ │  bcrypt hash  │
│              │ ←────────────────────────── │  JWT create   │
│              │    { access_token,          │              │
│              │      refresh_token }        │              │
│              │                            │              │
│  localStorage│    GET /auth/me            │              │
│  stores JWT  │ ──────────────────────────→ │  JWT verify   │
│              │    Authorization: Bearer    │  get_current  │
│              │ ←────────────────────────── │  _user dep    │
│              │    { user profile }         │              │
│              │                            │              │
│  On 401:     │    POST /auth/refresh      │              │
│  interceptor │ ──────────────────────────→ │  Rotate JWT   │
│  auto-retry  │ ←────────────────────────── │  New tokens   │
└─────────────┘                            └──────────────┘
```

### 5.2 Security Details

| Feature | Implementation |
|---|---|
| Password Hashing | bcrypt via passlib CryptContext (cost factor 12) |
| Access Token | JWT, 30 min expiry, contains user_id + role + type="access" |
| Refresh Token | JWT, 7 day expiry, contains user_id + role + type="refresh" |
| Token Storage | localStorage (access_token, refresh_token) |
| Auto-Refresh | Axios 401 interceptor → POST /auth/refresh → retry original request |
| API Key Storage | Fernet (AES-128-CBC) symmetric encryption at rest |
| Role Guard | `get_current_admin` dependency raises 403 if role ≠ "admin" |
| CORS | Only allows `http://localhost:3000` origin |

---

## 6. Multi-LLM Provider Architecture

### 6.1 Provider Chain

```
User Request
    │
    ▼
┌─────────────────────────────────┐
│     llm_service.call_llm()      │
│     or call_llm_chat()          │
│                                 │
│  1. Check preferred_provider    │
│  2. Build fallback chain:       │
│     [preferred] → groq →        │
│     openrouter → gemini →       │
│     openai                      │
│                                 │
│  3. For each provider:          │
│     - Check API key available   │
│     - Call provider function    │
│     - On 429: retry once        │
│     - On error: try next        │
│                                 │
│  4. Return (response, provider) │
└─────────────────────────────────┘
    │           │           │           │
    ▼           ▼           ▼           ▼
┌────────┐ ┌──────────┐ ┌────────┐ ┌────────┐
│  Groq  │ │OpenRouter │ │ Gemini │ │ OpenAI │
│ llama  │ │ llama    │ │ flash  │ │ gpt-4o │
│ 3.3-70b│ │ 3-70b   │ │ 2.0    │ │ mini   │
└────────┘ └──────────┘ └────────┘ └────────┘
```

### 6.2 Provider Details

| Provider | Model | Endpoint Style | Default |
|---|---|---|---|
| **Groq** | llama-3.3-70b-versatile | OpenAI-compatible REST | 1st priority |
| **OpenRouter** | meta-llama/llama-3-70b-instruct:free | OpenAI-compatible REST | 2nd priority |
| **Gemini** | gemini-2.0-flash | Google SDK (format translation) | 3rd priority |
| **OpenAI** | gpt-4o-mini | Native REST | 4th priority |

All providers support:
- **Single-turn** calls (`call_<provider>`) — for analysis, benchmarks, scoring
- **Multi-turn chat** calls (`call_<provider>_chat`) — for mock negotiation conversations
- **Connection testing** (`test_<provider>`) — for settings page verification

---

## 7. AI Module Specifications

### 7.1 Market Benchmark Module (`market_benchmark_service.py`)

**Input:** Job title, city, country, years of experience, education, industry, skills  
**Output:** `{ market_low, market_mid, market_high, confidence, notes }`  
**LLM Prompt:** Instructs AI to estimate salary range based on market data  
**Error Handling:** Retries with stricter prompt on JSON parse failure  

### 7.2 Offer Analysis Pipeline (`offer_analysis_service.py`)

**Orchestration Flow:**
```
OfferCreate data
    │
    ├── 1. get_market_benchmark() → market_low/mid/high
    │
    ├── 2. calculate_fairness() → score (0-100), rating
    │       Score = (offered - low) / (high - low) × 100
    │       Ratings: <25% underpaid | 25-55% fair | 55-80% above_market | 80%+ excellent
    │
    ├── 3. generate_negotiation_strategy() → counter range, scripts, talking points
    │
    └── 4. Save OfferAnalysis to database → return populated record
```

### 7.3 Negotiation Strategy Module (`negotiation_strategy_service.py`)

**Output Structure:**
```json
{
  "counter_min": 165000,
  "counter_max": 185000,
  "justification": "Based on market data showing...",
  "scripts": {
    "confident": "Thank you for the offer. Based on my research...",
    "diplomatic": "I appreciate the offer and am excited about...",
    "collaborative": "I'm thrilled about joining the team. I'd love to discuss..."
  },
  "talking_points": ["Market data shows...", "My experience in...", "..."],
  "benefits_advice": {
    "if_salary_firm": "Consider negotiating sign-on bonus...",
    "recommended_asks": ["Remote work flexibility", "Stock options", "..."],
    "red_lines": ["Below market minimum", "..."],
    "timing_advice": "Best to negotiate within 48 hours..."
  }
}
```

### 7.4 Mock Negotiation Module (`mock_negotiation_service.py`)

**HR Personas:**
| Persona | Budget Flexibility | Behavior |
|---|---|---|
| Flexible | 15% above initial offer | Willing to negotiate, explores options |
| Standard | 8-10% above initial offer | Some flexibility, needs justification |
| Tough | 3-5% above initial offer | Holds firm, pushes back hard |

**Conversation Flow:**
1. `start_negotiation()` → Creates session, generates HR opening statement
2. `send_message()` → Saves user message, builds conversation history, generates HR response
3. `end_session()` → Scores performance (see 7.5)

### 7.5 Performance Scoring Module (`performance_scoring_service.py`)

**Scoring Dimensions (weighted):**
| Dimension | Weight | What It Measures |
|---|---|---|
| Strategy | 35% | Market data usage, value proposition, sequencing |
| Clarity | 25% | Specific arguments, well-structured reasoning |
| Assertiveness | 20% | Clear asks with specific numbers |
| Professionalism | 20% | Respectful, confident tone |

**Output:** Overall score (0-100), 4 sub-scores, feedback summary, strong moments (message excerpts + explanations), weak moments (message excerpts + improvement suggestions)

### 7.6 Cheat Sheet PDF Module (`cheatsheet_service.py`)

**1-Page PDF Layout:**
1. Title + Job/Company header
2. Offer Summary table (position, salary, fairness)
3. Market Benchmark (low/mid/high)
4. Recommended Counter-Offer range (bold)
5. Top 5 Talking Points (bulleted)
6. Justification excerpt
7. If Salary Is Firm (alternative negotiation tactics)
8. What NOT to Say (4 common mistakes)

---

## 8. Full API Contract

### 8.1 Authentication Endpoints (`/auth`)

| Method | Path | Request | Response | Auth |
|---|---|---|---|---|
| POST | `/auth/register` | `{ full_name, email, password }` | `UserResponse` (201) | No |
| POST | `/auth/login` | `{ email, password }` | `{ access_token, refresh_token }` | No |
| POST | `/auth/refresh` | `?token=<refresh_token>` | `{ access_token, refresh_token }` | No |
| GET | `/auth/me` | — | `UserResponse` | JWT |

### 8.2 Offer Endpoints (`/offers`)

| Method | Path | Request | Response | Auth |
|---|---|---|---|---|
| POST | `/offers/analyze` | `OfferCreate` | `OfferResponse` (201) | JWT |
| GET | `/offers` | — | `List[OfferListResponse]` | JWT |
| GET | `/offers/{id}` | — | `OfferResponse` | JWT (owner) |
| DELETE | `/offers/{id}` | — | 204 No Content | JWT (owner) |
| GET | `/offers/{id}/strategy` | — | Strategy dict | JWT (owner) |

### 8.3 Negotiation Endpoints (`/negotiate`)

| Method | Path | Request | Response | Auth |
|---|---|---|---|---|
| POST | `/negotiate/start` | `{ offer_id, session_type, company_persona }` | `SessionDetailResponse` (201) | JWT |
| GET | `/negotiate/sessions` | — | `List[SessionListResponse]` | JWT |
| GET | `/negotiate/sessions/{id}` | — | `SessionDetailResponse` | JWT (owner) |
| POST | `/negotiate/sessions/{id}/message` | `{ content }` | `MessageResponse` | JWT (owner) |
| POST | `/negotiate/sessions/{id}/end` | — | `SessionResponse` | JWT (owner) |
| GET | `/negotiate/sessions/{id}/score` | — | `PerformanceScoreResponse` | JWT (owner) |

### 8.4 Export Endpoints (`/export`)

| Method | Path | Response | Auth |
|---|---|---|---|
| GET | `/export/{id}/cheatsheet` | PDF binary (attachment) | JWT (owner) |

### 8.5 Settings Endpoints (`/settings`)

| Method | Path | Request | Response | Auth |
|---|---|---|---|---|
| GET | `/settings/providers` | — | `ProviderStatusResponse` | JWT |
| PUT | `/settings/providers` | `ProviderUpdateRequest` | `ProviderStatusResponse` | JWT |
| POST | `/settings/providers/test` | `{ provider, api_key? }` | `{ provider, success }` | JWT |

### 8.6 Admin Endpoints (`/admin`)

| Method | Path | Response | Auth |
|---|---|---|---|
| GET | `/admin/stats` | Platform stats dict | Admin |
| GET | `/admin/users` | `List[UserResponse]` | Admin |
| PUT | `/admin/users/{id}/deactivate` | `{ message }` | Admin |

---

## 9. Frontend Screen-by-Screen Breakdown

### 9.1 Landing Page (`/`)

**Sections:**
1. **Navbar** — Logo, Login, Get Started
2. **Hero** — "Stop Leaving Money on the Table", CTA button, sample fairness card
3. **How It Works** — 3-step cards (Submit → Strategy → Practice)
4. **CTA** — "Join thousands who've increased offers by 15%"
5. **Footer** — Copyright + AI disclaimer

### 9.2 Login & Register (`/login`, `/register`)

- Centered card forms with validation
- Auto-login after registration
- Error display with red background
- Navigation links between login/register

### 9.3 Dashboard Overview (`/dashboard`)

- Welcome message with user's first name
- 4 stat cards: Offers Analyzed, Mock Sessions, Avg Score, New Analysis CTA
- Recent Analyses table (last 5 offers with fairness badges)
- "View All" link to history page

### 9.4 Analyze Page (`/dashboard/analyze`)

- 3-step OfferForm component
- **Step 1:** Job title, company, industry, city, country
- **Step 2:** Experience, education, skills (tag input)
- **Step 3:** Salary, currency, benefits (13 checkboxes)
- Processing animation overlay during AI analysis
- Redirects to results page on completion

### 9.5 Results Page (`/dashboard/results/[id]`)

- **Header:** Job title, company, location + Download Cheat Sheet / Practice Negotiation buttons
- **Row 1:** FairnessGauge (circular SVG) | BenchmarkCard (low/mid/high) | Offer Details
- **Row 2:** SalaryRangeChart (Recharts bar chart)
- **Row 3:** CounterOfferCard (recommended range)
- **Row 4:** NegotiationScriptCard (3-tab: Confident/Diplomatic/Collaborative + copy)
- **Row 5:** Talking Points (bulleted list)
- **Row 6:** Benefits Advice (if salary is firm section)

### 9.6 Negotiate Page (`/dashboard/negotiate/[id]`)

**3 Views (state machine):**

1. **Setup Modal** — Persona picker (Flexible/Standard/Tough), session type dropdown, Start button
2. **Chat Interface** — Full-screen chat with HR messages (left) and user messages (right), typing indicator, collapsible tips sidebar with talking points, End Session button
3. **Performance Report** — Overall score gauge, 4 dimension bars, feedback text, strong/weak moments, Practice Again button

### 9.7 History Page (`/dashboard/history`)

- Tab toggle: Offer Analyses | Negotiation Sessions
- **Offers tab:** List with job title, company, date, salary, fairness badge, delete button
- **Sessions tab:** List with session #, persona, message count, status badge, score

### 9.8 Settings Page (`/dashboard/settings`)

- Preferred provider dropdown (auto/groq/openrouter/openai/gemini)
- 4 provider cards with: status indicator (green/red), test button, API key input
- Save button with success message

### 9.9 Admin Pages (`/admin`, `/admin/users`)

- **Dashboard:** 3 stat cards (users, analyses, sessions) + recent users table
- **User Management:** Full table with ID, name, email, role badge, join date, Promote/Demote/Delete actions

---

## 10. End-to-End Application Flow

### Step 1 — User Opens the App

```
Browser → http://localhost:3000
→ Next.js renders landing page (server component)
→ Navbar shows Login + Get Started buttons
→ Hero section with "Stop Leaving Money on the Table"
→ User clicks "Get Started" → /register
```

### Step 2 — User Registers & Logs In

```
→ User fills: name="Ayesha Malik", email="ayesha@example.com", password="securePass123"
→ Frontend calls POST /auth/register → Backend creates User (bcrypt hash)
→ Frontend auto-calls POST /auth/login → Backend returns JWT tokens
→ Tokens saved to localStorage
→ Frontend calls GET /auth/me → Zustand store updated with user profile
→ Redirect to /dashboard
```

### Step 3 — User Analyzes an Offer

```
→ User clicks "New Analysis" card on dashboard → /dashboard/analyze
→ Fills 3-step form:
   Step 1: "Senior Software Engineer", "Spotify", "Technology", "Lahore", "Pakistan"
   Step 2: 5 years, Masters, skills: ["Python", "React", "AWS", "Docker"]
   Step 3: Salary 3,500,000 PKR, benefits: [Health, Remote, Stock Options]
→ Submit → ProcessingAnimation shows ("Analyzing your offer...")
→ Frontend calls POST /offers/analyze
→ Backend pipeline:
   1. get_market_benchmark() via Groq → market_low=2.8M, mid=3.8M, high=5.2M
   2. calculate_fairness() → score=27, rating="fair"
   3. generate_negotiation_strategy() → counter 3.8M-4.5M, 3 scripts, talking points
   4. Save to database
→ Returns OfferResponse with all analysis data
→ Frontend redirects to /dashboard/results/1
```

### Step 4 — User Reviews Results

```
→ Results page loads offer by ID
→ FairnessGauge shows 27/100 in yellow ("fair")
→ SalaryRangeChart shows offered (3.5M) vs market range (2.8M-5.2M)
→ CounterOfferCard shows "PKR 3,800,000 — PKR 4,500,000"
→ NegotiationScriptCard shows 3 scripts, user copies "Diplomatic" variant
→ User clicks "Download Cheat Sheet" → browser downloads PDF
→ User clicks "Practice Negotiation" → /dashboard/negotiate/1
```

### Step 5 — User Practices Negotiation

```
→ Setup modal: picks "Standard" persona, "Full Negotiation" type
→ Clicks "Start Negotiation"
→ Frontend calls POST /negotiate/start
→ Backend: creates NegotiationSession, generates HR opening:
   "Hello Ayesha, thank you for your interest in Spotify. We're pleased to
    extend an offer of PKR 3,500,000. This is a competitive package..."
→ Chat interface loads with HR message on left
→ User types response using talking points from sidebar
→ Each message: POST /negotiate/sessions/1/message
   → Backend saves user message, builds history, calls LLM for HR response
→ After 5-8 exchanges, user clicks "End Session"
→ Frontend calls POST /negotiate/sessions/1/end
→ Backend: score_performance() evaluates full transcript
   → Returns: overall=78, assertiveness=72, professionalism=85, clarity=80, strategy=75
   → Strong moments: "Good use of market data when you said..."
   → Weak moments: "Could have been more specific about..."
→ Performance report displays with gauge + bars + feedback
```

### Step 6 — User Views History

```
→ Dashboard shows updated stats: 1 offer, 1 session, avg score 78
→ History page shows both tabs populated
→ All data persists in SQLite database
```

---

## 11. State Management Architecture

### 11.1 Backend State (Database)

```
┌─────────────────────────────────┐
│         SQLite Database          │
│     (salary_coach.db)            │
│                                  │
│  Tables:                         │
│  ├── users                       │
│  ├── offer_analyses              │
│  ├── negotiation_sessions        │
│  └── session_messages            │
│                                  │
│  Access: SQLAlchemy SessionLocal │
│  Dependency: get_db() generator  │
└─────────────────────────────────┘
```

### 11.2 Frontend State

```
┌──────────────────────────────────────────┐
│            Zustand Auth Store             │
│  (lib/auth.ts)                            │
│                                           │
│  State: { user, loading }                 │
│  Actions: login, register, logout,        │
│           fetchUser, setUser              │
│  Persistence: JWT in localStorage         │
└──────────────────────────────────────────┘
         │
         ▼ useAuthStore()
┌──────────────────────────────────────────┐
│         Custom React Hooks               │
│                                           │
│  useAuth()         → auth guard + redirect│
│  useRequireAdmin() → admin guard          │
│  useOffers()       → offer CRUD state     │
│  useNegotiation()  → session state        │
│                                           │
│  Each hook manages local useState         │
│  + useCallback for API calls              │
└──────────────────────────────────────────┘
         │
         ▼ Axios Instance (lib/api.ts)
┌──────────────────────────────────────────┐
│      Request Interceptor                  │
│  → Adds Authorization: Bearer header      │
│                                           │
│      Response Interceptor (401)           │
│  → Reads refresh_token from localStorage  │
│  → POST /auth/refresh                     │
│  → Saves new tokens                       │
│  → Retries original request               │
│  → On failure: clear tokens, redirect     │
└──────────────────────────────────────────┘
```

---

## 12. Component Hierarchy

```
<RootLayout>                              (layout.tsx — Inter font, metadata)
├── <LandingPage />                       (page.tsx — hero, steps, CTA)
│   └── <Navbar />                        (unauthenticated variant)
│
├── <LoginPage />                         (login/page.tsx)
│   └── <Navbar />
│
├── <RegisterPage />                      (register/page.tsx)
│   └── <Navbar />
│
├── <DashboardLayout>                     (dashboard/layout.tsx — auth guard)
│   ├── <Navbar />                        (authenticated variant)
│   ├── <Sidebar />                       (left nav: Overview, Analyze, History, Settings)
│   └── <main>
│       ├── <DashboardPage />             (dashboard/page.tsx)
│       │   └── Stats cards + Recent offers table
│       │
│       ├── <AnalyzePage />               (analyze/page.tsx)
│       │   ├── <OfferForm />             (3-step form: job → background → compensation)
│       │   └── <ProcessingAnimation />   (loading overlay)
│       │
│       ├── <ResultsPage />               (results/[id]/page.tsx)
│       │   ├── <FairnessGauge />         (SVG circular gauge, 0-100)
│       │   ├── <BenchmarkCard />         (low/mid/high market range)
│       │   ├── <SalaryRangeChart />      (Recharts bar chart)
│       │   ├── <CounterOfferCard />      (recommended counter range)
│       │   └── <NegotiationScriptCard /> (3-tab: confident/diplomatic/collaborative)
│       │
│       ├── <NegotiatePage />             (negotiate/[id]/page.tsx — 3 views)
│       │   ├── Setup Modal               (persona picker + session type)
│       │   ├── <MockNegotiationChat />   (chat interface + tips sidebar)
│       │   └── <PerformanceScoreCard />  (score gauge + dimension bars + feedback)
│       │
│       ├── <HistoryPage />               (history/page.tsx — 2 tabs)
│       │
│       └── <SettingsPage />              (settings/page.tsx)
│           └── <ProviderSettings />      (4 provider cards + preferred dropdown)
│
├── <AdminPage />                         (admin/page.tsx)
│   └── <RoleGuard> → Stats + Recent users
│
└── <AdminUsersPage />                    (admin/users/page.tsx)
    └── <RoleGuard> → User management table
```

---

## 13. Fairness Scoring Algorithm

```
Input:  offered_salary, market_low, market_mid, market_high

Step 1: Calculate position in range
        score = (offered - low) / (high - low) × 100
        score = clamp(score, 0, 100)

Step 2: Assign rating
        score < 25  → "underpaid"     (red)
        score < 55  → "fair"          (yellow)
        score < 80  → "above_market"  (green)
        score ≥ 80  → "excellent"     (blue)

Example:
  offered = 150,000  |  low = 120,000  |  mid = 165,000  |  high = 210,000
  score = (150,000 - 120,000) / (210,000 - 120,000) × 100
        = 30,000 / 90,000 × 100
        = 33.3
  rating = "fair" (yellow)
```

---

## 14. Color System

### Application Colors

| Element | Color | Hex |
|---|---|---|
| Primary (buttons, links, active) | Emerald | `#059669` / `#10b981` |
| Navbar background | Slate | `#1e293b` |
| Page background | Light gray | `#f8fafc` |
| Card background | White | `#ffffff` |
| Text primary | Slate 800 | `#1e293b` |
| Text secondary | Gray 500 | `#6b7280` |

### Fairness Rating Colors

| Rating | Text | Background |
|---|---|---|
| Underpaid | `text-red-500` | `bg-red-100 border-red-300` |
| Fair | `text-yellow-500` | `bg-yellow-100 border-yellow-300` |
| Above Market | `text-green-500` | `bg-green-100 border-green-300` |
| Excellent | `text-blue-500` | `bg-blue-100 border-blue-300` |

### Performance Score Colors

| Score Range | Color | Applies To |
|---|---|---|
| ≥ 80 | Green | Gauge stroke, bar fill |
| ≥ 60 | Yellow | Gauge stroke, bar fill |
| < 60 | Red | Gauge stroke, bar fill |

---

## 15. Seed / Dummy Data

The project includes a `seed_data.py` script that populates the database with realistic Pakistani professional dummy data for demonstration and testing purposes.

### Seeded Users

| Name | Email | Password | Role |
|---|---|---|---|
| Muhammad Ahmed Khan | ahmed@example.com | password123 | admin |
| Fatima Zahra Syed | fatima@example.com | password123 | user |
| Ali Hassan Raza | ali@example.com | password123 | user |

### Seeded Offer Analyses

| User | Job Title | Company | City | Offered | Fairness |
|---|---|---|---|---|---|
| Fatima | Senior Software Engineer | Systems Limited | Lahore | PKR 3,200,000 | fair (42) |
| Fatima | Data Scientist | Netsol Technologies | Lahore | PKR 2,800,000 | underpaid (18) |
| Ali | Full Stack Developer | 10Pearls | Islamabad | PKR 2,500,000 | fair (35) |
| Ali | DevOps Engineer | Arbisoft | Lahore | PKR 3,800,000 | above_market (68) |

### Seeded Negotiation Sessions

| User | Offer | Persona | Status | Score |
|---|---|---|---|---|
| Fatima | Systems Limited | standard | completed | 78 |
| Ali | 10Pearls | tough | completed | 65 |

---

## 16. Edge Cases Handled

| Edge Case | Backend Handling | Frontend Handling |
|---|---|---|
| **All LLM providers down** | Fallback chain exhausted → raises HTTPException 503 | Shows error toast, re-enables form |
| **Rate limited (429)** | Retries once with delay, then falls back to next provider | Processing animation continues seamlessly |
| **Invalid JWT** | Returns 401 Unauthorized | Axios interceptor auto-refreshes; if refresh fails, redirects to /login |
| **Expired refresh token** | Returns 401 | Clears localStorage, redirects to /login |
| **User not owner of offer** | Returns 404 (info-hiding) | Shows "Offer not found" message |
| **Offer not found** | Returns 404 | Shows centered "Offer not found" text |
| **JSON parse failure from LLM** | Retries with stricter prompt; on 2nd failure returns templated fallback | Renders whatever data is available |
| **Salary < $1000** | Pydantic validation rejects (422) | Client-side validation before submit |
| **Password too short** | Pydantic validation rejects (min 6 chars) | Client-side check + error display |
| **Duplicate email** | SQLAlchemy IntegrityError → 400 response | Shows error message from API |
| **Admin self-deactivation** | API prevents (400 error) | N/A (button exists but API blocks) |
| **Empty skills/benefits** | Default to empty arrays `[]` | Form allows submission with none selected |

---

## 17. How to Start the Project

### Prerequisites
- Python 3.10+ installed
- Node.js 18+ installed
- At least one LLM API key (Groq recommended — free tier)

### Backend Setup

```bash
# 1. Navigate to backend
cd ai-salary-negotiation-coach/backend

# 2. Create virtual environment
python -m venv .venv

# 3. Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Configure environment variables
# Edit .env with your API keys (at minimum GROQ_API_KEY)

# 6. Seed dummy data (optional)
python seed_data.py

# 7. Start the backend server
python -m uvicorn main:app --host 127.0.0.1 --port 8000

# Backend runs at: http://127.0.0.1:8000
# API docs at: http://127.0.0.1:8000/docs
```

### Frontend Setup

```bash
# 1. Navigate to frontend
cd ai-salary-negotiation-coach/frontend

# 2. Install dependencies
npm install

# 3. Start the dev server
npm run dev

# Frontend runs at: http://localhost:3000
```

### Verify Everything Works

1. Open **http://localhost:3000** in your browser
2. You should see the landing page with "Stop Leaving Money on the Table"
3. Click **"Get Started"** to register a new account
4. Or login with seeded credentials: `fatima@example.com` / `password123`
5. Click **"New Analysis"** to analyze an offer
6. Fill out the 3-step form and submit
7. View results with fairness gauge, salary chart, counter-offer, and scripts
8. Click **"Practice Negotiation"** to start a mock session
9. Chat with the AI HR manager and end the session to see your score
10. Download the **cheat sheet PDF** from the results page
11. Admin panel: login as `ahmed@example.com` / `password123` → visit `/admin`

---

## 18. File Statistics

### Backend (30 files, ~1,855 lines)

| Category | Files | Lines |
|---|---|---|
| Core (database, main) | 2 | 60 |
| Models | 5 (incl. __init__) | 129 |
| Schemas | 5 (incl. __init__) | 217 |
| Routers | 7 (incl. __init__) | 409 |
| Services | 13 | 1,040 |

### Frontend (27 files, ~2,028 lines)

| Category | Files | Lines |
|---|---|---|
| App Pages | 10 | 690 |
| Components | 13 | 987 |
| Hooks | 3 | 197 |
| Lib Utilities | 3 | 154 |

### Dependencies

| Layer | Count | Key Packages |
|---|---|---|
| Python (pip) | 47 | fastapi, sqlalchemy, python-jose, bcrypt, cryptography, reportlab, google-generativeai |
| Node (npm) | 16 | next, react, typescript, tailwindcss, axios, zustand, recharts, lucide-react |

---

## 19. Key Design Decisions

| Decision | Rationale |
|---|---|
| **Multi-LLM with fallback** | No single point of failure; users aren't locked to one provider; free tiers available |
| **Fernet encryption for API keys** | User keys stored encrypted at rest; Fernet provides authenticated encryption (AES-128-CBC + HMAC) |
| **JWT with refresh tokens** | Access tokens expire in 30 min (security); refresh tokens last 7 days (convenience); auto-refresh interceptor makes it seamless |
| **SQLite over PostgreSQL** | Zero-config, file-based, perfect for single-server deployment; can migrate to Postgres later |
| **Zustand over Redux** | Minimal boilerplate for simple auth state; no need for Redux's ceremony |
| **Axios over fetch** | Interceptors make JWT auto-refresh clean; request/response transformers |
| **ReportLab for PDF** | Pure Python, no external dependencies, full layout control |
| **3 negotiation scripts** | Covers different personality types; users pick the tone that matches their style |
| **4-dimension scoring** | Granular feedback beyond a single number; actionable improvement areas |
| **Next.js App Router** | File-based routing, server/client component split, built-in optimization |
| **Tailwind CSS v4** | New `@import "tailwindcss"` syntax, no config file needed, JIT by default |
