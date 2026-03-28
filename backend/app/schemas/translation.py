from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.schemas.composition import LanguageResponse


class TranslationBase(BaseModel):
    language_id: UUID
    translator: str | None = None
    text: str
    line_number: int | None = None
    notes: str | None = None


class TranslationCreate(TranslationBase):
    pass


class TranslationUpdate(BaseModel):
    translator: str | None = None
    text: str | None = None
    notes: str | None = None


class TranslationResponse(TranslationBase):
    id: UUID
    composition_id: UUID
    language: LanguageResponse
    created_at: datetime
    model_config = {"from_attributes": True}
