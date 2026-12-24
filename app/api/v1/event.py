from fastapi import status, APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.repositories import media_job, event
from app.schemas import EventRead
from app.schemas.event import EventCreate

router = APIRouter(
    prefix="/events",
    tags=["event"],
)


@router.post("", status_code=status.HTTP_201_CREATED, response_model=EventRead)
async def create_event(data: EventCreate, db: AsyncSession = Depends(get_db)):
    job = await media_job.get_media_job(db, data.job_id)
    if job is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )
    return await event.create_event(db, data)

@router.get("}", status_code=status.HTTP_200_OK, response_model=list[EventRead])
async def get_events(
        db: AsyncSession = Depends(get_db),
        job_id: int | None = None,
        label: str | None = None,
        skip: int = 0,
        limit: int = 100,
):
    return await event.get_events(
        db=db,
        job_id=job_id,
        label=label,
        skip=skip,
        limit=limit,
    )

@router.get("/{event_id}", status_code=status.HTTP_200_OK, response_model=EventRead)
async def get_event( event_id: int, db: AsyncSession = Depends(get_db)):
    result = await event.get_event(db=db, event_id=event_id)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Event not found"
        )
    return result

