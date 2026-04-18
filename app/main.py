from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse
from app.api import extract
from app.config import get_settings
from app.utils.logging import setup_logging
import time

settings = get_settings()
setup_logging(settings.DEBUG)

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    docs_url="/docs" if settings.DEBUG else None,
)

# 中间件
app.add_middleware(GZipMiddleware, minimum_size=1000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if settings.DEBUG else [],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 路由
app.include_router(extract.router, prefix="/api/v1", tags=["extract"])

@app.get("/health")
def health():
    return {"status": "ok", "timestamp": time.time()}

@app.get("/ready")
def ready():
    try:
        import pymupdf4llm
        return {"status": "ready"}
    except ImportError:
        return JSONResponse({"status": "not ready"}, status_code=503)