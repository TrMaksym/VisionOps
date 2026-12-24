from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import JobStatus
from app.db.session import get_db
from app.repositories import media_job
from app.schemas import MediaJobCreate, MediaJobRead
from app.schemas.media_job import MediaJobStatusUpdate

router = APIRouter(prefix="/media-jobs", tags=["media-jobs"])


@router.post("", response_model=MediaJobRead, status_code=status.HTTP_201_CREATED)
async def create_media_job(
    data: MediaJobCreate,
    db: AsyncSession = Depends(get_db),
):
    return await media_job.create_media_job(db, data)


@router.get("", response_model=list[MediaJobRead], status_code=status.HTTP_200_OK)
async def list_media_jobs(
    status_filter: JobStatus | None = Query(default=None, alias="status"),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: AsyncSession = Depends(get_db),
):
    return await media_job.list_media_jobs(
        db,
        status=status_filter,
        limit=limit,
        offset=offset,
    )


@router.get("/{job_id}", response_model=MediaJobRead, status_code=status.HTTP_200_OK)
async def get_media_job(
    job_id: int,
    db: AsyncSession = Depends(get_db),
):
    job = await media_job.get_media_job(db, job_id)
    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )
    return job

@router.patch("/{job_id}/status", response_model=MediaJobRead, status_code=status.HTTP_200_OK)
async def update_media_job(
    job_id: int,
    data: MediaJobStatusUpdate,
    db: AsyncSession = Depends(get_db),
):
    job = await media_job.get_media_job(db, job_id)
    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )
    return await media_job.update_media_job_status(
        db,
        job,
        status=data.status,
        progress_pct=data.progress_pct,
        error_message=data.error_message,
    )
