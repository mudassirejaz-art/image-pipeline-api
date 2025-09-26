# app/routes/images.py
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
from pathlib import Path
import uuid
import shutil
import os

from app.db import get_session
from app.models import Image, Job, JobStatus

# Storage folders
STORAGE_ROOT = Path("storage")
ORIGINALS = STORAGE_ROOT / "originals"
ORIGINALS.mkdir(parents=True, exist_ok=True)

router = APIRouter(prefix="/images", tags=["images"])

@router.post("/upload", response_model=dict)
async def upload_image(
    file: UploadFile = File(...),
    session: AsyncSession = Depends(get_session)
):
    # --- Validate file type ---
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=415, detail="Unsupported file type")

    try:
        # --- Save original image ---
        ext = "." + (file.filename.split(".")[-1].lower() if "." in file.filename else "jpg")
        filename = f"{uuid.uuid4().hex}{ext}"
        file_path = ORIGINALS / filename

        # Save file to disk safely
        with open(file_path, "wb") as f:
            shutil.copyfileobj(file.file, f)

        # --- Insert into images table ---
        img = Image(
            original_filename=file.filename,
            stored_original=str(file_path),
            created_at=datetime.utcnow()
        )
        session.add(img)
        await session.flush()  # get image id

        # --- Create a queued job ---
        job = Job(
            image_id=img.id,
            status=JobStatus.queued,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        session.add(job)
        await session.commit()
        await session.refresh(job)

        return {
            "image_id": img.id,
            "job_id": job.id,
            "job_status": job.status.value
        }

    except Exception as e:
        await session.rollback()
        # Cleanup partial file if saved
        if file_path.exists():
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")
