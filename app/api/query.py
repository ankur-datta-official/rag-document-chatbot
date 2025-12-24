import base64
import numpy as np
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from PIL import Image
import io

from app.core.embeddings import EmbeddingModel
from app.core.vector_store import FaissVectorStore
from app.core.llm import LocalLLM
from app.services.ocr import ocr_image

VECTOR_INDEX_PATH = "data/vector_store/index.faiss"

router = APIRouter(prefix="/query", tags=["Query"])

class QueryRequest(BaseModel):
    question: str
    image_base64: str | None = None
    top_k: int = 5

@router.post("/")
async def query_documents(payload: QueryRequest):
    try:
        question = payload.question

        # 1️⃣ OCR on image-based question (optional)
        if payload.image_base64:
            image_bytes = base64.b64decode(payload.image_base64)
            image = Image.open(io.BytesIO(image_bytes))
            image_path = "temp_query_image.png"
            image.save(image_path)

            ocr_text = ocr_image(image_path)
            question = f"{question}\n\nImage Content:\n{ocr_text}"

        # 2️⃣ Embed question
        embedder = EmbeddingModel()
        query_embedding = embedder.embed_query(question)

        # 3️⃣ Vector search
        vector_store = FaissVectorStore(
            dim=len(query_embedding),
            index_path=VECTOR_INDEX_PATH
        )

        results = vector_store.search(
            query_embedding=query_embedding,
            top_k=payload.top_k
        )

        if not results:
            return {
                "answer": "No relevant information found.",
                "sources": []
            }

        # 4️⃣ Build context
        context = "\n\n".join(
            [f"Source: {r.get('source')} | Chunk: {r.get('chunk_index')}" for r in results]
        )

        # 5️⃣ LLM Answer
        llm = LocalLLM()
        answer = llm.answer(question, context)

        return {
            "question": payload.question,
            "answer": answer,
            "sources": results
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
