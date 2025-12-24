import pytesseract
from PIL import Image
import fitz  # PyMuPDF
import os

# Explicit Windows path safety (optional but recommended)
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

def ocr_image(image_path: str) -> str:
    """
    Perform OCR on image files (.jpg, .png)
    """
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text.strip()

def ocr_scanned_pdf(pdf_path: str):
    """
    OCR for scanned PDFs (image-based PDFs)
    """
    documents = []
    pdf = fitz.open(pdf_path)

    for page_index in range(len(pdf)):
        page = pdf[page_index]
        pix = page.get_pixmap(dpi=300)
        image_path = f"{pdf_path}_page_{page_index}.png"
        pix.save(image_path)

        text = pytesseract.image_to_string(Image.open(image_path))

        if text.strip():
            documents.append({
                "text": text.strip(),
                "metadata": {
                    "source": os.path.basename(pdf_path),
                    "page": page_index + 1,
                    "type": "scanned_pdf"
                }
            })

        os.remove(image_path)

    return documents
