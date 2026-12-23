from fastapi import FastAPI
from app.api.v1.health import router as health_router

app = FastAPI(
    title="VisionOps"
)
app.include_router(health_router)

@app.get("/")
async def get_docs():
    return {"Hello": "World"}

