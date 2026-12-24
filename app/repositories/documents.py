from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select


from app.db.models import Document
from app.schemas.document import DocumentCreate


async def create_document(db: AsyncSession, data: DocumentCreate):
    document = Document(**data.model_dump())
    db.add(document)
    await db.commit()
    await db.refresh(document)
    return document

async def get_documents(
        db: AsyncSession,
        job_id: int | None = None,
        skip: int = 0,
        limit: int = 100,
):
    stmt = select(Document).order_by(Document.id)
    if job_id is not None:
        stmt = stmt.where(Document.job_id == job_id)
    stmt = stmt.offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()

async def get_document(db: AsyncSession, document_id: int):
    stmt = select(Document).where(Document.id == document_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()
