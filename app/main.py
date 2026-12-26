import time
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.core.exceptions import AppException
from app.core.logging import logger
from app.modules.auth.router import router as auth_router
from app.modules.users.router import router as user_router
from app.modules.jobs.router import router as job_router
from app.modules.proposals.router import router as proposal_router
from app.modules.reviews.router import router as review_router
from app.db import base  # noqa: F401
from app.core.config import Config

app = FastAPI(title=Config.PROJECT_NAME)

# CORS: allows a browser-based frontend (Flutter web, React, etc.) to call this API.
# "*" is fine for local development; replace with your real frontend origin(s) in production.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration_ms = (time.perf_counter() - start) * 1000
    logger.info(
        f"{request.method} {request.url.path} -> {response.status_code} ({duration_ms:.1f}ms)"
    )
    return response


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail}, headers=exc.headers)


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    # Log the real error server-side (with traceback) but never leak internals to the client.
    logger.exception(f"Unhandled error on {request.method} {request.url.path}")
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})


@app.get("/health")
def health_check():
    return {"status": "ok"}

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(job_router)
app.include_router(proposal_router)
app.include_router(review_router)