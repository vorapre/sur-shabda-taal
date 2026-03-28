from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.composition import Composition
from app.models.interpretation import Interpretation
from app.schemas.interpretation import InterpretationCreate, InterpretationResponse, InterpretationUpdate

router = APIRouter()


@router.get("/compositions/{composition_id}/interpretations", response_model=list[InterpretationResponse])
def list_interpretations(composition_id: UUID, db: Session = Depends(get_db)):
    query = select(Interpretation).where(Interpretation.composition_id == composition_id)
    return db.scalars(query).all()


@router.post("/compositions/{composition_id}/interpretations", response_model=InterpretationResponse, status_code=201)
def create_interpretation(composition_id: UUID, data: InterpretationCreate, db: Session = Depends(get_db)):
    comp = db.get(Composition, composition_id)
    if not comp:
        raise HTTPException(404, "Composition not found")
    interpretation = Interpretation(composition_id=composition_id, **data.model_dump())
    db.add(interpretation)
    db.commit()
    db.refresh(interpretation)
    return interpretation


@router.put("/interpretations/{interpretation_id}", response_model=InterpretationResponse)
def update_interpretation(interpretation_id: UUID, data: InterpretationUpdate, db: Session = Depends(get_db)):
    interpretation = db.get(Interpretation, interpretation_id)
    if not interpretation:
        raise HTTPException(404, "Interpretation not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(interpretation, field, value)
    db.commit()
    db.refresh(interpretation)
    return interpretation


@router.delete("/interpretations/{interpretation_id}", status_code=204)
def delete_interpretation(interpretation_id: UUID, db: Session = Depends(get_db)):
    interpretation = db.get(Interpretation, interpretation_id)
    if not interpretation:
        raise HTTPException(404, "Interpretation not found")
    db.delete(interpretation)
    db.commit()
