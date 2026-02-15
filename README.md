# RAG HR Assistant

A Retrieval-Augmented Generation (RAG) powered HR assistant that allows employees to interact conversationally with company policy documents instead of manually reading long PDFs.

This project demonstrates practical implementation of:

- LLM-powered question answering
- Semantic search with vector databases
- Streaming responses
- Clean FastAPI backend architecture
- Chat-style frontend UI

## 🚀 Why This Project?

HR policy documents are often long, dense, and difficult to navigate.

Instead of scrolling through 30+ pages, users can:

- Upload a policy document
- Ask natural language questions
- Receive precise, context-aware answers in real time

The assistant retrieves relevant sections from the document and generates human-like responses grounded in the uploaded content.

## 🏗️ Architecture Overview

This system follows a modular RAG pipeline:

```
User Query
   ↓
Embedding Model (HuggingFace)
   ↓
Pinecone Vector Search
   ↓
Relevant Document Chunks
   ↓
LLM (Meta Llama)
   ↓
Conversational Response
```

### Core Components

- **FastAPI** — Backend API
- **Pinecone** — Vector database
- **HuggingFace Inference API** — LLM & embeddings
- **LangChain** — RAG orchestration
- **Custom Chat UI** — Dark theme conversational interface

## ✨ Features

- 📄 Upload any HR policy PDF
- 🔍 Automatic chunking & embedding
- 🧠 Semantic retrieval using vector search
- 💬 Conversational chat interface
- ⚡ Streaming token responses
- 🚫 Prevents querying before document upload
- 🧱 Clean modular backend structure

## 📂 Project Structure

```
backend/
│
├── app/
│   ├── routes/          # FastAPI routes
│   ├── services/        # RAG logic & ingestion
│   ├── static/          # Frontend (HTML, CSS, JS)
│   └── main.py          # FastAPI entrypoint
│
├── .env                 # API keys
└── requirements.txt
```

## 🧩 RAG Implementation Details

### 1. Document Processing

- PDF loaded using PyPDF
- Recursive text splitting
- Metadata preserved for traceability

### 2. Embeddings

- Generated via HuggingFace embedding model
- Stored in Pinecone index (1024 dimension)

### 3. Retrieval

- Top-k semantic similarity search
- Context passed into LLM via structured prompt

### 4. Response Generation

- LLM produces conversational responses
- Streaming enabled for real-time feel
- Guardrails prevent hallucinations

## 🔐 Environment Variables

Create a `.env` file:

```
PINECONE_API_KEY=your_key
PINECONE_INDEX_NAME=your_index
HUGGINGFACEHUB_API_TOKEN=your_token
```

## ▶️ Running Locally

```bash
uvicorn app.main:app --reload
```

Open: `http://127.0.0.1:8000`

Upload a PDF → Start chatting.

## 🎯 Engineering Decisions

- Chose hosted LLM & embeddings to reduce local compute dependency.
- Used vector overwrite strategy for simplicity in demo use-case.
- Designed backend to avoid unnecessary abstraction layers.
- Focused on user experience parity with modern chat interfaces.
- Implemented streaming to reduce perceived latency.

## 🧪 Example Use Case

**User:**
> How many casual leaves are allowed per year?

**Assistant:**
> You are entitled to 12 days of casual leave per academic year. If you're on probation, leave is calculated proportionally at one day per month.

## 📌 Future Improvements

- Conversation memory support
- Multi-document indexing with namespaces
- Source citation toggle
- Authentication layer
- Deployment with Docker

## 🧠 What This Project Demonstrates

- Practical understanding of Retrieval-Augmented Generation
- API-driven LLM integration
- Vector database usage in production-like flow
- Backend architecture clarity
- UX-conscious AI system design

## 📬 Contact

If you'd like to discuss architecture decisions or improvements, feel free to connect.
