from fastapi import FastAPI
from app.config import settings
from app.database import connect_to_mongo, close_mongo_connection, get_database


app = FastAPI(title=settings.PROJECT_NAME)


@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()


@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()


@app.get("/")
async def root():
    return {
        "message": "Welcome to MiniDFS Master Server",
        "role": "metadata-manager"
    } 


@app.get("/health")
async def health_check():
    db = get_database()

    await db.command("ping")

    return {
        "status": "UP",
        "service": "master",
        "database": "connected"
    }