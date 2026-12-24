from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class FailedJobRead(BaseModel):
    id: int
    job_id: int
    task_name: str = Field(min_length=1, max_length=255)
    traceback: str
    payload: dict
    failed_at: datetime
    retried_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
