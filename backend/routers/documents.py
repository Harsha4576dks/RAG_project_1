import os
import logging

from fastapi import APIRouter, UploadFile, File, HTTPException

from ingestion import ingest_pdf

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

logger = logging.getLogger(__name__)

UPLOAD_FOLDER = "documents"

MAX_FILE_SIZE = 10 * 1024 * 1024

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required" )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    content = await file.read(MAX_FILE_SIZE + 1)
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="PDF must not exceed 10 MB")

    if not content.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="Invalid PDF file")

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    safe_filename = os.path.basename(file.filename)

    file_path = os.path.join(UPLOAD_FOLDER, safe_filename)

    try:

        with open(file_path, "wb") as pdf_file:
            pdf_file.write(content)

        result = ingest_pdf(file_path)

        return {
            "status": "success",
            "message": "PDF uploaded and indexed successfully",
            "details": result
        }

    except ValueError as error:

        logger.warning("PDF ingestion validation failed")

        raise HTTPException(status_code=422, detail=str(error))

    except Exception:

        logger.exception("PDF ingestion failed")

        raise HTTPException(status_code=500, detail="Unable to process uploaded PDF")

    finally:

        await file.close()