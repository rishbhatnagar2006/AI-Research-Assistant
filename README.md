# AI Research Assistant

An intelligent document understanding and question-answering system built using Advanced Retrieval-Augmented Generation (RAG), Hybrid Search, Agent Routing, and Persistent Memory.

The application enables users to upload multiple PDF documents and interact with them through natural language queries, summarization, comparison, and analytical reasoning capabilities.

---

## Overview

AI Research Assistant combines semantic retrieval, lexical retrieval, reranking, and conversational memory to provide highly relevant and context-aware responses from uploaded documents.

The system integrates modern retrieval techniques including FAISS vector search, BM25 keyword retrieval, CrossEncoder reranking, query rewriting, and agent-based decision making to improve answer quality and retrieval accuracy.

---

## Key Features

### Document Intelligence
- Multi-document PDF ingestion
- Automated text extraction
- Intelligent chunking with overlap preservation
- Metadata-aware retrieval

### Advanced Retrieval
- Dense semantic retrieval using Sentence Transformers
- Sparse retrieval using BM25
- Hybrid retrieval pipeline
- CrossEncoder reranking for result refinement
- Query rewriting for improved search quality

### Agentic Capabilities
- Dynamic query routing
- Tool selection based on query intent
- Automatic switching between:
  - Retrieval pipeline
  - Calculator tool
  - General LLM response generation

### Conversational Memory
- Persistent user memory storage
- Conversation history management
- Document interaction tracking
- Query history preservation

### Question Answering
- Context-aware responses
- Multi-document reasoning
- Summarization
- Comparative analysis
- Source attribution with document and page references

---

## System Architecture

```text
User Query
    │
    ▼
Agent Decision Layer
    │
    ├── Calculator Tool
    │
    ├── General LLM Response
    │
    └── Retrieval Pipeline
            │
            ▼
      Query Rewriting
            │
            ▼
Hybrid Retrieval
(FAISS + BM25)
            │
            ▼
CrossEncoder Reranking
            │
            ▼
Context Construction
            │
            ▼
Large Language Model
            │
            ▼
Final Response
```

---

## Advanced RAG Components

The system incorporates multiple advanced retrieval techniques:

- Hybrid Retrieval
- Dense Semantic Search
- Sparse Keyword Search
- Query Rewriting
- CrossEncoder Reranking
- Metadata Filtering
- Context Construction
- Conversational Context Injection
- Persistent Memory

---

## Technology Stack

### Frontend
- Streamlit

### Backend
- Python

### Embedding Model
- all-MiniLM-L6-v2

### Reranking Model
- cross-encoder/ms-marco-MiniLM-L-6-v2

### Vector Database
- FAISS

### Sparse Retrieval Engine
- BM25

### Language Model
- LLM API Integration

### Memory Layer
- JSON-based persistent storage

---

## Project Structure

```text
AI-Research-Assistant
│
├── app.py
│
├── data/
│
├── memory/
│   ├── memory.py
│   └── user_memory.json
│
├── utils/
│   ├── pdf_reader.py
│   ├── chunker.py
│   ├── llm.py
│   ├── query_rewriter.py
│   ├── agent.py
│   └── calculator.py
│
├── vector_store/
│   └── vector_db.py
│
├── requirements.txt
│
└── README.md
```

---

## Retrieval Pipeline

1. Document ingestion
2. Text extraction
3. Intelligent chunking
4. Embedding generation
5. Vector indexing using FAISS
6. BM25 index construction
7. Query rewriting
8. Hybrid retrieval
9. CrossEncoder reranking
10. Context construction
11. Response generation

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to project directory:

```bash
cd AI-Research-Assistant
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run app.py
```

---

## Example Use Cases

- Research document analysis
- Academic assistance
- Enterprise knowledge retrieval
- Technical documentation search
- Report summarization
- Cross-document comparison
- Knowledge management systems

---

## Future Enhancements

- Multi-query retrieval
- Reciprocal Rank Fusion (RRF)
- Context compression
- Citation generation
- Web search integration
- Multimodal document support
- Knowledge graph integration
- Autonomous multi-agent workflows

---

## Author

**Rishabh Bhatnagar**  
B.Tech Information Technology  
Manipal University Jaipur

---

## License

This project is intended for educational, research, and demonstration purposes.