"""OCR service for extracting text from images containing Indic scripts."""


# Language codes for Tesseract
TESSERACT_LANGS = {
    "san": "san",     # Sanskrit
    "hin": "hin",     # Hindi
    "tam": "tam",     # Tamil
    "tel": "tel",     # Telugu
    "ben": "ben",     # Bengali
    "kan": "kan",     # Kannada
    "mal": "mal",     # Malayalam
    "guj": "guj",     # Gujarati
    "pan": "pan",     # Punjabi (Gurmukhi)
    "ori": "ori",     # Oriya
    "eng": "eng",     # English
}


def extract_text_from_image(file_path: str, language: str = "san") -> dict:
    """
    Extract text from an image using OCR.

    Args:
        file_path: Path to the image file
        language: Language code (e.g., 'san' for Sanskrit, 'hin' for Hindi)

    Returns:
        dict with 'text' and optional 'metadata'
    """
    try:
        import pytesseract
        from PIL import Image
    except ImportError:
        raise RuntimeError(
            "OCR dependencies not installed. Install with: "
            "pip install pytesseract Pillow && sudo apt-get install tesseract-ocr tesseract-ocr-san"
        )

    lang_code = TESSERACT_LANGS.get(language, language)
    image = Image.open(file_path)

    # Extract text with confidence data
    data = pytesseract.image_to_data(image, lang=lang_code, output_type=pytesseract.Output.DICT)
    text = pytesseract.image_to_string(image, lang=lang_code)

    # Calculate average confidence
    confidences = [int(c) for c in data["conf"] if int(c) > 0]
    avg_confidence = sum(confidences) / len(confidences) if confidences else 0

    return {
        "text": text.strip(),
        "metadata": {
            "language": lang_code,
            "confidence": round(avg_confidence, 2),
            "word_count": len([w for w in data["text"] if w.strip()]),
        },
    }
