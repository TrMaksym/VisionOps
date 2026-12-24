from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Event
from app.schemas.event import EventCreate


async def create_event(db: AsyncSession, data: EventCreate):
    event = Event(
        job_id=data.job_id,
        confidence=data.confidence,
        timestamp_sec=data.timestamp_sec,
        snapshot_s3_key=data.snapshot_s3_key,
        bbox=data.bbox.model_dump(),
        label=data.label,
    )
    db.add(event)
    await db.commit()
    await db.refresh(event)
    return event

async def get_events(
        db: AsyncSession,
        job_id: int | None = None,
        label: str | None = None,
        skip: int = 0,
        limit: int = 100,
) -> list[Event]:
    stmt = select(Event).order_by(Event.timestamp_sec, Event.id)
    if job_id is not None:
        stmt = stmt.where(Event.job_id == job_id)
    if label is not None:
        stmt = stmt.where(Event.label == label)

    stmt = stmt.offset(skip).limit(limit)
    result = await db.execute(stmt)
    return list(result.scalars().all())

async def get_event(db: AsyncSession, event_id: int):
    return await db.get(Event, event_id)