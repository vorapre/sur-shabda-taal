from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from app.models.composition import CompositionType, CompositionRelationType


class CompositionLineBase(BaseModel):
    line_number: int
    text: str
    transliteration: str | None = None


class CompositionLineCreate(CompositionLineBase):
    pass


class CompositionLineResponse(CompositionLineBase):
    id: UUID
    model_config = {"from_attributes": True}


class CompositionBase(BaseModel):
    title: str
    type: CompositionType
    text_original: str
    language_id: UUID
    script_id: UUID
    author: str | None = None
    tradition: str | None = None
    tags: list[str] | None = None
    notes: str | None = None


class CompositionCreate(CompositionBase):
    lines: list[CompositionLineCreate] | None = None


class CompositionUpdate(BaseModel):
    title: str | None = None
    type: CompositionType | None = None
    text_original: str | None = None
    language_id: UUID | None = None
    script_id: UUID | None = None
    author: str | None = None
    tradition: str | None = None
    tags: list[str] | None = None
    notes: str | None = None


class LanguageResponse(BaseModel):
    id: UUID
    name: str
    code: str
    model_config = {"from_attributes": True}


class ScriptResponse(BaseModel):
    id: UUID
    name: str
    code: str
    model_config = {"from_attributes": True}


class CompositionSummary(BaseModel):
    id: UUID
    title: str
    type: CompositionType
    author: str | None
    tradition: str | None
    tags: list[str] | None
    language: LanguageResponse
    script: ScriptResponse
    created_at: datetime
    model_config = {"from_attributes": True}


class CompositionDetail(CompositionSummary):
    text_original: str
    notes: str | None
    lines: list[CompositionLineResponse]
    updated_at: datetime
    model_config = {"from_attributes": True}


class CompositionRelationCreate(BaseModel):
    related_composition_id: UUID
    relation_type: CompositionRelationType
    notes: str | None = None


class CompositionRelationResponse(BaseModel):
    id: UUID
    composition_id: UUID
    related_composition_id: UUID
    relation_type: CompositionRelationType
    notes: str | None
    model_config = {"from_attributes": True}
