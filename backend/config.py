import os
from pathlib import Path

from dotenv import load_dotenv


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")


# ============================================================
# GROQ
# ============================================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY was not found. "
        "Please add it to backend/.env"
    )


# ============================================================
# CHROMADB
# ============================================================

CHROMA_DB_PATH = BASE_DIR / "lexiquery_chroma_db"

COLLECTION_NAME = "lexiquery_contracts"


# ============================================================
# EMBEDDING MODEL
# ============================================================

EMBEDDING_MODEL = (
    "sentence-transformers/all-MiniLM-L6-v2"
)


# ============================================================
# GROQ MODEL
# ============================================================

LLM_MODEL = "llama-3.1-8b-instant"

LLM_TEMPERATURE = 0.0


# ============================================================
# RETRIEVAL
# ============================================================

TOP_K = 8

FETCH_K = 30

LAMBDA_MULT = 0.75