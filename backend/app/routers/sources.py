import os
import uuid as uuid_mod
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models.source import ExtractionStatus, Source, SourceType
from app.schemas.source import SourceResponse

router = APIRouter()


@router.get("", response_model=list[SourceResponse])
def list_sources(
    composition_id: UUID | None = None,
    type: SourceType | None = None,
    db: Session = Depends(get_db),
):
    query = select(Source)
    if composition_id:
        query = query.where(Source.composition_id == composition_id)
    if type:
        query = query.where(Source.type == type)
    query = query.order_by(Source.created_at.desc())
    return db.scalars(query).all()


@router.get("/{source_id}", response_model=SourceResponse)
def get_source(source_id: UUID, db: Session = Depends(get_db)):
    source = db.get(Source, source_id)
    if not source:
        raise HTTPException(404, "Source not found")
    return source


@router.post("/upload", response_model=SourceResponse, status_code=201)
async def upload_source(
    file: UploadFile = File(...),
    type: SourceType = Form(...),
    composition_id: UUID | None = Form(None),
    title: str | None = Form(None),
    description: str | None = Form(None),
    db: Session = Depends(get_db),
):
    os.makedirs(settings.upload_dir, exist_ok=True)
    ext = os.path.splitext(file.filename or "")[1]
    filename = f"{uuid_mod.uuid4()}{ext}"
    file_path = os.path.join(settings.upload_dir, filename)

    content = await file.read()
    with open(file_path, "wb") as f:
        f.write(content)

    source = Source(
        type=type,
        composition_id=composition_id,
        file_path=file_path,
        title=title or file.filename,
        description=description,
        extraction_status=ExtractionStatus.pending,
    )
    db.add(source)
    db.commit()
    db.refresh(source)
    return source


@router.delete("/{source_id}", status_code=204)
def delete_source(source_id: UUID, db: Session = Depends(get_db)):
    source = db.get(Source, source_id)
    if not source:
        raise HTTPException(404, "Source not found")
    if source.file_path and os.path.exists(source.file_path):
        os.remove(source.file_path)
    db.delete(source)
    db.commit()
