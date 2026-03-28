from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.composition import Composition
from app.models.musical import CompositionMusicalInfo, Raga, Taal
from app.schemas.musical import (
    MusicalInfoCreate,
    MusicalInfoResponse,
    RagaCreate,
    RagaResponse,
    RagaUpdate,
    TaalCreate,
    TaalResponse,
    TaalUpdate,
)

router = APIRouter()


# --- Ragas ---

@router.get("/ragas", response_model=list[RagaResponse])
def list_ragas(
    thaat: str | None = None,
    rasa: str | None = None,
    time_of_day: str | None = None,
    search: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    query = select(Raga)
    if thaat:
        query = query.where(Raga.thaat.ilike(f"%{thaat}%"))
    if rasa:
        query = query.where(Raga.rasa.ilike(f"%{rasa}%"))
    if time_of_day:
        query = query.where(Raga.time_of_day.ilike(f"%{time_of_day}%"))
    if search:
        query = query.where(Raga.name.ilike(f"%{search}%") | Raga.name_devanagari.ilike(f"%{search}%"))
    query = query.order_by(Raga.name).offset(skip).limit(limit)
    return db.scalars(query).all()


@router.get("/ragas/{raga_id}", response_model=RagaResponse)
def get_raga(raga_id: UUID, db: Session = Depends(get_db)):
    raga = db.get(Raga, raga_id)
    if not raga:
        raise HTTPException(404, "Raga not found")
    return raga


@router.post("/ragas", response_model=RagaResponse, status_code=201)
def create_raga(data: RagaCreate, db: Session = Depends(get_db)):
    raga = Raga(**data.model_dump())
    db.add(raga)
    db.commit()
    db.refresh(raga)
    return raga


@router.put("/ragas/{raga_id}", response_model=RagaResponse)
def update_raga(raga_id: UUID, data: RagaUpdate, db: Session = Depends(get_db)):
    raga = db.get(Raga, raga_id)
    if not raga:
        raise HTTPException(404, "Raga not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(raga, field, value)
    db.commit()
    db.refresh(raga)
    return raga


@router.delete("/ragas/{raga_id}", status_code=204)
def delete_raga(raga_id: UUID, db: Session = Depends(get_db)):
    raga = db.get(Raga, raga_id)
    if not raga:
        raise HTTPException(404, "Raga not found")
    db.delete(raga)
    db.commit()


@router.get("/ragas/{raga_id}/compositions")
def raga_compositions(raga_id: UUID, db: Session = Depends(get_db)):
    """Get all compositions in this raga."""
    raga = db.get(Raga, raga_id)
    if not raga:
        raise HTTPException(404, "Raga not found")
    query = (
        select(CompositionMusicalInfo)
        .where(CompositionMusicalInfo.raga_id == raga_id)
    )
    infos = db.scalars(query).all()
    composition_ids = [info.composition_id for info in infos]
    compositions = db.scalars(select(Composition).where(Composition.id.in_(composition_ids))).all()
    return [{"id": str(c.id), "title": c.title, "type": c.type.value, "author": c.author} for c in compositions]


# --- Taals ---

@router.get("/taals", response_model=list[TaalResponse])
def list_taals(
    beats: int | None = None,
    search: str | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
):
    query = select(Taal)
    if beats:
        query = query.where(Taal.beats == beats)
    if search:
        query = query.where(Taal.name.ilike(f"%{search}%") | Taal.name_devanagari.ilike(f"%{search}%"))
    query = query.order_by(Taal.name).offset(skip).limit(limit)
    return db.scalars(query).all()


@router.get("/taals/{taal_id}", response_model=TaalResponse)
def get_taal(taal_id: UUID, db: Session = Depends(get_db)):
    taal = db.get(Taal, taal_id)
    if not taal:
        raise HTTPException(404, "Taal not found")
    return taal


@router.post("/taals", response_model=TaalResponse, status_code=201)
def create_taal(data: TaalCreate, db: Session = Depends(get_db)):
    taal = Taal(**data.model_dump())
    db.add(taal)
    db.commit()
    db.refresh(taal)
    return taal


@router.put("/taals/{taal_id}", response_model=TaalResponse)
def update_taal(taal_id: UUID, data: TaalUpdate, db: Session = Depends(get_db)):
    taal = db.get(Taal, taal_id)
    if not taal:
        raise HTTPException(404, "Taal not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(taal, field, value)
    db.commit()
    db.refresh(taal)
    return taal


@router.delete("/taals/{taal_id}", status_code=204)
def delete_taal(taal_id: UUID, db: Session = Depends(get_db)):
    taal = db.get(Taal, taal_id)
    if not taal:
        raise HTTPException(404, "Taal not found")
    db.delete(taal)
    db.commit()


@router.get("/taals/{taal_id}/compositions")
def taal_compositions(taal_id: UUID, db: Session = Depends(get_db)):
    """Get all compositions in this taal."""
    taal = db.get(Taal, taal_id)
    if not taal:
        raise HTTPException(404, "Taal not found")
    query = select(CompositionMusicalInfo).where(CompositionMusicalInfo.taal_id == taal_id)
    infos = db.scalars(query).all()
    composition_ids = [info.composition_id for info in infos]
    compositions = db.scalars(select(Composition).where(Composition.id.in_(composition_ids))).all()
    return [{"id": str(c.id), "title": c.title, "type": c.type.value, "author": c.author} for c in compositions]


# --- Composition Musical Info ---

@router.post("/compositions/{composition_id}/musical-info", response_model=MusicalInfoResponse, status_code=201)
def set_musical_info(composition_id: UUID, data: MusicalInfoCreate, db: Session = Depends(get_db)):
    comp = db.get(Composition, composition_id)
    if not comp:
        raise HTTPException(404, "Composition not found")

    existing = db.scalar(
        select(CompositionMusicalInfo).where(CompositionMusicalInfo.composition_id == composition_id)
    )
    if existing:
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(existing, field, value)
        db.commit()
        db.refresh(existing)
        return existing

    info = CompositionMusicalInfo(composition_id=composition_id, **data.model_dump())
    db.add(info)
    db.commit()
    db.refresh(info)
    return info


@router.get("/compositions/{composition_id}/musical-info", response_model=MusicalInfoResponse | None)
def get_musical_info(composition_id: UUID, db: Session = Depends(get_db)):
    info = db.scalar(
        select(CompositionMusicalInfo).where(CompositionMusicalInfo.composition_id == composition_id)
    )
    return info
