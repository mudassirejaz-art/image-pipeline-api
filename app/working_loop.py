import asyncio
from sqlalchemy import select
from app.db import async_session
from app.models import Job, JobStatus, Image
from app.processing import process_image

async def worker_loop():
    while True:
        try:
            async with async_session() as session:
                # pick first queued job
                result = await session.execute(
                    select(Job).where(Job.status == JobStatus.queued)
                )
                job = result.scalars().first()

                if job:
                    job.status = JobStatus.processing
                    await session.commit()
                    await session.refresh(job)

                    try:
                        # 🔥 FIX: fetch Image object for this job
                        image = await session.get(Image, job.image_id)
                        if not image:
                            raise Exception(f"Image {job.image_id} not found")

                        # process the image
                        await process_image(image)

                        job.status = JobStatus.done
                        job.error = None
                    except Exception as e:
                        job.status = JobStatus.failed
                        job.error = str(e)

                    await session.commit()
        except Exception as loop_err:
            print("Worker loop error:", loop_err)

        await asyncio.sleep(2)
        # Sleep before checking for new jobs again