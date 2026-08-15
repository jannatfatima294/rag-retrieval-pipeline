# RAG Retrieval Pipeline

A modular Retrieval-Augmented Generation (RAG) retrieval pipeline built in Python. This project focuses on the **retrieval stage** of RAG and does not include LLM-based answer generation.

---

## Project Overview

This project implements the complete retrieval pipeline:

Documents
↓
Text Extraction
↓
Chunking
↓
Embeddings
↓
Vector Database
↓
Query Embedding
↓
Similarity Search
↓
Top-K Relevant Chunks

The system retrieves semantically relevant document chunks along with their metadata without using an LLM.

---

## Features

- Multi-document knowledge base
- PDF document ingestion
- Metadata preservation
- Recursive chunking
- Local embedding generation using BAAI/bge-small-en-v1.5
- Persistent ChromaDB vector database
- Semantic similarity search
- Retrieval evaluation
- Modular project structure

---

## Technologies Used

- Python
- PyMuPDF
- Sentence Transformers
- BAAI/bge-small-en-v1.5
- ChromaDB
- LangChain Text Splitters

---

## Project Structure

```text
rag-retrieval/

├── data/
│   ├── documents/
│   └── chroma_db/
│
├── src/
│   ├── config.py
│   ├── ingestion.py
│   ├── chunker.py
│   ├── embedder.py
│   ├── vector_store.py
│   ├── build_database.py
│   ├── evaluator.py
│   └── main.py
│
├── README.md
├── requirements.txt
└── test_queries.json
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Build the Vector Database

```bash
python src/build_database.py
```

---

## Run Retrieval

```bash
python src/main.py
```

Example:

Question:

How many vacation days do employees get?

Retrieved:

- LeavePolicy.pdf
- Page 1
- Similarity Score
- Relevant Chunk

---

## Evaluate Retrieval

```bash
python src/evaluator.py
```

Example Results

Top-1 Accuracy: 100%

Top-3 Accuracy: 100%

---

## Design Decisions

### Why Recursive Chunking?

Recursive chunking preserves document structure by splitting paragraphs before sentences and words, producing more meaningful chunks.

### Why BGE?

The BAAI/bge-small-en-v1.5 embedding model was selected because it is open-source, lightweight, optimized for retrieval tasks, and runs locally without requiring API calls.

### Why ChromaDB?

ChromaDB provides persistent vector storage, metadata support, and efficient semantic similarity search, making it well suited for small and medium-sized RAG applications.

---

## Future Improvements

- Hybrid Search (BM25 + Embeddings)
- Metadata Filtering
- Reranking
- LLM-based Answer Generation
- Web Interface
- Docker Deployment

---

## Author

Jannat Fatima
BS Artificial Intelligence
