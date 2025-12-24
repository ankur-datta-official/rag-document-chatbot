# RAG Document Chatbot API

A **Retrieval-Augmented Generation (RAG)** based backend application built with **FastAPI and Python**. The system can ingest multiple document formats (PDF, DOCX, TXT, CSV, images, scanned PDFs, SQLite DB), extract and preprocess content (including OCR), store embeddings in a **FAISS vector database**, and answer user queries using semantic search and an LLM.

This project was developed as part of the **Software Developer (AI Agent & Data Engineering – Python)** assignment for **Excel Technologies Ltd.**

---

## 🚀 Features

- Upload and process documents via REST API
- Supported file types:
  - PDF (text-based & scanned)
  - DOCX
  - TXT
  - CSV
  - SQLite (.db)
  - Images (.jpg, .png) using OCR
- Automatic text chunking with overlap
- Semantic embeddings using **SentenceTransformers**
- Vector storage and similarity search using **FAISS**
- Question answering using a local HuggingFace LLM
- Optional image-based questions (OCR from base64 image)
- Interactive API documentation via Swagger

---

## 🏗️ Project Architecture

```
rag-doc-chatbot/
│
├── app/
│   ├── main.py                # FastAPI entry point
│   ├── api/
│   │   ├── upload.py          # /upload endpoint
│   │   └── query.py           # /query endpoint
│   ├── core/
│   │   ├── config.py          # App configuration
│   │   ├── embeddings.py      # Embedding model
│   │   ├── vector_store.py    # FAISS vector store
│   │   └── llm.py             # LLM interaction
│   ├── services/
│   │   ├── document_loader.py # Document parsing
│   │   ├── ocr.py             # OCR utilities
│   │   └── chunker.py         # Text chunking logic
│   └── models/
│       └── schemas.py         # (Optional) Pydantic schemas
│
├── data/
│   ├── uploads/               # Uploaded files
│   └── vector_store/          # FAISS index & metadata
│
├── sample_files/              # Sample test documents
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚙️ Environment Setup (Windows + VS Code)

### 1️⃣ Prerequisites

- Python **3.9+**
- VS Code (recommended)
- Git
- Tesseract OCR (for image & scanned PDF support)

Install Tesseract (Windows):
- Download from: https://github.com/UB-Mannheim/tesseract/wiki
- Install to default path:
  ```
  C:\Program Files\Tesseract-OCR\
  ```
- Ensure it is added to your system PATH

Verify:
```powershell
tesseract --version
```

---

### 2️⃣ Create Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Select interpreter in VS Code:
```
Python: Select Interpreter → venv
```

---

### 3️⃣ Install Dependencies

```powershell
pip install -r requirements.txt
```

If FAISS installation fails:
```powershell
pip install faiss-cpu --only-binary=:all:
```

---

## ▶️ Run the Application

From the project root:

```powershell
uvicorn app.main:app --reload
```

Open in browser:
- Health check: http://127.0.0.1:8000/
- Swagger UI: http://127.0.0.1:8000/docs

---

## 📤 API Usage

### 1️⃣ Upload Document

**Endpoint:**
```
POST /upload/
```

**Description:**
Uploads a document, extracts content, chunks text, generates embeddings, and stores them in FAISS.

**Request (multipart/form-data):**
- file: PDF / DOCX / TXT / CSV / DB / JPG / PNG

**Response:**
```json
{
  "status": "success",
  "file_id": "uuid_filename.pdf",
  "chunks_indexed": 6
}
```

---

### 2️⃣ Query Documents

**Endpoint:**
```
POST /query/
```

**Request Body (JSON):**
```json
{
  "question": "What does the document say about payment terms?",
  "image_base64": null,
  "top_k": 5
}
```

**Response:**
```json
{
  "question": "What does the document say about payment terms?",
  "answer": "Payment must be made within 30 days.",
  "sources": [
    {
      "source": "invoice.pdf",
      "type": "pdf",
      "page": 2,
      "chunk_index": 0,
      "file_id": "uuid_invoice.pdf"
    }
  ]
}
```

---

### 3️⃣ Image-Based Question (Optional)

- Convert image to base64
- Send it in `image_base64` field
- OCR text is appended to the question automatically

---

## 🧠 RAG Workflow

1. Upload document via `/upload`
2. Extract text (OCR if needed)
3. Chunk text with overlap
4. Generate embeddings
5. Store vectors in FAISS
6. Query using semantic search
7. Build context
8. Generate final answer via LLM

---

## 📦 Sample `.env.example`

```env
# (Optional – for future extensions)
APP_NAME=RAG Document Chatbot API
DEBUG=True
```

---

## 🧪 Sample Files

Sample documents can be placed in the `sample_files/` directory for testing different formats.

---

## 🧩 Technologies Used

- Python
- FastAPI
- SentenceTransformers
- FAISS (CPU)
- HuggingFace Transformers
- PyMuPDF, pdfplumber
- pytesseract, Pillow
- Pandas, SQLite3

---

## 🐳 How to Use Docker

1️⃣ Build Docker Image
From project root:
docker build -t rag-doc-chatbot .

2️⃣ Run Container
docker run -p 8000:8000 rag-doc-chatbot

3️⃣ Access API
Swagger UI: http://localhost:8000/docs
Health: http://localhost:8000/

⚠️ Important Notes (Windows Users)
Docker Desktop must be installed and running
Use Linux containers (default)
No GPU required
FAISS runs on CPU inside container

---

## 📌 Notes for Reviewers

- This project focuses on **clarity, modularity, and production readiness**
- All components are CPU-friendly and Windows-compatible
- The system is fully extensible for OpenAI / multimodal LLMs if required

---

## 👤 Author

**Ankur Datta**  
Software Developer (AI / Data Engineering – Python)

---


