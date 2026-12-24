from pydantic import BaseModel, Field, ConfigDict


class FrameEmbeddingRead(BaseModel):
    id: int
    job_id: int
    timestamp_sec: float = Field(ge=0.0)
    snapshot_s3_key: str = Field(min_length=1, max_length=512)

    model_config = ConfigDict(from_attributes=True)