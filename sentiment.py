"""
indotools-nlp — Lightweight Sentiment Scorer
No model downloads. Lexicon-based. Fast.
"""

from typing import Dict, List


LEXICON_ID = {
    "bagus": 1, "baik": 1, "senang": 1, "suka": 1, "indah": 1,
    "hebat": 1, "luar biasa": 1, "mantap": 1, "keren": 1,
    "mudah": 0.5, "cepat": 0.5, "membantu": 0.8,
    "buruk": -1, "jelek": -1, "susah": -0.7, "sulit": -0.7,
    "lambat": -0.5, "rusak": -1, "gagal": -1, "kecewa": -1,
    "tidak": -0.3, "bukan": -0.3, "jangan": -0.4,
}

LEXICON_HI = {
    "अच्छा": 1, "बढ़िया": 1, "खुश": 1, "सुंदर": 1,
    "बुरा": -1, "खराब": -1, "दुखी": -1, "मुश्किल": -0.7,
    "नहीं": -0.3, "मत": -0.4,
}

LEXICONS = {
    "id": LEXICON_ID,
    "hi": LEXICON_HI,
}


def sentiment(
    text: str,
    lang: str = "id",
) -> Dict:
    """
    Score sentiment of input text.

    Args:
        text: Normalized input string or list of tokens
        lang: Language code

    Returns:
        dict with keys: label, score, raw
    """
    lexicon = LEXICONS.get(lang, LEXICON_ID)

    if isinstance(text, list):
        tokens = text
    else:
        tokens = text.lower().split()

    raw_score = 0.0
    matched = 0

    for token in tokens:
        if token in lexicon:
            raw_score += lexicon[token]
            matched += 1

    if matched == 0:
        return {"label": "neutral", "score": 0.0, "raw": 0.0}

    normalized = raw_score / max(len(tokens), 1)

    if normalized > 0.1:
        label = "positive"
    elif normalized < -0.1:
        label = "negative"
    else:
        label = "neutral"

    return {
        "label": label,
        "score": round(abs(normalized), 4),
        "raw": round(raw_score, 4),
    }


def sentiment_batch(texts: List[str], lang: str = "id") -> List[Dict]:
    return [sentiment(t, lang=lang) for t in texts]
