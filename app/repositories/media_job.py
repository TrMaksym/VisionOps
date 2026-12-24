from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import MediaJob, JobStatus
from app.schemas import MediaJobCreate


async def create_media_job(db: AsyncSession, data: MediaJobCreate) -> MediaJob:
    media_job = MediaJob(
        filename=data.filename,
        media_type=data.media_type,
        s3_key=data.s3_key
    )
    db.add(media_job)
    await db.commit()
    await db.refresh(media_job)
    return media_job

async def get_media_job(db: AsyncSession, job_id: int) -> MediaJob | None:
    return await db.get(MediaJob, job_id)

async def list_media_jobs(
    db: AsyncSession,
    status: JobStatus | None = None,
    limit: int = 50,
    offset: int = 0,
) -> list[MediaJob]:
    stmt = select(MediaJob).order_by(MediaJob.created_at.desc())

    if status is not None:
        stmt = stmt.where(MediaJob.status == status)

    stmt = stmt.limit(limit).offset(offset)
    result = await db.execute(stmt)
    return list(result.scalars().all())

async def update_media_job_status(
        db: AsyncSession,
        job: MediaJob,
        status: JobStatus | None = None,
        progress_pct: int | None = None,
        error_message: str | None = None
) -> MediaJob:
    job.status = status
    if progress_pct is not None:
        job.progress_pct = progress_pct
    if error_message is not None:
        job.error_message = error_message
    await db.commit()
    await db.refresh(job)
    return job