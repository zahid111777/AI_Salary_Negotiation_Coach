from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from models import User, OfferAnalysis, NegotiationSession, SessionMessage
from routers import auth, offers, negotiation, export, settings, admin

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Salary Negotiation Coach",
    description="AI-powered salary negotiation analysis and coaching platform",
    version="1.0.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(offers.router)
app.include_router(negotiation.router)
app.include_router(export.router)
app.include_router(settings.router)
app.include_router(admin.router)


@app.get("/")
def root():
    return {"message": "AI Salary Negotiation Coach API", "version": "1.0.0"}


@app.get("/health")
def health():
    return {"status": "healthy"}
