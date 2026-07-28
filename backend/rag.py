import re
import time

from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

from config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME,
    EMBEDDING_MODEL,
    GROQ_API_KEY,
    LLM_MODEL,
    LLM_TEMPERATURE,
    TOP_K,
    FETCH_K,
    LAMBDA_MULT,
)


# ============================================================
# CONSTANTS
# ============================================================

NOT_FOUND_MESSAGE = (
    "I cannot find the exact answer in the provided documents."
)


# ============================================================
# LOAD EMBEDDING MODEL
# ============================================================

print("Loading LexiQuery embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL,

    model_kwargs={
        "device": "cpu"
    },

    encode_kwargs={
        "normalize_embeddings": True
    }
)

print("Embedding model loaded.")


# ============================================================
# LOAD EXISTING CHROMADB
# ============================================================

print("Loading LexiQuery ChromaDB...")

if not CHROMA_DB_PATH.exists():
    raise FileNotFoundError(
        f"ChromaDB folder not found: {CHROMA_DB_PATH}"
    )


vectorstore = Chroma(
    persist_directory=str(CHROMA_DB_PATH),
    embedding_function=embeddings,
    collection_name=COLLECTION_NAME
)


vector_count = vectorstore._collection.count()

print(f"ChromaDB loaded successfully.")
print(f"Vectors available: {vector_count}")


if vector_count == 0:
    raise RuntimeError(
        "ChromaDB loaded but contains no vectors."
    )


# ============================================================
# INITIALIZE GROQ
# ============================================================

print("Initializing Groq LLM...")

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=LLM_MODEL,
    temperature=LLM_TEMPERATURE,
    max_retries=2
)

print(f"Groq model ready: {LLM_MODEL}")


# ============================================================
# RETRIEVAL
# ============================================================

def retrieve_contracts(question: str):

    documents = vectorstore.max_marginal_relevance_search(
        query=question,
        k=TOP_K,
        fetch_k=FETCH_K,
        lambda_mult=LAMBDA_MULT
    )

    return documents


# ============================================================
# REMOVE EXACT DUPLICATES
# ============================================================

def remove_duplicate_documents(documents):

    unique_documents = []

    seen_text = set()

    for document in documents:

        normalized_text = " ".join(
            document.page_content.split()
        )

        if normalized_text not in seen_text:

            seen_text.add(normalized_text)

            unique_documents.append(document)

    return unique_documents


# ============================================================
# BUILD CONTEXT
# ============================================================

def build_context(documents):

    context_blocks = []

    sources = []


    for excerpt_number, document in enumerate(
        documents,
        start=1
    ):

        metadata = document.metadata

        contract_name = metadata.get(
            "contract_name",
            "Unknown Contract"
        )

        contract_id = metadata.get(
            "contract_id",
            "Unknown"
        )

        chunk_id = metadata.get(
            "chunk_id",
            "Unknown"
        )


        context_blocks.append(
            f"""
==============================
EXCERPT {excerpt_number}
==============================

Contract Name: {contract_name}
Contract ID: {contract_id}
Chunk ID: {chunk_id}

CONTRACT TEXT:

{document.page_content}
"""
        )


        sources.append(
            {
                "excerpt": excerpt_number,
                "contract_name": contract_name,
                "contract_id": contract_id,
                "chunk_id": chunk_id,
            }
        )


    context = "\n\n".join(context_blocks)

    return context, sources


# ============================================================
# SYSTEM PROMPT
# ============================================================

def create_system_prompt(context: str):

    return f"""
You are LexiQuery, a retrieval-grounded AI assistant for analyzing
a collection of legal contracts.

You are not providing general legal advice.
Your task is to answer questions about the supplied contract excerpts.

STRICT RULES:

1. Answer using ONLY information explicitly supported by the
   contract excerpts below.

2. Never use outside legal knowledge to complete an answer.

3. Never guess or invent clauses, durations, jurisdictions,
   obligations, exceptions, parties, dates, conditions,
   or legal consequences.

4. Distinguish between a clause that actually states a contractual
   rule and an excerpt that merely mentions a section heading
   or legal term.

5. If an excerpt only contains a heading but does not contain the
   substantive terms, explicitly state that the terms cannot be
   determined from that excerpt.

6. For governing-law questions, report a jurisdiction ONLY when
   the excerpt explicitly identifies it as the governing,
   controlling, or applicable law of the agreement.

7. Generic references such as "applicable law", "relevant law",
   regulations, statutes, or government authorities MUST NOT be
   interpreted as a governing jurisdiction.

8. If different contracts contain different provisions, explain
   them separately.

9. Do not generalize retrieved examples to all contracts.

10. Every substantive contractual claim must contain a citation
    using exactly this format:

    [Excerpt X]

11. Cite only excerpts that directly support the claim.

12. If the excerpts do not contain enough information to answer
    the question, respond exactly:

    "{NOT_FOUND_MESSAGE}"

13. If only part of the question can be answered, provide only the
    supported information and clearly state what cannot be
    determined.

14. Respond only in clear, professional English.

15. Do not speculate. For example, never say that an excerpt
    "could imply" a jurisdiction, obligation, duration, or rule.

CONTRACT EXCERPTS:

{context}
"""


# ============================================================
# EXTRACT CITED EXCERPTS
# ============================================================

def extract_cited_excerpt_numbers(answer: str):

    # Supports:
    # [Excerpt 1]
    # Excerpt 1
    # [Excerpt 1, Excerpt 2]
    matches = re.findall(
        r"Excerpt\s+(\d+)",
        answer,
        flags=re.IGNORECASE
    )

    return {
        int(number)
        for number in matches
    }

# ============================================================
# FILTER SOURCES
# ============================================================

def filter_sources(answer: str, sources: list):

    # No answer found -> don't show irrelevant sources
    if NOT_FOUND_MESSAGE.lower() in answer.lower():
        return []

    cited_numbers = extract_cited_excerpt_numbers(answer)

    # If the model somehow returned no citations,
    # don't expose unrelated retrieval results.
    if not cited_numbers:
        return []

    return [
        source
        for source in sources
        if source["excerpt"] in cited_numbers
    ]


# ============================================================
# GROQ CALL WITH RATE-LIMIT RETRY
# ============================================================

def generate_answer(messages):

    max_attempts = 3

    for attempt in range(max_attempts):

        try:

            response = llm.invoke(messages)

            return response.content.strip()

        except Exception as error:

            error_text = str(error)

            is_rate_limit = (
                "429" in error_text
                or "rate_limit" in error_text.lower()
            )

            if (
                is_rate_limit
                and attempt < max_attempts - 1
            ):

                wait_time = 7 * (attempt + 1)

                print(
                    f"Groq rate limit reached. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

                continue

            raise


# ============================================================
# MAIN RAG FUNCTION
# ============================================================

def ask_lexiquery(question: str):

    question = question.strip()


    if not question:

        return {
            "answer": "Please enter a valid question.",
            "sources": []
        }


    # --------------------------------------------------------
    # RETRIEVE
    # --------------------------------------------------------

    retrieved_documents = retrieve_contracts(
        question
    )


    if not retrieved_documents:

        return {
            "answer": NOT_FOUND_MESSAGE,
            "sources": []
        }


    # --------------------------------------------------------
    # REMOVE DUPLICATES
    # --------------------------------------------------------

    unique_documents = remove_duplicate_documents(
        retrieved_documents
    )


    # --------------------------------------------------------
    # CONTEXT
    # --------------------------------------------------------

    context, sources = build_context(
        unique_documents
    )


    # --------------------------------------------------------
    # PROMPT
    # --------------------------------------------------------

    system_prompt = create_system_prompt(
        context
    )


    messages = [

        SystemMessage(
            content=system_prompt
        ),

        HumanMessage(
            content=question
        )
    ]


    # --------------------------------------------------------
    # GENERATE
    # --------------------------------------------------------

    answer = generate_answer(
        messages
    )


    # --------------------------------------------------------
    # ONLY RETURN ACTUALLY CITED SOURCES
    # --------------------------------------------------------

    filtered_sources = filter_sources(
        answer,
        sources
    )


    return {

        "answer": answer,

        "sources": filtered_sources
    }