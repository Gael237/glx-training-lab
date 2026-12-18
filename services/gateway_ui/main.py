import os
from fastapi import FastAPI
from shared.database import check_db_connection

app = FastAPI(title="GLX Training Lab - Gateway UI", version="0.1.0")

@app.get("/health")
async def health():
    db_ok = await check_db_connection()
    return {
        "status": "ok" if db_ok else "degraded",
        "service": "gateway-ui",
        "app_name": os.getenv("APP_NAME", "GLX Training Lab"),
        "database": db_ok,
    }