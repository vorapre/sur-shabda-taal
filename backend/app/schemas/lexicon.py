from uuid import UUID

from pydantic import BaseModel

from app.models.lexicon import WordRelationType
from app.schemas.composition import LanguageResponse, ScriptResponse


class WordMeaningCreate(BaseModel):
    meaning: str
    language_id: UUID
    context: str | None = None
    example_usage: str | None = None
    source_reference: str | None = None


class WordMeaningResponse(BaseModel):
    id: UUID
    meaning: str
    language: LanguageResponse
    context: str | None
    example_usage: str | None
    source_reference: str | None
    model_config = {"from_attributes": True}


class WordFormCreate(BaseModel):
    form_text: str
    form_type: str
    grammatical_info: dict | None = None
    notes: str | None = None


class WordFormResponse(BaseModel):
    id: UUID
    form_text: str
    form_type: str
    grammatical_info: dict | None
    notes: str | None
    model_config = {"from_attributes": True}


class WordBase(BaseModel):
    text: str
    root_form: str | None = None
    language_id: UUID
    script_id: UUID
    grammatical_info: dict | None = None
    etymology: str | None = None


class WordCreate(WordBase):
    meanings: list[WordMeaningCreate] | None = None


class WordUpdate(BaseModel):
    text: str | None = None
    root_form: str | None = None
    grammatical_info: dict | None = None
    etymology: str | None = None


class WordSummary(BaseModel):
    id: UUID
    text: str
    root_form: str | None
    language: LanguageResponse
    script: ScriptResponse
    model_config = {"from_attributes": True}


class WordOccurrenceResponse(BaseModel):
    id: UUID
    composition_id: UUID
    line_number: int
    position: int
    form: str
    contextual_meaning: str | None
    model_config = {"from_attributes": True}


class WordDetail(WordSummary):
    grammatical_info: dict | None
    etymology: str | None
    meanings: list[WordMeaningResponse]
    forms: list[WordFormResponse]
    occurrences: list[WordOccurrenceResponse]
    model_config = {"from_attributes": True}


class WordRelationCreate(BaseModel):
    related_word_id: UUID
    relation_type: WordRelationType
    notes: str | None = None


class WordRelationResponse(BaseModel):
    id: UUID
    word_id: UUID
    related_word_id: UUID
    relation_type: WordRelationType
    notes: str | None
    related_word: WordSummary
    model_config = {"from_attributes": True}
