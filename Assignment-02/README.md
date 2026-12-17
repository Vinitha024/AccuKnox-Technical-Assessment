# Assignment 02 — Artificial intelligence and research

## Self-assessment

| Area | Rating | Self-assessment in the report |
|---|---|---|
| Large language models | B | Can implement applications with guidance. |
| Deep learning | C | Primarily theoretical understanding. |
| Artificial intelligence | B | Can develop applications with guidance. |
| Machine learning | B | Can work on model development and evaluation with guidance. |

The report defines A as coding independently, B as coding under supervision, and C as little or no practical understanding.

## LLM chatbot architecture

The report proposes a retrieval-augmented generation (RAG) assistant for approved enterprise security policies and procedures. Its described components are a user interface, backend API, orchestrator, embedding model, vector store, language model, response checks, and monitoring.

The ingestion path parses approved documents, splits them into chunks, creates embeddings, and stores them with source information. At query time, the system authenticates and validates the request, retrieves authorized passages, adds them to the question and relevant conversation context, generates a response, and validates source grounding.

The report discusses access filtering, prompt injection in retrieved text, uncertainty handling, privacy and evaluation criteria. Accuracy, groundedness, recall, latency and privacy are proposed evaluation measures. The report contains no measured evaluation results.

![Proposed RAG chatbot architecture](../Evidence/rag-chatbot-architecture.png)

## Vector database research

The report explains embeddings and similarity search, including cosine similarity, Euclidean distance, exact nearest-neighbor search, approximate nearest-neighbor search and HNSW.

It compares ChromaDB, Qdrant, Pinecone, Milvus, Weaviate and pgvector for the described use cases. For the hypothetical moderate workload and preference for a local relational deployment, it selects PostgreSQL with pgvector. It notes HNSW and IVFFlat trade-offs and recommends workload benchmarking before selecting an index. No performance measurements are claimed.

![Proposed pgvector indexing and retrieval architecture](../Evidence/pgvector-retrieval-architecture.png)

## Full report

[Open the supplied assessment report](../Evidence/final-assessment-report.docx).
