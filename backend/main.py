
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import fitz
import cv2
import uuid

from backend.database import create_table, save_receipt, get_all_receipts
from extraction.ocr_engine import (
    extract_text_from_image,
    extract_tax_text_from_image
)
from extraction.image_processing import preprocess_image
from extraction.parser import parse_receipt_text

app = FastAPI(title="Receipt Extraction API")

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".pdf"}


@app.on_event("startup")
def startup():
    create_table()


@app.get("/")
def home():
    return {"message": "Receipt Extraction API is running"}


@app.post("/upload")
async def upload_receipt(file: UploadFile = File(...)):
    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PNG, JPG, JPEG and PDF files are supported."
        )

    filename = f"{uuid.uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / filename

    content = await file.read()
    file_path.write_bytes(content)

    try:
        image_paths = []

        if extension == ".pdf":
            pdf = fitz.open(str(file_path))

            for page_number, page in enumerate(pdf):
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
                page_path = UPLOAD_DIR / f"{filename}_{page_number}.png"
                pix.save(str(page_path))
                image_paths.append(page_path)

            pdf.close()
        else:
            image_paths.append(file_path)

        extracted_text = []
        tax_extracted_text = []

        for image_path in image_paths:
            text = extract_text_from_image(str(image_path))
            extracted_text.append(text)

            tax_text = extract_tax_text_from_image(str(image_path))
            tax_extracted_text.append(tax_text)

        full_text = "\n".join(extracted_text)
        tax_full_text = "\n".join(tax_extracted_text)

        receipt_data = parse_receipt_text(full_text, tax_full_text)

        save_receipt(filename, receipt_data)

        return {
            "message": "Receipt processed successfully",
            "filename": filename,
            "extracted_data": receipt_data,
            "raw_text": full_text,
            "tax_raw_text": tax_full_text
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/receipts")
def list_receipts():
    return get_all_receipts()
