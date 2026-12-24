from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

from app.db.models import ActionStatus


class PendingActionRead(BaseModel):
    id: int
    action_type: str = Field(min_length=1, max_length=100)
    payload: dict
    reason: str
    status: ActionStatus
    created_at: datetime
    resolved_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
