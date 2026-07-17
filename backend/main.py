"""
AI Internal Knowledge Assistant — FastAPI Application

Entry point for the backend.  Mounts all module routers and
configures CORS so the React frontend can talk to this server.
"""
import os
from dotenv import load_dotenv

# Load .env configurations before importing other modules
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from auth.router import router as auth_router
from chat.router import router as chat_router
from documents.router import router as documents_router

# ── App initialisation ───────────────────────────────────────────
app = FastAPI(
    title="AI Knowledge Assistant",
    description="Role-based RAG assistant for internal company knowledge",
    version="0.1.0",
)

# ── CORS — allow the Vite dev server (port 5173) ────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Mount routers ────────────────────────────────────────────────
app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(documents_router)


# ── Health check ─────────────────────────────────────────────────
@app.get("/")
async def root():
    return {"status": "ok", "message": "AI Knowledge Assistant API is running"}
