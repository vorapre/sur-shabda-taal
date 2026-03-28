import uuid
from datetime import datetime
import enum

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class WordRelationType(str, enum.Enum):
    synonym = "synonym"
    antonym = "antonym"
    derived_from = "derived_from"
    compound_of = "compound_of"
    see_also = "see_also"


class Word(Base):
    __tablename__ = "words"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    text: Mapped[str] = mapped_column(String(500), nullable=False)
    root_form: Mapped[str | None] = mapped_column(String(500), nullable=True)
    language_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("languages.id"), nullable=False)
    script_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("scripts.id"), nullable=False)
    grammatical_info: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    etymology: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    language = relationship("Language", lazy="joined")
    script = relationship("Script", lazy="joined")
    meanings = relationship("WordMeaning", back_populates="word", cascade="all, delete-orphan")
    forms = relationship("WordForm", back_populates="word", cascade="all, delete-orphan")
    occurrences = relationship("WordOccurrence", back_populates="word", cascade="all, delete-orphan")
    relations = relationship(
        "WordRelation",
        foreign_keys="WordRelation.word_id",
        back_populates="word",
        cascade="all, delete-orphan",
    )


class WordMeaning(Base):
    __tablename__ = "word_meanings"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    word_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("words.id"), nullable=False)
    meaning: Mapped[str] = mapped_column(Text, nullable=False)
    language_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("languages.id"), nullable=False)
    context: Mapped[str | None] = mapped_column(Text, nullable=True)
    example_usage: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_reference: Mapped[str | None] = mapped_column(String(500), nullable=True)

    word = relationship("Word", back_populates="meanings")
    language = relationship("Language", lazy="joined")


class WordForm(Base):
    __tablename__ = "word_forms"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    word_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("words.id"), nullable=False)
    form_text: Mapped[str] = mapped_column(String(500), nullable=False)
    form_type: Mapped[str] = mapped_column(String(200), nullable=False)
    grammatical_info: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    word = relationship("Word", back_populates="forms")


class WordOccurrence(Base):
    __tablename__ = "word_occurrences"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    word_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("words.id"), nullable=False)
    word_form_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("word_forms.id"), nullable=True)
    composition_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("compositions.id"), nullable=False)
    line_number: Mapped[int] = mapped_column(Integer, nullable=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False)
    form: Mapped[str] = mapped_column(String(500), nullable=False)
    contextual_meaning: Mapped[str | None] = mapped_column(Text, nullable=True)

    word = relationship("Word", back_populates="occurrences")
    word_form = relationship("WordForm")
    composition = relationship("Composition", back_populates="word_occurrences")


class WordRelation(Base):
    __tablename__ = "word_relations"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    word_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("words.id"), nullable=False)
    related_word_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("words.id"), nullable=False)
    relation_type: Mapped[WordRelationType] = mapped_column(Enum(WordRelationType), nullable=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    word = relationship("Word", foreign_keys=[word_id], back_populates="relations")
    related_word = relationship("Word", foreign_keys=[related_word_id])
