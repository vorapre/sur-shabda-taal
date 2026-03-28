"""Service to scan composition text and create word occurrence records."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.composition import CompositionLine
from app.models.lexicon import Word, WordOccurrence


def link_words_in_composition(db: Session, composition_id: UUID) -> list[WordOccurrence]:
    """
    Scan all lines of a composition and create WordOccurrence records
    for any words found in the lexicon.

    This performs a simple exact-match lookup. For more sophisticated
    matching (root forms, sandhi splitting), this can be extended.
    """
    lines = db.scalars(
        select(CompositionLine)
        .where(CompositionLine.composition_id == composition_id)
        .order_by(CompositionLine.line_number)
    ).all()

    # Get all known words for fast lookup
    words = db.scalars(select(Word)).all()
    word_lookup: dict[str, Word] = {}
    for w in words:
        word_lookup[w.text.strip()] = w
        if w.root_form:
            word_lookup[w.root_form.strip()] = w

    # Also index word forms
    from app.models.lexicon import WordForm
    forms = db.scalars(select(WordForm)).all()
    form_lookup: dict[str, tuple[Word, WordForm]] = {}
    for f in forms:
        word = db.get(Word, f.word_id)
        if word:
            form_lookup[f.form_text.strip()] = (word, f)

    created = []
    for line in lines:
        tokens = line.text.split()
        for position, token in enumerate(tokens, 1):
            clean = token.strip("।॥,;.!?\"'()[]{}|")
            if not clean:
                continue

            word = word_lookup.get(clean)
            word_form = None
            if not word and clean in form_lookup:
                word, word_form_obj = form_lookup[clean]
                word_form = word_form_obj

            if word:
                # Check if occurrence already exists
                existing = db.scalar(
                    select(WordOccurrence).where(
                        WordOccurrence.word_id == word.id,
                        WordOccurrence.composition_id == composition_id,
                        WordOccurrence.line_number == line.line_number,
                        WordOccurrence.position == position,
                    )
                )
                if not existing:
                    occ = WordOccurrence(
                        word_id=word.id,
                        word_form_id=word_form.id if word_form else None,
                        composition_id=composition_id,
                        line_number=line.line_number,
                        position=position,
                        form=clean,
                    )
                    db.add(occ)
                    created.append(occ)

    db.commit()
    return created
