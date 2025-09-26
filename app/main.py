from fastapi import FastAPI
import asyncio
from app.db import init_db
from app.routes import images as images_routes
from app.routes import jobs as jobs_routes
from app.working_loop import worker_loop  # <- final working worker loop

app = FastAPI(title="Image Pipeline API", version="0.2.0")

# Include routers
app.include_router(images_routes.router)
app.include_router(jobs_routes.router)

# Startup event
@app.on_event("startup")
async def on_startup():
    await init_db()
    # Start background worker
    asyncio.create_task(worker_loop())


@app.get("/health")
async def health():
    return {"status": "ok"}
