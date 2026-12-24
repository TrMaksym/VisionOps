from pydantic import BaseModel, Field, ConfigDict

from app.schemas.common import BBox


class FaceBase(BaseModel):
    bbox: BBox
    timestamp_sec: float = Field(ge=0.0)
    snapshot_s3_key: str = Field(min_length=1, max_length=512)
    person_label: str | None = Field(default=None, max_length=255)
    quality_score: float = Field(ge=0.0, le=1.0)


class FaceRead(FaceBase):
    id: int
    job_id: int

    model_config = ConfigDict(from_attributes=True)
