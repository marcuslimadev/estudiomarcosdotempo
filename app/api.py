from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.schemas import JobCreate, JobRead
from app.services.jobs import enqueue

router = APIRouter()
Session = Annotated[AsyncSession, Depends(get_session)]


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/health/database")
async def database_health(session: Session) -> dict[str, str]:
    await session.execute(text("SELECT 1"))
    return {"status": "ok", "database": "mysql"}


@router.post("/api/jobs", response_model=JobRead, status_code=status.HTTP_202_ACCEPTED)
async def create_job(data: JobCreate, session: Session) -> JobRead:
    job = await enqueue(session, data)
    return JobRead.model_validate(job)
