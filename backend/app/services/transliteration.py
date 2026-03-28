"""Transliteration engine using indic-transliteration library."""

from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

# Map our scheme codes to indic-transliteration constants
SCHEME_MAP = {
    "devanagari": sanscript.DEVANAGARI,
    "iast": sanscript.IAST,
    "itrans": sanscript.ITRANS,
    "hk": sanscript.HK,
    "slp1": sanscript.SLP1,
    "kolkata": sanscript.KOLKATA,
    "velthuis": sanscript.VELTHUIS,
    "tamil": sanscript.TAMIL,
    "telugu": sanscript.TELUGU,
    "kannada": sanscript.KANNADA,
    "malayalam": sanscript.MALAYALAM,
    "bengali": sanscript.BENGALI,
    "gujarati": sanscript.GUJARATI,
    "gurmukhi": sanscript.GURMUKHI,
    "oriya": sanscript.ORIYA,
}

BUILTIN_SCHEMES = [
    {"name": "Devanagari", "code": "devanagari", "description": "Devanagari script (देवनागरी)"},
    {"name": "IAST", "code": "iast", "description": "International Alphabet of Sanskrit Transliteration"},
    {"name": "ITRANS", "code": "itrans", "description": "Indian Languages Transliteration"},
    {"name": "Harvard-Kyoto", "code": "hk", "description": "Harvard-Kyoto transliteration scheme"},
    {"name": "SLP1", "code": "slp1", "description": "Sanskrit Library Phonetic Basic encoding"},
    {"name": "Kolkata", "code": "kolkata", "description": "National Library at Kolkata romanisation"},
    {"name": "Velthuis", "code": "velthuis", "description": "Velthuis transliteration scheme"},
    {"name": "Tamil", "code": "tamil", "description": "Tamil script (தமிழ்)"},
    {"name": "Telugu", "code": "telugu", "description": "Telugu script (తెలుగు)"},
    {"name": "Kannada", "code": "kannada", "description": "Kannada script (ಕನ್ನಡ)"},
    {"name": "Malayalam", "code": "malayalam", "description": "Malayalam script (മലയാളം)"},
    {"name": "Bengali", "code": "bengali", "description": "Bengali script (বাংলা)"},
    {"name": "Gujarati", "code": "gujarati", "description": "Gujarati script (ગુજરાતી)"},
    {"name": "Gurmukhi", "code": "gurmukhi", "description": "Gurmukhi script (ਗੁਰਮੁਖੀ)"},
    {"name": "Oriya", "code": "oriya", "description": "Oriya script (ଓଡ଼ିଆ)"},
]


def transliterate_text(text: str, source_scheme: str, target_scheme: str) -> str:
    """Transliterate text from one scheme to another."""
    source = SCHEME_MAP.get(source_scheme.lower())
    target = SCHEME_MAP.get(target_scheme.lower())

    if not source:
        raise ValueError(f"Unknown source scheme: {source_scheme}. Available: {list(SCHEME_MAP.keys())}")
    if not target:
        raise ValueError(f"Unknown target scheme: {target_scheme}. Available: {list(SCHEME_MAP.keys())}")

    return transliterate(text, source, target)
