from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.repositories import documents, media_job
from app.schemas.document import DocumentCreate, DocumentRead

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=DocumentRead)
async def create_document(payload: DocumentCreate, db: AsyncSession = Depends(get_db)):
    job = await media_job.get_media_job(db=db, job_id=payload.job_id)
    if job is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return await documents.create_document(db=db, data=payload)


@router.get("", status_code=status.HTTP_200_OK, response_model=list[DocumentRead])
async def get_documents(
    job_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
):
    return await documents.get_documents(db=db, job_id=job_id, skip=skip, limit=limit)


@router.get("/{document_id}", status_code=status.HTTP_200_OK, response_model=DocumentRead)
async def get_document(document_id: int, db: AsyncSession = Depends(get_db)):
    result = await documents.get_document(db=db, document_id=document_id)
    if result is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
    return result