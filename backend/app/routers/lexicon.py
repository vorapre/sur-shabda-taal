from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.database import get_db
from app.models.lexicon import Word, WordForm, WordMeaning, WordOccurrence, WordRelation
from app.schemas.lexicon import (
    WordCreate,
    WordDetail,
    WordFormCreate,
    WordFormResponse,
    WordMeaningCreate,
    WordMeaningResponse,
    WordRelationCreate,
    WordRelationResponse,
    WordSummary,
    WordUpdate,
)

router = APIRouter()


@router.get("", response_model=list[WordSummary])
def list_words(
    language_id: UUID | None = None,
    search: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    query = select(Word).options(joinedload(Word.language), joinedload(Word.script))
    if language_id:
        query = query.where(Word.language_id == language_id)
    if search:
        query = query.where(
            Word.text.ilike(f"%{search}%") | Word.root_form.ilike(f"%{search}%")
        )
    query = query.order_by(Word.text).offset(skip).limit(limit)
    return db.scalars(query).unique().all()


@router.get("/{word_id}", response_model=WordDetail)
def get_word(word_id: UUID, db: Session = Depends(get_db)):
    word = db.get(
        Word,
        word_id,
        options=[
            joinedload(Word.language),
            joinedload(Word.script),
            joinedload(Word.meanings).joinedload(WordMeaning.language),
            joinedload(Word.forms),
            joinedload(Word.occurrences),
        ],
    )
    if not word:
        raise HTTPException(404, "Word not found")
    return word


@router.post("", response_model=WordDetail, status_code=201)
def create_word(data: WordCreate, db: Session = Depends(get_db)):
    word = Word(
        text=data.text,
        root_form=data.root_form,
        language_id=data.language_id,
        script_id=data.script_id,
        grammatical_info=data.grammatical_info,
        etymology=data.etymology,
    )
    db.add(word)
    db.flush()

    if data.meanings:
        for m in data.meanings:
            db.add(WordMeaning(word_id=word.id, **m.model_dump()))

    db.commit()
    db.refresh(word)
    return word


@router.put("/{word_id}", response_model=WordDetail)
def update_word(word_id: UUID, data: WordUpdate, db: Session = Depends(get_db)):
    word = db.get(Word, word_id)
    if not word:
        raise HTTPException(404, "Word not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(word, field, value)
    db.commit()
    db.refresh(word)
    return word


@router.delete("/{word_id}", status_code=204)
def delete_word(word_id: UUID, db: Session = Depends(get_db)):
    word = db.get(Word, word_id)
    if not word:
        raise HTTPException(404, "Word not found")
    db.delete(word)
    db.commit()


@router.post("/{word_id}/meanings", response_model=WordMeaningResponse, status_code=201)
def add_meaning(word_id: UUID, data: WordMeaningCreate, db: Session = Depends(get_db)):
    word = db.get(Word, word_id)
    if not word:
        raise HTTPException(404, "Word not found")
    meaning = WordMeaning(word_id=word_id, **data.model_dump())
    db.add(meaning)
    db.commit()
    db.refresh(meaning)
    return meaning


@router.post("/{word_id}/forms", response_model=WordFormResponse, status_code=201)
def add_form(word_id: UUID, data: WordFormCreate, db: Session = Depends(get_db)):
    word = db.get(Word, word_id)
    if not word:
        raise HTTPException(404, "Word not found")
    form = WordForm(word_id=word_id, **data.model_dump())
    db.add(form)
    db.commit()
    db.refresh(form)
    return form


@router.post("/{word_id}/relations", response_model=WordRelationResponse, status_code=201)
def add_relation(word_id: UUID, data: WordRelationCreate, db: Session = Depends(get_db)):
    word = db.get(Word, word_id)
    if not word:
        raise HTTPException(404, "Word not found")
    related = db.get(Word, data.related_word_id)
    if not related:
        raise HTTPException(404, "Related word not found")

    relation = WordRelation(word_id=word_id, **data.model_dump())
    db.add(relation)
    db.commit()
    db.refresh(relation)
    return relation


@router.get("/{word_id}/relations", response_model=list[WordRelationResponse])
def list_relations(word_id: UUID, db: Session = Depends(get_db)):
    query = (
        select(WordRelation)
        .options(joinedload(WordRelation.related_word).joinedload(Word.language), joinedload(WordRelation.related_word).joinedload(Word.script))
        .where(WordRelation.word_id == word_id)
    )
    return db.scalars(query).unique().all()


@router.get("/{word_id}/compositions")
def word_compositions(word_id: UUID, db: Session = Depends(get_db)):
    """Get all compositions containing this word, with line context."""
    word = db.get(Word, word_id)
    if not word:
        raise HTTPException(404, "Word not found")

    query = (
        select(WordOccurrence)
        .options(joinedload(WordOccurrence.composition))
        .where(WordOccurrence.word_id == word_id)
        .order_by(WordOccurrence.composition_id, WordOccurrence.line_number)
    )
    occurrences = db.scalars(query).unique().all()

    results = []
    for occ in occurrences:
        results.append({
            "composition_id": str(occ.composition_id),
            "composition_title": occ.composition.title,
            "line_number": occ.line_number,
            "position": occ.position,
            "form": occ.form,
            "contextual_meaning": occ.contextual_meaning,
        })
    return results
