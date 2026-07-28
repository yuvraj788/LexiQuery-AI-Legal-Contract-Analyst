from typing import List

from pydantic import BaseModel, Field


# ============================================================
# REQUEST
# ============================================================

class AskRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=2,
        max_length=2000,
        description="Question about the contract knowledge base"
    )


# ============================================================
# SOURCE
# ============================================================

class Source(BaseModel):

    excerpt: int

    contract_name: str

    contract_id: int | str

    chunk_id: int | str


# ============================================================
# RESPONSE
# ============================================================

class AskResponse(BaseModel):

    answer: str

    sources: List[Source]