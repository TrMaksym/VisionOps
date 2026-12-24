from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.db.models import JobStatus


class MediaJobBase(BaseModel):
    filename: str = Field(
        min_length=1,
        max_length=255,
    )
    media_type: str = Field(
        min_length=1,
        max_length=50,
    )


class MediaJobCreate(MediaJobBase):
    s3_key: str = Field(
        min_length=1,
        max_length=512,
    )


class MediaJobUpdate(BaseModel):
    status: JobStatus | None = None
    progress_pct: int | None = Field(
        default=None,
        ge=0,
        le=100,
    )
    error_message: str | None = None
    attempts: int | None = Field(
        default=None,
        ge=0,
    )


class MediaJobRead(MediaJobBase):
    id: int
    s3_key: str = Field(
        min_length=1,
    )
    status: JobStatus
    progress_pct: int | None = Field(
        default=None,
        ge=0,
    )
    error_message: str | None
    attempts: int | None = Field(
        default=None,
    )
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class MediaJobStatusUpdate(BaseModel):
    status: JobStatus
    progress_pct: int | None = Field(default=None, ge=0, le=100)
    error_message: str | None = None