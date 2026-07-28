from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas import AskRequest, AskResponse
from rag import ask_lexiquery, vector_count


# ============================================================
# FASTAPI APP
# ============================================================

app = FastAPI(
    title="LexiQuery API",
    description=(
        "RAG-powered API for querying "
        "the LexiQuery contract knowledge base."
    ),
    version="1.0.0"
)


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


# ============================================================
# ROOT
# ============================================================

@app.get("/")
def root():

    return {
        "name": "LexiQuery API",
        "status": "running",
        "message": "LexiQuery backend is ready."
    }


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "vector_database": "connected",
        "vectors": vector_count
    }


# ============================================================
# ASK LEXIQUERY
# ============================================================

@app.post(
    "/ask",
    response_model=AskResponse
)
def ask(request: AskRequest):

    try:

        result = ask_lexiquery(
            request.question
        )

        return result

    except Exception as error:

        print(
            "LexiQuery API Error:",
            str(error)
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "LexiQuery was unable to process "
                "the question."
            )
        )