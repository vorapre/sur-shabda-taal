from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.source import ExtractionStatus, Source, SourceType
from app.schemas.source import SourceResponse
from app.services.ocr import extract_text_from_image
from app.services.speech_to_text import extract_text_from_audio

router = APIRouter()


@router.post("/{source_id}/extract", response_model=SourceResponse)
def extract_text(source_id: UUID, language: str = "san", db: Session = Depends(get_db)):
    source = db.get(Source, source_id)
    if not source:
        raise HTTPException(404, "Source not found")
    if source.extraction_status == ExtractionStatus.completed:
        return source

    source.extraction_status = ExtractionStatus.processing
    db.commit()

    try:
        if source.type == SourceType.image:
            result = extract_text_from_image(source.file_path, language)
        elif source.type in (SourceType.audio, SourceType.video):
            result = extract_text_from_audio(source.file_path, language)
        elif source.type == SourceType.text:
            raise HTTPException(400, "Text sources don't need extraction")
        else:
            raise HTTPException(400, f"Unsupported source type: {source.type}")

        source.extracted_text = result["text"]
        source.extraction_metadata = result.get("metadata")
        source.extraction_status = ExtractionStatus.completed

    except HTTPException:
        raise
    except Exception as e:
        source.extraction_status = ExtractionStatus.failed
        source.extraction_metadata = {"error": str(e)}

    db.commit()
    db.refresh(source)
    return source
