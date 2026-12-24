from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import BBox


class EventBase(BaseModel):
    label: str = Field(
        min_length=1,
        max_length=100,
    )
    confidence: float = Field(
        ge=0.0,
        le=1.0,
    )
    timestamp_sec: float = Field(
        ge=0.0,
    )
    bbox: BBox
    snapshot_s3_key: str = Field(
        min_length=1,
        max_length=512,
    )


class EventCreate(EventBase):
    job_id: int


class EventRead(EventBase):
    id: int
    job_id: int

    model_config = ConfigDict(from_attributes=True)