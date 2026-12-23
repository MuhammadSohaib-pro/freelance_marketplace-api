from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.exceptions import AppException
from app.modules.auth.router import router as auth_router
from app.modules.users.router import router as user_router
from app.modules.jobs.router import router as job_router
from app.modules.proposals.router import router as proposal_router
from app.modules.reviews.router import router as review_router
from app.db import base  # noqa: F401
from app.core.config import Config

app = FastAPI(title=Config.PROJECT_NAME)

@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail}, headers=exc.headers)

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(job_router)
app.include_router(proposal_router)
app.include_router(review_router)