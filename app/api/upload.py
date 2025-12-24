import os
import uuid
import numpy as np
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_loader import load_document
from app.services.chunker import chunk_text
from app.core.embeddings import EmbeddingModel
from app.core.vector_store import FaissVectorStore

UPLOAD_DIR = "data/uploads"
VECTOR_INDEX_PATH = "data/vector_store/index.faiss"

os.makedirs(UPLOAD_DIR, exist_ok=True)

router = APIRouter(prefix="/upload", tags=["Upload"])

@router.post("/")
async def upload_file(file: UploadFile = File(...)):
    try:
        # Generate unique file ID
        file_id = f"{uuid.uuid4()}_{file.filename}"
        file_path = os.path.join(UPLOAD_DIR, file_id)

        # Save file to disk (Windows-safe)
        with open(file_path, "wb") as f:
            f.write(await file.read())

        # Load & process document
        documents = load_document(file_path)
        chunks = chunk_text(documents)

        if not chunks:
            raise HTTPException(status_code=400, detail="No text extracted from document")

        texts = [chunk["text"] for chunk in chunks]
        metadatas = [chunk["metadata"] for chunk in chunks]

        # Add file_id to metadata
        for meta in metadatas:
            meta["file_id"] = file_id

        # Embeddings
        embedder = EmbeddingModel()
        embeddings = embedder.embed_texts(texts)
        embeddings = np.array(embeddings).astype("float32")

        # Vector store
        vector_store = FaissVectorStore(
            dim=embeddings.shape[1],
            index_path=VECTOR_INDEX_PATH
        )
        vector_store.add(embeddings, metadatas)

        return {
            "status": "success",
            "file_id": file_id,
            "chunks_indexed": len(chunks)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
