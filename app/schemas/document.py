from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class DocumentRead(BaseModel):
    id: int
    job_id: int
    chunk_index: int = Field(ge=0)
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)