from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class RagaBase(BaseModel):
    name: str
    name_devanagari: str | None = None
    thaat: str | None = None
    arohana: str | None = None
    avarohana: str | None = None
    vadi: str | None = None
    samvadi: str | None = None
    time_of_day: str | None = None
    rasa: str | None = None
    pakad: str | None = None
    description: str | None = None
    notes: str | None = None


class RagaCreate(RagaBase):
    pass


class RagaUpdate(BaseModel):
    name: str | None = None
    name_devanagari: str | None = None
    thaat: str | None = None
    arohana: str | None = None
    avarohana: str | None = None
    vadi: str | None = None
    samvadi: str | None = None
    time_of_day: str | None = None
    rasa: str | None = None
    pakad: str | None = None
    description: str | None = None
    notes: str | None = None


class RagaResponse(RagaBase):
    id: UUID
    created_at: datetime
    model_config = {"from_attributes": True}


class TaalBase(BaseModel):
    name: str
    name_devanagari: str | None = None
    beats: int
    divisions: list[int] | None = None
    sam: int = 1
    khali: int | None = None
    bols: str | None = None
    theka: str | None = None
    description: str | None = None
    notes: str | None = None


class TaalCreate(TaalBase):
    pass


class TaalUpdate(BaseModel):
    name: str | None = None
    name_devanagari: str | None = None
    beats: int | None = None
    divisions: list[int] | None = None
    sam: int | None = None
    khali: int | None = None
    bols: str | None = None
    theka: str | None = None
    description: str | None = None
    notes: str | None = None


class TaalResponse(TaalBase):
    id: UUID
    created_at: datetime
    model_config = {"from_attributes": True}


class MusicalInfoBase(BaseModel):
    raga_id: UUID | None = None
    taal_id: UUID | None = None
    laya: str | None = None
    notation: str | None = None
    performance_notes: str | None = None


class MusicalInfoCreate(MusicalInfoBase):
    pass


class MusicalInfoResponse(MusicalInfoBase):
    id: UUID
    composition_id: UUID
    raga: RagaResponse | None
    taal: TaalResponse | None
    model_config = {"from_attributes": True}
