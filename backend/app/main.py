from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import (
    compositions,
    extraction,
    interpretations,
    lexicon,
    musical,
    sources,
    translations,
    transliteration,
)

app = FastAPI(
    title="Sur Shabda Taal",
    description="Track Indic texts — translations, interpretations, and musical presentations",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(compositions.router, prefix="/api/compositions", tags=["compositions"])
app.include_router(translations.router, prefix="/api", tags=["translations"])
app.include_router(interpretations.router, prefix="/api", tags=["interpretations"])
app.include_router(lexicon.router, prefix="/api/words", tags=["lexicon"])
app.include_router(musical.router, prefix="/api", tags=["musical"])
app.include_router(sources.router, prefix="/api/sources", tags=["sources"])
app.include_router(extraction.router, prefix="/api/sources", tags=["extraction"])
app.include_router(transliteration.router, prefix="/api", tags=["transliteration"])


@app.on_event("startup")
def on_startup():
    from app.database import SessionLocal
    from app.seed import seed_database

    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()


@app.get("/api/health")
def health_check():
    return {"status": "ok"}


@app.get("/api/languages")
def list_languages():
    from app.database import SessionLocal
    from app.models.language import Language

    db = SessionLocal()
    try:
        return db.query(Language).order_by(Language.name).all()
    finally:
        db.close()


@app.get("/api/scripts")
def list_scripts():
    from app.database import SessionLocal
    from app.models.language import Script

    db = SessionLocal()
    try:
        return db.query(Script).order_by(Script.name).all()
    finally:
        db.close()
