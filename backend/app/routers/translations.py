from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.composition import Composition
from app.models.translation import Translation
from app.schemas.translation import TranslationCreate, TranslationResponse, TranslationUpdate

router = APIRouter()


@router.get("/compositions/{composition_id}/translations", response_model=list[TranslationResponse])
def list_translations(composition_id: UUID, db: Session = Depends(get_db)):
    query = select(Translation).where(Translation.composition_id == composition_id).order_by(Translation.line_number)
    return db.scalars(query).all()


@router.post("/compositions/{composition_id}/translations", response_model=TranslationResponse, status_code=201)
def create_translation(composition_id: UUID, data: TranslationCreate, db: Session = Depends(get_db)):
    comp = db.get(Composition, composition_id)
    if not comp:
        raise HTTPException(404, "Composition not found")
    translation = Translation(composition_id=composition_id, **data.model_dump())
    db.add(translation)
    db.commit()
    db.refresh(translation)
    return translation


@router.put("/translations/{translation_id}", response_model=TranslationResponse)
def update_translation(translation_id: UUID, data: TranslationUpdate, db: Session = Depends(get_db)):
    translation = db.get(Translation, translation_id)
    if not translation:
        raise HTTPException(404, "Translation not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(translation, field, value)
    db.commit()
    db.refresh(translation)
    return translation


@router.delete("/translations/{translation_id}", status_code=204)
def delete_translation(translation_id: UUID, db: Session = Depends(get_db)):
    translation = db.get(Translation, translation_id)
    if not translation:
        raise HTTPException(404, "Translation not found")
    db.delete(translation)
    db.commit()
