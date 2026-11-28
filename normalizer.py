"""
indotools-nlp — Text Normalizer
Supports: Bahasa Indonesia (id), Hindi (hi), Bengali (bn)
"""

import re
import unicodedata
from typing import List, Optional


SLANG_ID = {
    "gak": "tidak", "ga": "tidak", "nggak": "tidak",
    "udah": "sudah", "udh": "sudah",
    "yg": "yang", "dgn": "dengan", "utk": "untuk",
    "tdk": "tidak", "blm": "belum", "sdh": "sudah",
    "krn": "karena", "klo": "kalau", "klu": "kalau",
    "lg": "lagi", "jg": "juga", "bgt": "banget",
    "hrs": "harus", "mau": "mau", "aja": "saja",
}

SLANG_HI = {
    "nhi": "नहीं", "hai": "है", "hain": "हैं",
    "kya": "क्या", "aur": "और", "bhi": "भी",
}


def normalize(
    text: str,
    lang: str = "id",
    lowercase: bool = True,
    remove_punctuation: bool = False,
    expand_slang: bool = True,
) -> str:
    """
    Normalize input text for the given language.

    Args:
        text: Raw input string
        lang: Language code ('id', 'hi', 'bn')
        lowercase: Convert to lowercase
        remove_punctuation: Strip punctuation marks
        expand_slang: Expand informal/slang abbreviations (id/hi only)

    Returns:
        Normalized string
    """
    if not isinstance(text, str):
        raise TypeError(f"Expected str, got {type(text).__name__}")

    # Unicode normalization
    text = unicodedata.normalize("NFC", text)

    # Lowercase
    if lowercase and lang in ("id", "en"):
        text = text.lower()

    # Strip extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", "", text)

    # Remove mentions and hashtags
    text = re.sub(r"@\w+|#\w+", "", text)

    # Expand slang
    if expand_slang:
        text = _expand_slang(text, lang)

    # Remove punctuation (optional)
    if remove_punctuation:
        text = re.sub(r"[^\w\s]", "", text)

    return text.strip()


def normalize_batch(texts: List[str], lang: str = "id", **kwargs) -> List[str]:
    """Normalize a list of strings."""
    return [normalize(t, lang=lang, **kwargs) for t in texts]


def _expand_slang(text: str, lang: str) -> str:
    slang_map = {
        "id": SLANG_ID,
        "hi": SLANG_HI,
    }.get(lang, {})

    tokens = text.split()
    expanded = [slang_map.get(tok, tok) for tok in tokens]
    return " ".join(expanded)
