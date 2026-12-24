from fastapi import FastAPI

from app.api.v1.media_jobs import router as media_jobs
from app.api.v1.health import router as health_router
from app.api.v1.event import router as event_router
from app.api.v1.documents import router as document_router

app = FastAPI(
    title="VisionOps"
)
app.include_router(health_router)
app.include_router(media_jobs)
app.include_router(event_router)
app.include_router(document_router)
@app.get("/")
async def root():
    return {"Hello": "World"}

