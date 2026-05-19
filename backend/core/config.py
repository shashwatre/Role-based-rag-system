"""
Application-wide settings.
All configurable values live here so nothing is hardcoded in service code.
"""

# ── Available roles ───────────────────────────────────────────────
ROLES = [
    {"id": "backend_dev",  "label": "Backend Developer",  "icon": "⚙️"},
    {"id": "frontend_dev", "label": "Frontend Developer", "icon": "🎨"},
    {"id": "qa",           "label": "QA Engineer",        "icon": "🧪"},
    {"id": "sales",        "label": "Sales",              "icon": "💼"},
    {"id": "hr",           "label": "Human Resources",    "icon": "👥"},
    {"id": "manager",      "label": "Manager",            "icon": "📊"},
]

# ── Paths (will be used in later steps) ──────────────────────────
UPLOAD_DIR = "uploads"          # local folder for uploaded docs
FAISS_INDEX_DIR = "faiss_index" # local folder for FAISS index files

# ── Chunking parameters ─────────────────────────────────────────
CHUNK_SIZE = 512    # tokens per chunk
CHUNK_OVERLAP = 50  # overlap between consecutive chunks

# ── LLM (Ollama) ────────────────────────────────────────────────
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "phi3:mini"

# ── Embeddings ───────────────────────────────────────────────────
EMBEDDING_MODEL = "all-MiniLM-L6-v2"   # 384-dim, fast, good quality
