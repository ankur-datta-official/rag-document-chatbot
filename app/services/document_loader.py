import os
import pdfplumber
import pandas as pd
import sqlite3
from docx import Document
from app.services.ocr import ocr_image, ocr_scanned_pdf


def load_document(file_path: str):
    """
    Load document and return list of dicts:
    [
        {
            "text": "...",
            "metadata": {...}
        }
    ]
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return _load_pdf(file_path)
    elif ext == ".docx":
        return _load_docx(file_path)
    elif ext == ".txt":
        return _load_txt(file_path)
    elif ext == ".csv":
        return _load_csv(file_path)
    elif ext == ".db":
        return _load_sqlite(file_path)
    elif ext in [".jpg", ".jpeg", ".png"]:
        text = ocr_image(file_path)
        return [{
        "text": text,
        "metadata": {
            "source": os.path.basename(file_path),
            "type": "image"
        }
        }]
    else:
        raise ValueError(f"Unsupported file type: {ext}")

# -------------------- Loaders --------------------

def _load_pdf(file_path):
    documents = []
    with pdfplumber.open(file_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                documents.append({
                    "text": text,
                    "metadata": {
                        "source": os.path.basename(file_path),
                        "page": i + 1,
                        "type": "pdf"
                    }
                })

    # Fallback to OCR if no text extracted
    if not documents:
        return ocr_scanned_pdf(file_path)

    return documents


def _load_docx(file_path):
    doc = Document(file_path)
    full_text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
    return [{
        "text": full_text,
        "metadata": {
            "source": os.path.basename(file_path),
            "type": "docx"
        }
    }]

def _load_txt(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    return [{
        "text": text,
        "metadata": {
            "source": os.path.basename(file_path),
            "type": "txt"
        }
    }]

def _load_csv(file_path):
    df = pd.read_csv(file_path)
    text = df.to_string(index=False)
    return [{
        "text": text,
        "metadata": {
            "source": os.path.basename(file_path),
            "type": "csv"
        }
    }]

def _load_sqlite(file_path):
    documents = []
    conn = sqlite3.connect(file_path)
    cursor = conn.cursor()

    tables = cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table';"
    ).fetchall()

    for table in tables:
        table_name = table[0]
        df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
        documents.append({
            "text": df.to_string(index=False),
            "metadata": {
                "source": os.path.basename(file_path),
                "table": table_name,
                "type": "sqlite"
            }
        })

    conn.close()
    return documents
