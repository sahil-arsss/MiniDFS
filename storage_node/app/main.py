import os
from fastapi import FastAPI
from app.config import settings


app = FastAPI(title=settings.PROJECT_NAME)


@app.on_event("startup")
async def startup_event():
    os.makedirs(settings.STORAGE_DIR, exist_ok=True)
    print(f"Storage directory ready: {settings.STORAGE_DIR}")


@app.get("/")
async def root():
    return {
        "message": "Welcome to MiniDFS Storage Node",
        "node_id": settings.NODE_ID
    }


@app.get("/health")
async def health_check():
    return {
        "status": "UP",
        "service": "storage-node",
        "node_id": settings.NODE_ID,
        "storage_dir": settings.STORAGE_DIR
    }