from pathlib import Path
import os
import uuid
import logging

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_loader import extract_text_from_pdf
from app.services.text_splitter import  split_text
from app.services.embedding import generate_embeddings
from app.services.vector_store import store_embeddings

from app.services.vector_store import list_stored_documents
from app.services.vector_store import delete_document
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = os.getenv("UPLOAD_DIR","data/uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)


MAX_FILE_SIZE = 20*1024*1024

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(400,"Filename is required")

    filename = Path(file.filename).name

    if Path(filename).suffix.lower() != ".pdf":
        raise HTTPException(400,"only PDf files are supported")


    content = await file.read()

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(413,"File size exceeded 20 MB")


    if not content:
        raise HTTPException(400, "Upload file is empty")

    file_path = Path(UPLOAD_DIR) / f"{uuid.uuid4()}.pdf"
    file_path.write_bytes(content)

    try:
        # Step 1: Extract PDF text
        extracted_text = extract_text_from_pdf(str(file_path))

        if not extracted_text.strip():
            raise HTTPException(
                422,
                "No readable text found in the PDF"
            )

        # Step 2: Split text into chunks
        chunks = split_text(extracted_text)

        # Step 3: Generate embeddings
        embeddings = generate_embeddings(chunks)

        # Step 4: Store in ChromaDB
        result = store_embeddings(
            chunks,
            embeddings,
            filename
        )

        return {
            "message": "Document uploaded successfully",
            "filename": filename,
            "extracted_characters": len(extracted_text),
            **result
        }

    except HTTPException:
        raise

    except Exception as exc:
        logger.exception("PDF ingestion failed")

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(exc)}"
        ) from exc

    finally:
        await file.close()


@router.get("/list")
def list_documents():
    documents = list_stored_documents()

    return {
        "total_documents": len(documents),
        "documents": documents
    }

@router.delete("/{filename}")
def remove_document(filename: str):
    try:
        result= delete_document(filename)
        return result

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Unable to delete document"
        ) from exc