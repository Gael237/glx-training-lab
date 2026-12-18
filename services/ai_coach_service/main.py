from fastapi import FastAPI
from shared.database import check_db_connection

app = FastAPI(title="GLX Training Lab — AI Coach Service", version="0.1.0")


@app.get("/health")
async def health():
    db_ok = await check_db_connection()
    return {
        "status": "ok" if db_ok else "degraded",
        "service": "ai-coach-service",
        "database": db_ok,
    }
