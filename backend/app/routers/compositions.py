from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models.composition import (
    Composition,
    CompositionLine,
    CompositionRelation,
    CompositionType,
)
from app.schemas.composition import (
    CompositionCreate,
    CompositionDetail,
    CompositionRelationCreate,
    CompositionRelationResponse,
    CompositionSummary,
    CompositionUpdate,
)

router = APIRouter()


@router.get("", response_model=list[CompositionSummary])
def list_compositions(
    type: CompositionType | None = None,
    language_id: UUID | None = None,
    tradition: str | None = None,
    search: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    query = select(Composition).options(
        joinedload(Composition.language),
        joinedload(Composition.script),
    )
    if type:
        query = query.where(Composition.type == type)
    if language_id:
        query = query.where(Composition.language_id == language_id)
    if tradition:
        query = query.where(Composition.tradition.ilike(f"%{tradition}%"))
    if search:
        query = query.where(
            Composition.title.ilike(f"%{search}%")
            | Composition.text_original.ilike(f"%{search}%")
            | Composition.author.ilike(f"%{search}%")
        )
    query = query.order_by(Composition.created_at.desc()).offset(skip).limit(limit)
    return db.scalars(query).unique().all()


@router.get("/{composition_id}", response_model=CompositionDetail)
def get_composition(composition_id: UUID, db: Session = Depends(get_db)):
    comp = db.get(
        Composition,
        composition_id,
        options=[
            joinedload(Composition.language),
            joinedload(Composition.script),
            joinedload(Composition.lines),
        ],
    )
    if not comp:
        raise HTTPException(404, "Composition not found")
    return comp


@router.post("", response_model=CompositionDetail, status_code=201)
def create_composition(data: CompositionCreate, db: Session = Depends(get_db)):
    lines_data = data.lines or []
    comp = Composition(
        title=data.title,
        type=data.type,
        text_original=data.text_original,
        language_id=data.language_id,
        script_id=data.script_id,
        author=data.author,
        tradition=data.tradition,
        tags=data.tags,
        notes=data.notes,
    )
    db.add(comp)
    db.flush()

    if not lines_data:
        for i, line_text in enumerate(data.text_original.split("\n"), 1):
            if line_text.strip():
                db.add(CompositionLine(composition_id=comp.id, line_number=i, text=line_text.strip()))
    else:
        for line in lines_data:
            db.add(CompositionLine(composition_id=comp.id, **line.model_dump()))

    db.commit()
    db.refresh(comp)
    return comp


@router.put("/{composition_id}", response_model=CompositionDetail)
def update_composition(composition_id: UUID, data: CompositionUpdate, db: Session = Depends(get_db)):
    comp = db.get(Composition, composition_id)
    if not comp:
        raise HTTPException(404, "Composition not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(comp, field, value)
    db.commit()
    db.refresh(comp)
    return comp


@router.delete("/{composition_id}", status_code=204)
def delete_composition(composition_id: UUID, db: Session = Depends(get_db)):
    comp = db.get(Composition, composition_id)
    if not comp:
        raise HTTPException(404, "Composition not found")
    db.delete(comp)
    db.commit()


@router.post("/{composition_id}/relations", response_model=CompositionRelationResponse, status_code=201)
def create_composition_relation(
    composition_id: UUID, data: CompositionRelationCreate, db: Session = Depends(get_db)
):
    comp = db.get(Composition, composition_id)
    if not comp:
        raise HTTPException(404, "Composition not found")
    related = db.get(Composition, data.related_composition_id)
    if not related:
        raise HTTPException(404, "Related composition not found")

    relation = CompositionRelation(
        composition_id=composition_id,
        related_composition_id=data.related_composition_id,
        relation_type=data.relation_type,
        notes=data.notes,
    )
    db.add(relation)
    db.commit()
    db.refresh(relation)
    return relation


@router.post("/{composition_id}/link-words")
def link_words(composition_id: UUID, db: Session = Depends(get_db)):
    """Scan composition text and auto-link known words from the lexicon."""
    from app.services.word_linker import link_words_in_composition

    comp = db.get(Composition, composition_id)
    if not comp:
        raise HTTPException(404, "Composition not found")
    created = link_words_in_composition(db, composition_id)
    return {"linked_count": len(created)}


@router.get("/{composition_id}/relations", response_model=list[CompositionRelationResponse])
def list_composition_relations(composition_id: UUID, db: Session = Depends(get_db)):
    query = select(CompositionRelation).where(
        (CompositionRelation.composition_id == composition_id)
        | (CompositionRelation.related_composition_id == composition_id)
    )
    return db.scalars(query).all()
