import uuid
from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import ARRAY, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

import enum


class CompositionType(str, enum.Enum):
    stotram = "stotram"
    mantra = "mantra"
    bhajan = "bhajan"
    kirtan = "kirtan"
    other = "other"


class CompositionRelationType(str, enum.Enum):
    variation_of = "variation_of"
    inspired_by = "inspired_by"
    same_deity = "same_deity"
    same_raga = "same_raga"
    same_taal = "same_taal"
    thematic = "thematic"


class Composition(Base):
    __tablename__ = "compositions"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    type: Mapped[CompositionType] = mapped_column(Enum(CompositionType), nullable=False)
    text_original: Mapped[str] = mapped_column(Text, nullable=False)
    language_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("languages.id"), nullable=False)
    script_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("scripts.id"), nullable=False)
    author: Mapped[str | None] = mapped_column(String(300), nullable=True)
    tradition: Mapped[str | None] = mapped_column(String(200), nullable=True)
    tags: Mapped[list[str] | None] = mapped_column(ARRAY(String), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    language = relationship("Language", lazy="joined")
    script = relationship("Script", lazy="joined")
    lines = relationship("CompositionLine", back_populates="composition", order_by="CompositionLine.line_number", cascade="all, delete-orphan")
    translations = relationship("Translation", back_populates="composition", cascade="all, delete-orphan")
    interpretations = relationship("Interpretation", back_populates="composition", cascade="all, delete-orphan")
    musical_info = relationship("CompositionMusicalInfo", back_populates="composition", uselist=False, cascade="all, delete-orphan")
    sources = relationship("Source", back_populates="composition")
    word_occurrences = relationship("WordOccurrence", back_populates="composition", cascade="all, delete-orphan")


class CompositionLine(Base):
    __tablename__ = "composition_lines"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    composition_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("compositions.id"), nullable=False)
    line_number: Mapped[int] = mapped_column(Integer, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    transliteration: Mapped[str | None] = mapped_column(Text, nullable=True)

    composition = relationship("Composition", back_populates="lines")


class CompositionRelation(Base):
    __tablename__ = "composition_relations"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    composition_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("compositions.id"), nullable=False)
    related_composition_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("compositions.id"), nullable=False)
    relation_type: Mapped[CompositionRelationType] = mapped_column(Enum(CompositionRelationType), nullable=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    composition = relationship("Composition", foreign_keys=[composition_id])
    related_composition = relationship("Composition", foreign_keys=[related_composition_id])
