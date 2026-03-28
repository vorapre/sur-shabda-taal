from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.transliteration import SchemeMapping, TransliterationScheme
from app.schemas.transliteration import (
    SchemeCreate,
    SchemeDetailResponse,
    SchemeResponse,
    SchemeUpdate,
    TransliterateRequest,
    TransliterateResponse,
)
from app.services.transliteration import transliterate_text

router = APIRouter()


@router.post("/transliterate", response_model=TransliterateResponse)
def transliterate(data: TransliterateRequest):
    try:
        result = transliterate_text(data.text, data.source_scheme, data.target_scheme)
    except ValueError as e:
        raise HTTPException(400, str(e))
    return TransliterateResponse(
        original=data.text,
        transliterated=result,
        source_scheme=data.source_scheme,
        target_scheme=data.target_scheme,
    )


@router.get("/transliteration-schemes", response_model=list[SchemeResponse])
def list_schemes(db: Session = Depends(get_db)):
    query = select(TransliterationScheme).order_by(TransliterationScheme.name)
    return db.scalars(query).all()


@router.get("/transliteration-schemes/{scheme_id}", response_model=SchemeDetailResponse)
def get_scheme(scheme_id: UUID, db: Session = Depends(get_db)):
    scheme = db.get(TransliterationScheme, scheme_id)
    if not scheme:
        raise HTTPException(404, "Scheme not found")
    return scheme


@router.post("/transliteration-schemes", response_model=SchemeResponse, status_code=201)
def create_scheme(data: SchemeCreate, db: Session = Depends(get_db)):
    scheme = TransliterationScheme(
        name=data.name,
        code=data.code,
        is_builtin=False,
        description=data.description,
    )
    db.add(scheme)
    db.flush()

    if data.mappings:
        for m in data.mappings:
            db.add(SchemeMapping(scheme_id=scheme.id, **m.model_dump()))

    db.commit()
    db.refresh(scheme)
    return scheme


@router.put("/transliteration-schemes/{scheme_id}", response_model=SchemeResponse)
def update_scheme(scheme_id: UUID, data: SchemeUpdate, db: Session = Depends(get_db)):
    scheme = db.get(TransliterationScheme, scheme_id)
    if not scheme:
        raise HTTPException(404, "Scheme not found")
    if scheme.is_builtin:
        raise HTTPException(400, "Cannot modify builtin schemes")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(scheme, field, value)
    db.commit()
    db.refresh(scheme)
    return scheme


@router.delete("/transliteration-schemes/{scheme_id}", status_code=204)
def delete_scheme(scheme_id: UUID, db: Session = Depends(get_db)):
    scheme = db.get(TransliterationScheme, scheme_id)
    if not scheme:
        raise HTTPException(404, "Scheme not found")
    if scheme.is_builtin:
        raise HTTPException(400, "Cannot delete builtin schemes")
    db.delete(scheme)
    db.commit()
