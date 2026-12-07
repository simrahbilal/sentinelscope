from fastapi import FastAPI

app = FastAPI(title="SentinelScope API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok", "service": "sentinelscope-api"}