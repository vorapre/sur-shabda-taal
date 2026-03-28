import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import ARRAY, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Raga(Base):
    __tablename__ = "ragas"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    name_devanagari: Mapped[str | None] = mapped_column(String(200), nullable=True)
    thaat: Mapped[str | None] = mapped_column(String(200), nullable=True)
    arohana: Mapped[str | None] = mapped_column(String(500), nullable=True)
    avarohana: Mapped[str | None] = mapped_column(String(500), nullable=True)
    vadi: Mapped[str | None] = mapped_column(String(50), nullable=True)
    samvadi: Mapped[str | None] = mapped_column(String(50), nullable=True)
    time_of_day: Mapped[str | None] = mapped_column(String(100), nullable=True)
    rasa: Mapped[str | None] = mapped_column(String(200), nullable=True)
    pakad: Mapped[str | None] = mapped_column(Text, nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    compositions = relationship("CompositionMusicalInfo", back_populates="raga")


class Taal(Base):
    __tablename__ = "taals"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    name_devanagari: Mapped[str | None] = mapped_column(String(200), nullable=True)
    beats: Mapped[int] = mapped_column(Integer, nullable=False)
    divisions: Mapped[list[int] | None] = mapped_column(ARRAY(Integer), nullable=True)
    sam: Mapped[int] = mapped_column(Integer, default=1)
    khali: Mapped[int | None] = mapped_column(Integer, nullable=True)
    bols: Mapped[str | None] = mapped_column(Text, nullable=True)
    theka: Mapped[str | None] = mapped_column(Text, nullable=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    compositions = relationship("CompositionMusicalInfo", back_populates="taal")


class CompositionMusicalInfo(Base):
    __tablename__ = "composition_musical_info"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    composition_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("compositions.id"), unique=True, nullable=False)
    raga_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("ragas.id"), nullable=True)
    taal_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("taals.id"), nullable=True)
    laya: Mapped[str | None] = mapped_column(String(100), nullable=True)
    notation: Mapped[str | None] = mapped_column(Text, nullable=True)
    performance_notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    composition = relationship("Composition", back_populates="musical_info")
    raga = relationship("Raga", back_populates="compositions", lazy="joined")
    taal = relationship("Taal", back_populates="compositions", lazy="joined")
