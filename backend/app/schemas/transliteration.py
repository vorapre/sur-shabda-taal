from uuid import UUID

from pydantic import BaseModel


class TransliterateRequest(BaseModel):
    text: str
    source_scheme: str
    target_scheme: str


class TransliterateResponse(BaseModel):
    original: str
    transliterated: str
    source_scheme: str
    target_scheme: str


class SchemeMappingCreate(BaseModel):
    source_char: str
    target_char: str
    source_script_id: UUID


class SchemeMappingResponse(BaseModel):
    id: UUID
    source_char: str
    target_char: str
    source_script_id: UUID
    model_config = {"from_attributes": True}


class SchemeCreate(BaseModel):
    name: str
    code: str
    description: str | None = None
    mappings: list[SchemeMappingCreate] | None = None


class SchemeUpdate(BaseModel):
    name: str | None = None
    description: str | None = None


class SchemeResponse(BaseModel):
    id: UUID
    name: str
    code: str
    is_builtin: bool
    description: str | None
    model_config = {"from_attributes": True}


class SchemeDetailResponse(SchemeResponse):
    mappings: list[SchemeMappingResponse]
    model_config = {"from_attributes": True}
