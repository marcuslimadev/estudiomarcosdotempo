from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Job, JobStatus
from app.schemas import JobCreate


async def enqueue(session: AsyncSession, data: JobCreate) -> Job:
    job = Job(kind=data.kind, payload=data.payload, priority=data.priority)
    session.add(job)
    await session.commit()
    await session.refresh(job)
    return job


async def claim_next(session: AsyncSession, worker_id: str) -> Job | None:
    statement = (
        select(Job)
        .where(Job.status == JobStatus.QUEUED)
        .order_by(Job.priority.desc(), Job.created_at.asc())
        .limit(1)
        .with_for_update(skip_locked=True)
    )
    async with session.begin():
        job = await session.scalar(statement)
        if job is None:
            return None
        job.status = JobStatus.PREPARING
        job.worker_id = worker_id
        job.started_at = datetime.now(UTC)
        job.attempts += 1
    return job
