from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.models.source import ExtractionStatus, SourceType


class SourceBase(BaseModel):
    type: SourceType
    composition_id: UUID | None = None
    url: str | None = None
    title: str | None = None
    description: str | None = None


class SourceCreate(SourceBase):
    pass


class SourceResponse(SourceBase):
    id: UUID
    file_path: str | None
    extracted_text: str | None
    extraction_status: ExtractionStatus
    extraction_metadata: dict | None
    created_at: datetime
    model_config = {"from_attributes": True}
