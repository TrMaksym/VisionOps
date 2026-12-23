from fastapi import FastAPI

app = FastAPI(
    title="VisionOps"
)

@app.get("/")
async def get_docs():
    return {"Hello": "World"}