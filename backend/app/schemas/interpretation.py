from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class InterpretationBase(BaseModel):
    author: str | None = None
    tradition: str | None = None
    text: str
    line_number: int | None = None


class InterpretationCreate(InterpretationBase):
    pass


class InterpretationUpdate(BaseModel):
    author: str | None = None
    tradition: str | None = None
    text: str | None = None


class InterpretationResponse(InterpretationBase):
    id: UUID
    composition_id: UUID
    created_at: datetime
    model_config = {"from_attributes": True}
