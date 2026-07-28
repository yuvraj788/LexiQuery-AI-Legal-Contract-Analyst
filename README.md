# LexiQuery - AI Legal Contract Analyst

## Project Overview

LexiQuery is an AI-powered legal contract question-answering system developed using Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG).

The system allows users to ask natural language questions about a collection of legal contracts. Instead of generating answers only from the general knowledge of the language model, LexiQuery retrieves relevant information from an indexed contract knowledge base and provides answers based on the retrieved contract excerpts.

The project uses a collection of 509 legal contracts from the CUAD (Contract Understanding Atticus Dataset). These contracts are processed, divided into smaller text chunks, converted into vector embeddings, and stored in ChromaDB.

When a user asks a question, the system retrieves the most relevant contract chunks from ChromaDB and provides them as context to the LLM. The final answer is generated using the retrieved legal context along with source information.

The application is implemented as a full-stack AI system using FastAPI for the backend and React for the frontend.

---

## Dataset Description

The dataset used in this project is:

**CUAD - Contract Understanding Atticus Dataset**

The dataset contains legal contracts covering different types of commercial agreements and legal clauses.

Dataset used in the project:

- Total contracts: 509
- Contract format used during processing: Extracted contract text
- Domain: Legal and commercial contracts

The contracts contain information related to areas such as:

- Confidentiality
- Termination
- Governing Law
- Non-Compete Clauses
- Assignment
- Licensing
- Intellectual Property
- Agreement Terms
- Contractual Obligations

The dataset is used as the knowledge base for the Retrieval-Augmented Generation system.

---

## Data Preprocessing

Before the contracts can be searched using semantic retrieval, the raw contract text is processed and converted into smaller chunks.

The `RecursiveCharacterTextSplitter` from LangChain is used for text splitting.

The preprocessing pipeline includes:

1. Loading the CUAD contract dataset
2. Extracting contract text
3. Cleaning and preparing contract documents
4. Splitting large contracts into smaller text chunks
5. Preserving contract metadata for source identification
6. Converting text chunks into vector embeddings
7. Storing the embeddings in ChromaDB

Metadata such as contract name, contract ID, and chunk ID is preserved so that retrieved answers can be associated with their original contract sources.

---

## Text Chunking

Legal contracts are generally too large to provide directly to an LLM for every question.

Therefore, each contract is divided into smaller overlapping text chunks.

Chunking improves retrieval because the vector database can search for specific sections of contracts instead of comparing a user question with an entire document.

The project uses LangChain's `RecursiveCharacterTextSplitter` to create the chunks.

Chunk overlap is used to preserve context between neighboring sections and reduce the possibility of important information being separated across chunk boundaries.

After preprocessing, the contract collection is represented by approximately 38,000 indexed text chunks in the current vector database.

---

## Embedding Model

The project uses the following sentence embedding model:

**all-MiniLM-L6-v2**

The embedding model converts both contract chunks and user questions into numerical vector representations.

These embeddings capture semantic meaning, allowing the system to retrieve contract sections based on meaning rather than relying only on exact keyword matching.

For example, a question about terminating an agreement can retrieve relevant termination clauses even when the wording in the contract differs from the wording used by the user.

---

## Vector Database

ChromaDB is used as the vector database for storing and retrieving contract embeddings.

Each indexed chunk contains:

- Contract text
- Vector embedding
- Contract name
- Contract ID
- Chunk ID
- Additional source metadata

When a question is submitted, the question is converted into an embedding and compared with the vectors stored in ChromaDB.

The most relevant contract chunks are retrieved and passed to the language model as context.

The generated ChromaDB database is not included directly in this GitHub repository because the database files exceed GitHub's standard file size limits.

---

## Retrieval-Augmented Generation

LexiQuery uses Retrieval-Augmented Generation to combine information retrieval with Large Language Model generation.

The RAG pipeline works in the following sequence:

1. User enters a legal contract question.
2. The question is converted into a vector embedding.
3. ChromaDB searches the indexed contract knowledge base.
4. Relevant contract chunks are retrieved.
5. Retrieved chunks are organized as context.
6. The context and user question are sent to the LLM.
7. The LLM generates an answer based on the retrieved context.
8. Contract sources associated with the retrieved information are returned with the answer.

This approach reduces the dependence on the LLM's general knowledge and makes the generated response more closely grounded in the contract collection.

---

## Large Language Model

The application uses the Groq API for LLM inference.

Model used:

**Llama 3.1 8B Instant**

The language model receives:

- User question
- Retrieved contract excerpts
- System instructions for grounded answering

The system prompt instructs the model to answer using the retrieved legal context and avoid making unsupported claims.

If sufficient information cannot be found in the retrieved context, the system is designed to indicate that the exact answer could not be found in the provided documents.

---

## Source Attribution

An important feature of LexiQuery is source attribution.

Along with the generated answer, the system can return information about the contract chunks used during retrieval.

Source information includes:

- Excerpt number
- Contract name
- Contract ID
- Chunk ID

This allows users to understand which contracts were retrieved when answering a question.

Example:

```text
Excerpt 4

Contract:
Monsanto Company - SECOND A_R EXCLUSIVE AGENCY AND MARKETING AGREEMENT.pdf

Contract ID: 291
Chunk ID: 23379
```

---

## Example Questions

The system can answer questions such as:

```text
How long do confidentiality obligations last?
```

```text
What are the conditions that allow a party to terminate the agreement early?
```

```text
Which jurisdictions are explicitly stated as the governing law?
```

```text
What specific non-compete durations are stated in the contracts?
```

The system can also reject questions when the required information is not available in the contract knowledge base.

For example:

```text
What is the CEO's favorite food?
```

Expected behavior:

```text
I cannot find the exact answer in the provided documents.
```

---

## Backend

The backend is developed using FastAPI.

The backend is responsible for:

- Loading the embedding model
- Loading the ChromaDB vector database
- Receiving questions from the frontend
- Performing semantic retrieval
- Constructing the RAG context
- Sending prompts to the Groq LLM
- Returning generated answers
- Returning source metadata
- Handling API requests and responses

The main API endpoint used by the application is:

```text
POST /ask
```

Example request:

```json
{
  "question": "How long do confidentiality obligations last?"
}
```

The API returns the generated answer together with retrieved source information.

---

## Frontend

The frontend is developed using React and Vite.

The user interface provides a chatbot-style experience where users can interact with the contract knowledge base.

The frontend includes:

- Question input
- Chat interface
- Generated answer display
- Retrieved source cards
- Suggested legal questions
- Loading state
- Knowledge base status
- Responsive interface

The frontend communicates with the FastAPI backend through HTTP API requests.

---

## Technologies Used

### Artificial Intelligence and NLP

- Large Language Models
- Retrieval-Augmented Generation
- Semantic Search
- Sentence Embeddings
- Prompt Engineering

### Backend

- Python
- FastAPI
- Uvicorn
- LangChain
- Groq API
- ChromaDB
- Hugging Face Sentence Transformers

### Frontend

- React
- JavaScript
- CSS
- Vite

### Dataset

- CUAD Contract Understanding Dataset

---



## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yuvraj788/LexiQuery-AI-Legal-Contract-Analyst.git
```

Move into the project directory:

```bash
cd LexiQuery-AI-Legal-Contract-Analyst
```

---

### 2. Backend Setup

Move into the backend directory:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file inside the `backend` directory.

The repository contains `.env.example` as a reference.

Add the required Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

API keys should never be committed directly to the GitHub repository.

---

## ChromaDB Setup

The generated ChromaDB database is not stored in this repository because the database is approximately 287 MB and contains a file larger than GitHub's standard 100 MB individual file limit.

The backend expects the vector database at:

```text
backend/lexiquery_chroma_db/
```

The database must be generated from the CUAD dataset using the same embedding model and preprocessing pipeline before running the complete RAG application.

The vector database should contain the indexed contract chunks together with their source metadata.

---



```text
http://127.0.0.1:8000/docs
```

---


## Application Workflow

The complete application workflow is:

```text
CUAD Contracts
      |
      v
Text Extraction
      |
      v
Contract Chunking
      |
      v
Sentence Embeddings
      |
      v
ChromaDB Vector Store
      |
      v
User Question
      |
      v
Semantic Retrieval
      |
      v
Relevant Contract Excerpts
      |
      v
RAG Context Construction
      |
      v
Groq LLM
      |
      v
Grounded Answer
      |
      v
Answer + Contract Sources
```


---


## Conclusion

LexiQuery demonstrates how Retrieval-Augmented Generation can be applied to legal contract analysis.

The project combines document preprocessing, semantic embeddings, vector search, Large Language Models, FastAPI, and React into a complete end-to-end AI application.

Instead of relying entirely on the general knowledge of an LLM, LexiQuery retrieves relevant information from an indexed legal contract collection and uses the retrieved excerpts to generate context-aware answers with source information.