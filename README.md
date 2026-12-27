# FinBase AI Customer Support Assistant

## Project Overview

FinBase is a grounded retrieval-augmented generation application for customer support across Fixed Deposits, UPI/payments, Credit Cards, Savings Accounts, Personal Loans, and KYC/security. It uses FastAPI, PyMuPDF, Sentence Transformers, ChromaDB, Gemini, and React.

## Current Status

The implementation scaffold is complete, but measured RAG results are blocked on the six real source PDFs:

- `backend/data/sample_1.pdf`
- `backend/data/sample_2.pdf`
- `backend/data/sample_3.pdf`
- `backend/data/sample_4.pdf`
- `backend/data/sample_5.pdf`
- `backend/data/sample_6.pdf`

The guide PDF is assignment/reference material. It is not the six FinBase knowledge-base datasets.

## Features

- PDF extraction with filename, page, category, and section metadata
- Text cleaning and 700-character section-aware chunking
- Local `all-MiniLM-L6-v2` embeddings
- Persistent ChromaDB vector storage
- Relevance-thresholded retrieval
- Gemini grounded-answer generation
- Abstention for unsupported questions
- Backend-constructed PDF/page/section citations
- Session-based follow-up conversation memory
- Responsive React chat interface
- Retrieval evaluation metrics and Pytest coverage

## Architecture

```mermaid
flowchart LR
    PDFs[Six FinBase PDFs] --> Load[PDF Loading]
    Load --> Clean[Preprocessing]
    Clean --> Chunk[Section-Aware Chunking]
    Chunk --> Embed[all-MiniLM-L6-v2]
    Embed --> Chroma[Persistent ChromaDB]

    Question[Customer Question] --> QEmbed[Query Embedding]
    QEmbed --> Retrieve[Similarity Search]
    Chroma --> Retrieve
    Retrieve --> Context[Relevant Chunks]
    Context --> Prompt[Grounded Prompt]
    Prompt --> LLM[Gemini]
    LLM --> API[FastAPI]
    API --> UI[React Interface]
    History[Conversation Memory] --> Prompt
```

The ingestion flow runs at startup for missing or changed PDFs. It does not re-create embeddings for every customer question.

## Dataset Description

The repository includes six generated demonstration PDFs for local testing. They are synthetic
policy examples, not real FinBase or financial-institution documents, and should be replaced
with authoritative source PDFs before production use. Regenerate them with:

```powershell
cd backend
python generate_demo_pdfs.py
```

Place the six supplied datasets in `backend/data/` before startup. The loader maps them to the following categories:

| File | Category |
|---|---|
| sample_1.pdf | Fixed Deposits and Wealth |
| sample_2.pdf | Payments, UPI, and Refund Settlement |
| sample_3.pdf | Credit Cards |
| sample_4.pdf | Savings Accounts and Banking |
| sample_5.pdf | Personal Loans |
| sample_6.pdf | KYC and Security |

## Retrieval Strategy

- Initial chunk size: 700 characters
- Chunk overlap: 100 characters
- Initial Top-K: 4
- Embedding model: `all-MiniLM-L6-v2`
- Vector store: ChromaDB cosine similarity
- Minimum relevance: `0.42`
- Citation data comes only from retrieved metadata

Thresholds and chunk settings should be measured again after real PDF indexing; they must not be reported as achieved until evaluation runs.

## Environment Variables

Copy `backend/.env.example` to `backend/.env` and set:

| Variable | Purpose |
|---|---|
| `LLM_API_KEY` | Gemini API key |
| `LLM_MODEL` | Gemini model name |
| `LLM_PROVIDER` | Provider identifier |
| `EMBEDDING_MODEL` | Sentence Transformer model |
| `VECTOR_DB_PATH` | ChromaDB persistence directory |
| `CHROMA_COLLECTION` | Chroma collection name |
| `FRONTEND_URL` | Deployed React origin |

Never commit `.env` or API keys.

## Install and Run

### Backend

```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

API documentation: `http://127.0.0.1:8000/docs`

### Frontend

```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```

Frontend: `http://localhost:5173`

## API

### `POST /api/chat`

Request:

```json
{
  "question": "What is the UPI daily limit?",
  "conversation_id": "session_001"
}
```

Response:

```json
{
  "answer": "Grounded answer text",
  "sources": [
    {
      "document": "sample_2.pdf",
      "section": "UPI Limits",
      "page": 1
    }
  ],
  "grounded": true,
  "relevance_score": 0.81
}
```

## Evaluation

Run backend tests:

```powershell
cd backend
pytest -q ../tests
```

Run retrieval metrics after placing the PDFs:

```powershell
cd backend
python -m app.evaluation.evaluate
```

The evaluation includes Precision@K, Recall@K, and MRR. Answer correctness, groundedness, citation accuracy, and hallucination rate require manual or evaluator review against the real PDFs.

## Hallucination Safeguards

- Retrieval relevance threshold
- Context-only Gemini prompt
- Explicit insufficient-context response
- Citations constructed from retrieved metadata
- Numerical values preserved through PDF extraction and prompting
- Prompt-injection instruction that documents and questions are data

## Deployment

The public deployment is not created in this workspace yet because no public deployment account or URL was supplied. For deployment:

1. Configure a persistent volume for `backend/vector_store`.
2. Set the Gemini and frontend environment variables.
3. Deploy the FastAPI service with `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
4. Build and deploy React with `VITE_API_URL` set to the public backend URL.
5. Test every PDF category and an unsupported question from the public URL.

## Limitations

- Actual policy accuracy cannot be verified until the six source PDFs are supplied.
- Gemini answer generation requires a valid API key.
- In-memory conversation history is not persistent across restarts.
- Table extraction and repeated clauses require visual verification against each source PDF.

## Submission Deliverables

The final submission requires:

1. Public GitHub repository URL
2. Public deployed application URL
3. Public five-minute explanation video URL

