TheCompanion – Enterprise AI Internal Knowledge Assistant

An Enterprise Retrieval-Augmented Generation (RAG) platform that enables employees to securely query internal company knowledge using natural language while enforcing Role-Based Access Control (RBAC).

The application combines FastAPI, React, PostgreSQL, FAISS, Sentence Transformers, and Ollama to build an AI-powered internal knowledge system capable of semantic search, secure document retrieval, and conversational question answering.

✨ Features
Authentication & Authorization
JWT Authentication
Secure password hashing
Role Based Access Control (RBAC)
Persistent login sessions
Protected API endpoints
Knowledge Management
Upload PDF and TXT documents
Automatic text extraction
Intelligent document chunking
Semantic embedding generation
FAISS vector indexing
Role-restricted documents
AI Assistant
Retrieval Augmented Generation (RAG)
Semantic similarity search
Context-aware responses
Source citation for every answer
Ollama powered local LLM
Enterprise Dashboard
Modern SaaS interface
Admin dashboard
Secure upload portal
AI chat interface
Responsive design

Architecture
                React Frontend
                      │
              Axios + JWT Authentication
                      │
                      ▼
               FastAPI Backend
                      │
     ┌────────────────┼────────────────┐
     │                │                │
 Authentication   Document Upload   AI Chat
     │                │                │
     ▼                ▼                ▼
 PostgreSQL     Text Extraction   Embeddings
     │                │                │
     └────────────► FAISS ◄────────────┘
                      │
                      ▼
                Ollama LLM
                      │
                      ▼
            AI Generated Response
Tech Stack
Frontend
React
Vite
TailwindCSS
Axios
Lucide React
Backend
FastAPI
SQLAlchemy
Alembic
Pydantic
Uvicorn
AI Stack
Ollama
Sentence Transformers
FAISS
PyMuPDF
Database
PostgreSQL
Authentication
JWT Tokens
Passlib
OAuth2 Password Bearer
📂 Project Structure
TheCompanion
│
├── frontend
│   ├── components
│   ├── services
│   ├── assets
│   └── App.jsx
│
├── backend
│   ├── auth
│   ├── chat
│   ├── documents
│   ├── embeddings
│   ├── retrieval
│   ├── core
│   ├── alembic
│   └── main.py
│
└── README.md

Application Flow
1. User Login
User
   │
   ▼
Login Form
   │
   ▼
FastAPI Authentication
   │
   ▼
JWT Token Generated
   │
   ▼
Stored in Browser

3. Upload Document (Admin)
Admin Uploads PDF
        │
        ▼
Extract Text
        │
        ▼
Chunk Document
        │
        ▼
Generate Embeddings
        │
        ▼
Store in FAISS
        │
        ▼
Save Metadata in PostgreSQL

5. AI Chat
User Question
      │
      ▼
Create Query Embedding
      │
      ▼
Search FAISS
      │
      ▼
Retrieve Relevant Chunks
      │
      ▼
Apply Role Filtering
      │
      ▼
Send Context to Ollama
      │
      ▼
Generate Final Answer


Role-Based Access
Role	Permissions
Admin	Upload documents, manage knowledge base, query AI
Employee	Query AI knowledge base
Manager	Access manager-specific documents
Backend Developer	Access backend documentation
Frontend Developer	Access frontend documentation
QA	Access QA documentation


Installation
Backend
git clone https://github.com/yourusername/Role-Based-RAG-System.git

cd backend

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

Configure your .env file:

DATABASE_URL=postgresql://username:password@localhost/dbname
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
OLLAMA_BASE_URL=http://localhost:11434

Run migrations:

alembic upgrade head

Start the backend:

uvicorn main:app --reload
Frontend
cd frontend

npm install

npm run dev
Start Ollama
ollama run llama3
📡 API Overview
Authentication
POST /api/auth/register
POST /api/auth/login
GET  /api/auth/me
Documents
POST /api/upload
Chat
POST /api/chat
Roles
GET /api/roles


Future Improvements
Multi-document conversations
Streaming AI responses
Conversation history
Redis caching
Docker deployment
Kubernetes support
AWS S3 document storage
Background task processing with Celery
Admin analytics dashboard
User activity logs
Multi-tenant organization support


 What I Learned

This project helped me gain practical experience with:

Building REST APIs using FastAPI
SQLAlchemy ORM and PostgreSQL
Database migrations using Alembic
JWT Authentication
React state management with Hooks
Axios interceptors
Retrieval-Augmented Generation (RAG)
Vector databases using FAISS
Embedding generation with Sentence Transformers
Local LLM deployment using Ollama
Enterprise role-based authorization
Modern React + TailwindCSS UI architecture
