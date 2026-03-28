"""Seed the database with initial data: languages, scripts, transliteration schemes, common ragas, and taals."""

from sqlalchemy.orm import Session

from app.models.language import Language, Script
from app.models.musical import Raga, Taal
from app.models.transliteration import TransliterationScheme
from app.services.transliteration import BUILTIN_SCHEMES

LANGUAGES = [
    {"name": "Sanskrit", "code": "sa"},
    {"name": "Hindi", "code": "hi"},
    {"name": "Tamil", "code": "ta"},
    {"name": "Telugu", "code": "te"},
    {"name": "Bengali", "code": "bn"},
    {"name": "Kannada", "code": "kn"},
    {"name": "Malayalam", "code": "ml"},
    {"name": "Gujarati", "code": "gu"},
    {"name": "Punjabi", "code": "pa"},
    {"name": "Marathi", "code": "mr"},
    {"name": "Oriya", "code": "or"},
    {"name": "English", "code": "en"},
]

SCRIPTS = [
    {"name": "Devanagari", "code": "Deva"},
    {"name": "Tamil", "code": "Taml"},
    {"name": "Telugu", "code": "Telu"},
    {"name": "Bengali", "code": "Beng"},
    {"name": "Kannada", "code": "Knda"},
    {"name": "Malayalam", "code": "Mlym"},
    {"name": "Gujarati", "code": "Gujr"},
    {"name": "Gurmukhi", "code": "Guru"},
    {"name": "Oriya", "code": "Orya"},
    {"name": "Latin (IAST)", "code": "Latn"},
]

RAGAS = [
    {
        "name": "Bhairavi",
        "name_devanagari": "भैरवी",
        "thaat": "Bhairavi",
        "arohana": "S r g M P d n Ṡ",
        "avarohana": "Ṡ n d P M g r S",
        "vadi": "M",
        "samvadi": "S",
        "time_of_day": "morning",
        "rasa": "karuna (compassion), bhakti (devotion)",
        "description": "One of the most popular ragas, often used for concluding a concert. Evokes deep emotion and devotion.",
    },
    {
        "name": "Yaman",
        "name_devanagari": "यमन",
        "thaat": "Kalyan",
        "arohana": "Ṇ R G M# P D N Ṡ",
        "avarohana": "Ṡ N D P M# G R S",
        "vadi": "G",
        "samvadi": "N",
        "time_of_day": "evening (first prahar of night)",
        "rasa": "shringara (romance), shanta (peace)",
        "description": "A foundational evening raga with a serene and romantic mood. Often the first raga taught to students.",
    },
    {
        "name": "Malkauns",
        "name_devanagari": "मालकौंस",
        "thaat": "Bhairavi",
        "arohana": "S g M d n Ṡ",
        "avarohana": "Ṡ n d M g S",
        "vadi": "M",
        "samvadi": "S",
        "time_of_day": "late night",
        "rasa": "veera (heroic), gambhira (serious)",
        "description": "A pentatonic raga of great depth and gravity. Associated with meditation and devotion.",
    },
    {
        "name": "Darbari Kanada",
        "name_devanagari": "दरबारी कानड़ा",
        "thaat": "Asavari",
        "arohana": "S R g M P d n S",
        "avarohana": "Ṡ n d P M g R S",
        "vadi": "R",
        "samvadi": "P",
        "time_of_day": "late night",
        "rasa": "gambhira (serious), veera (heroic)",
        "description": "A majestic raga associated with the court of Akbar. Requires slow, elaborate treatment.",
    },
    {
        "name": "Bhimpalasi",
        "name_devanagari": "भीमपलासी",
        "thaat": "Kafi",
        "arohana": "S g M P n Ṡ",
        "avarohana": "Ṡ n D P M g R S",
        "vadi": "M",
        "samvadi": "S",
        "time_of_day": "afternoon",
        "rasa": "shringara (romance), karuna (pathos)",
        "description": "A popular afternoon raga expressing longing and tenderness.",
    },
    {
        "name": "Todi",
        "name_devanagari": "तोड़ी",
        "thaat": "Todi",
        "arohana": "S r g M# P d N Ṡ",
        "avarohana": "Ṡ N d P M# g r S",
        "vadi": "d",
        "samvadi": "g",
        "time_of_day": "morning (second prahar)",
        "rasa": "karuna (pathos), viraha (separation)",
        "description": "A morning raga of great beauty and pathos. One of the six principal ragas in the raga-ragini system.",
    },
]

TAALS = [
    {
        "name": "Teentaal",
        "name_devanagari": "तीनताल",
        "beats": 16,
        "divisions": [4, 4, 4, 4],
        "sam": 1,
        "khali": 9,
        "bols": "dha dhin dhin dha | dha dhin dhin dha | dha tin tin ta | ta dhin dhin dha",
        "theka": "dha dhin dhin dha | dha dhin dhin dha | dha tin tin ta | ta dhin dhin dha",
        "description": "The most common taal in Hindustani music. 16 beats divided into 4 vibhags of 4 beats each.",
    },
    {
        "name": "Jhaptaal",
        "name_devanagari": "झपताल",
        "beats": 10,
        "divisions": [2, 3, 2, 3],
        "sam": 1,
        "khali": 6,
        "bols": "dhi na | dhi dhi na | ti na | dhi dhi na",
        "theka": "dhi na | dhi dhi na | ti na | dhi dhi na",
        "description": "A 10-beat taal commonly used in khayal and instrumental music.",
    },
    {
        "name": "Ektaal",
        "name_devanagari": "एकताल",
        "beats": 12,
        "divisions": [2, 2, 2, 2, 2, 2],
        "sam": 1,
        "khali": 3,
        "bols": "dhin dhin | dhage tirakita | tu na | kat ta | dhage tirakita | dhi na",
        "theka": "dhin dhin | dhage tirakita | tu na | kat ta | dhage tirakita | dhi na",
        "description": "A 12-beat taal used extensively in vilambit (slow) khayal.",
    },
    {
        "name": "Rupak",
        "name_devanagari": "रूपक",
        "beats": 7,
        "divisions": [3, 2, 2],
        "sam": 1,
        "khali": 1,
        "bols": "tin tin na | dhi na | dhi na",
        "theka": "tin tin na | dhi na | dhi na",
        "description": "A 7-beat taal where sam and khali coincide. Unique asymmetric feel.",
    },
    {
        "name": "Dadra",
        "name_devanagari": "दादरा",
        "beats": 6,
        "divisions": [3, 3],
        "sam": 1,
        "khali": 4,
        "bols": "dha dhi na | na ti na",
        "theka": "dha dhi na | na ti na",
        "description": "A light 6-beat taal used in semi-classical and devotional music.",
    },
    {
        "name": "Keherwa",
        "name_devanagari": "कहरवा",
        "beats": 8,
        "divisions": [4, 4],
        "sam": 1,
        "khali": 5,
        "bols": "dha ge na ti | na ka dhi na",
        "theka": "dha ge na ti | na ka dhi na",
        "description": "An 8-beat taal popular in bhajans, ghazals, and folk music.",
    },
]


def seed_database(db: Session):
    """Seed the database with initial reference data."""
    # Languages
    for lang_data in LANGUAGES:
        existing = db.query(Language).filter_by(code=lang_data["code"]).first()
        if not existing:
            db.add(Language(**lang_data))

    # Scripts
    for script_data in SCRIPTS:
        existing = db.query(Script).filter_by(code=script_data["code"]).first()
        if not existing:
            db.add(Script(**script_data))

    # Transliteration schemes
    for scheme_data in BUILTIN_SCHEMES:
        existing = db.query(TransliterationScheme).filter_by(code=scheme_data["code"]).first()
        if not existing:
            db.add(TransliterationScheme(
                name=scheme_data["name"],
                code=scheme_data["code"],
                is_builtin=True,
                description=scheme_data["description"],
            ))

    # Ragas
    for raga_data in RAGAS:
        existing = db.query(Raga).filter_by(name=raga_data["name"]).first()
        if not existing:
            db.add(Raga(**raga_data))

    # Taals
    for taal_data in TAALS:
        existing = db.query(Taal).filter_by(name=taal_data["name"]).first()
        if not existing:
            db.add(Taal(**taal_data))

    db.commit()
