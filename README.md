# AI Salary Negotiation Coach

An AI-powered full-stack application that helps users negotiate salaries effectively by providing real-time guidance, market benchmarking, offer analysis, and negotiation strategies.

## 📋 Project Structure

```
AI_Salary_Negotiation_Coach/
├── backend/                      # Python FastAPI backend
│   ├── models/                   # Database models (User, NegotiationSession, Offer, etc.)
│   ├── routers/                  # API endpoints (auth, negotiation, offers, admin, etc.)
│   ├── schemas/                  # Request/response schemas
│   ├── services/                 # Business logic (LLM providers, market benchmarking, etc.)
│   ├── database.py               # Database configuration
│   ├── main.py                   # FastAPI application entry point
│   ├── requirements.txt          # Python dependencies
│   └── seed_data.py              # Data seeding script
│
├── frontend/                     # Next.js React frontend
│   ├── src/
│   │   ├── app/                  # Next.js app router (pages & layouts)
│   │   ├── components/           # Reusable React components
│   │   ├── hooks/                # Custom React hooks (auth, negotiations, offers)
│   │   └── lib/                  # Utility functions & API client
│   ├── package.json              # Node dependencies
│   ├── tsconfig.json             # TypeScript configuration
│   └── next.config.ts            # Next.js configuration
│
└── README.md                     # This file
```

## 🚀 Features

- **Real-time Negotiation Assistance**: Chat with AI coach during salary negotiations
- **Market Benchmarking**: Compare offers against market data
- **Offer Analysis**: Detailed breakdown of salary components and fairness assessment
- **Negotiation Scripts**: AI-generated strategies tailored to your situation
- **Performance Scoring**: Track negotiation performance metrics
- **Mock Negotiations**: Practice negotiations with AI before the real deal
- **Multi-LLM Support**: Works with OpenAI, Groq, Gemini, and OpenRouter
- **User Authentication**: Secure login and registration
- **Admin Dashboard**: Manage users and view analytics
- **Export Results**: Export negotiation history and analysis

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: SQLAlchemy ORM
- **Authentication**: JWT tokens
- **LLM Providers**: OpenAI, Groq, Google Gemini, OpenRouter
- **Encryption**: Cryptography for sensitive data

### Frontend
- **Framework**: Next.js 14+
- **Language**: TypeScript
- **Styling**: CSS Modules / Tailwind CSS
- **HTTP Client**: Axios / Fetch API
- **State Management**: React Hooks & Context

## 📦 Prerequisites

- **Python 3.8+** (for backend)
- **Node.js 18+** (for frontend)
- **npm or yarn** (for frontend dependency management)
- **API Keys** for at least one LLM provider:
  - OpenAI API key
  - Google Gemini API key
  - Groq API key
  - OpenRouter API key (optional)

## ⚙️ Setup Instructions

### Backend Setup

1. **Install Python dependencies**:
   ```bash
   cd ai-salary-negotiation-coach/backend
   pip install -r requirements.txt
   ```

2. **Configure environment variables** (create `.env` file in backend directory):
   ```env
   DATABASE_URL=sqlite:///./test.db
   OPENAI_API_KEY=your_openai_key
   GEMINI_API_KEY=your_gemini_key
   GROQ_API_KEY=your_groq_key
   OPENROUTER_API_KEY=your_openrouter_key
   JWT_SECRET_KEY=your_secret_key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

3. **Initialize the database**:
   ```bash
   python database.py
   ```

4. **Seed sample data** (optional):
   ```bash
   python seed_data.py
   ```

5. **Run the backend server**:
   ```bash
   uvicorn main:app --reload --port 8000
   ```
   The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Install dependencies**:
   ```bash
   cd ai-salary-negotiation-coach/frontend
   npm install
   ```

2. **Configure environment variables** (create `.env.local` file in frontend directory):
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

3. **Run the development server**:
   ```bash
   npm run dev
   ```
   The application will be available at `http://localhost:3000`

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `POST /api/auth/refresh` - Refresh access token

### Negotiations
- `GET /api/negotiations` - List user's negotiations
- `POST /api/negotiations` - Start new negotiation
- `GET /api/negotiations/{id}` - Get negotiation details
- `POST /api/negotiations/{id}/messages` - Send message in negotiation

### Offers
- `POST /api/offers/analyze` - Analyze a job offer
- `GET /api/offers/benchmark` - Get market benchmarks
- `GET /api/offers` - List user's offers

### Settings
- `GET /api/settings` - Get user settings
- `PUT /api/settings` - Update user settings
- `PUT /api/settings/providers` - Configure LLM providers

### Admin
- `GET /api/admin/users` - List all users (admin only)
- `GET /api/admin/stats` - View system statistics (admin only)

## 🎯 Key Services

### LLM Providers
- `openai_provider.py` - OpenAI GPT integration
- `groq_provider.py` - Groq API integration
- `gemini_provider.py` - Google Gemini integration
- `openrouter_provider.py` - OpenRouter integration

### Core Services
- `llm_service.py` - Manages LLM provider selection and usage
- `negotiation_strategy_service.py` - Generates negotiation strategies
- `offer_analysis_service.py` - Analyzes and scores offers
- `market_benchmark_service.py` - Provides market salary data
- `performance_scoring_service.py` - Calculates negotiation performance
- `auth_service.py` - Handles user authentication & authorization
- `encryption_service.py` - Encrypts sensitive data

## 🔐 Security Considerations

- Sensitive LLM API keys are encrypted in database
- JWT tokens for secure API authentication
- User passwords are hashed with bcrypt
- Input validation on all endpoints
- CORS configuration for frontend-backend communication
- SQL injection prevention through SQLAlchemy ORM

## 📚 Documentation

For detailed information about specific components, see:
- [Backend Code Explainer](./ai-salary-negotiation-coach/code_explainer.md)
- [Frontend CLAUDE.md](./ai-salary-negotiation-coach/frontend/CLAUDE.md)
- [Frontend AGENTS.md](./ai-salary-negotiation-coach/frontend/AGENTS.md)
- [Copilot Prompt](./AI_Salary_Negotiation_Coach_Copilot_Prompt.md)

## 🚢 Deployment

### Backend Deployment
- Can be deployed to Heroku, Railway, or any cloud provider supporting Python
- Use PostgreSQL for production instead of SQLite
- Set environment variables in your hosting platform

### Frontend Deployment
- Deploy to Vercel (recommended for Next.js)
- Or use Netlify, AWS Amplify, or other static hosting
- Update `NEXT_PUBLIC_API_URL` to production backend URL

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -am 'Add new feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit a pull request

## 📝 License

This project is proprietary. All rights reserved.

## 📞 Support

For issues, questions, or suggestions, please open an issue in the project repository.

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/en/20/)
- [JWT Authentication](https://jwt.io/introduction)

---

**Last Updated**: May 2026
