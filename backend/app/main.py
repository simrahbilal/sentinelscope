from fastapi import FastAPI, HTTPException

from app.db import check_db

app = FastAPI(title="SentinelScope API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok", "service": "sentinelscope-api"}


@app.get("/health/db")
def health_db():
    if not check_db():
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"database": "connected"}