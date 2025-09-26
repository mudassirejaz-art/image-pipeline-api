from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db import get_session
from app.models import Job, JobStatus

router = APIRouter(prefix="/jobs", tags=["jobs"])

@router.get("/{job_id}")
async def get_job(job_id: int, session: AsyncSession = Depends(get_session)):
    job = await session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return {
        "id": job.id,
        "image_id": job.image_id,
        "status": job.status.value,
        "progress": job.progress,
        "error": job.error
    }

@router.get("/")
async def list_jobs(status: JobStatus = None, session: AsyncSession = Depends(get_session)):
    query = select(Job)
    if status:
        query = query.where(Job.status == status)
    res = await session.execute(query)
    jobs = res.scalars().all()
    return [
        {"id": j.id, "image_id": j.image_id, "status": j.status.value, "progress": j.progress, "error": j.error}
        for j in jobs
    ]
