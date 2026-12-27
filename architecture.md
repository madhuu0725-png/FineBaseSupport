# FinBase RAG Architecture

```mermaid
flowchart TD
    A[Six FinBase PDF files] --> B[PyMuPDF extraction]
    B --> C[Cleaning and table normalization]
    C --> D[Document-aware chunking]
    D --> E[Sentence Transformer embeddings]
    E --> F[Persistent ChromaDB]

    G[Customer question] --> H[Conversation memory]
    H --> I[Standalone follow-up context]
    I --> J[Query embedding]
    F --> K[Top-K cosine retrieval]
    J --> K
    K --> L[Relevance threshold]
    L -->|Relevant| M[Grounded prompt]
    L -->|No relevant context| N[Insufficient-context response]
    M --> O[Gemini]
    O --> P[FastAPI /api/chat]
    K --> Q[Source metadata]
    Q --> P
    P --> R[React chat interface]
```
