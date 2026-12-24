from fastapi import FastAPI

from app.api.v1.media_jobs import router as media_jobs
from app.api.v1.health import router as health_router

app = FastAPI(
    title="VisionOps"
)
app.include_router(health_router)
app.include_router(media_jobs)

@app.get("/")
async def root():
    return {"Hello": "World"}

