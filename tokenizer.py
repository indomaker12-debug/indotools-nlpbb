"""
indotools-nlp — Tokenizer
Handles mixed-script input (latin + devanagari + bengali script)
"""

import re
from typing import List


SCRIPT_RANGES = {
    "devanagari": r"[\u0900-\u097F]+",
    "bengali":    r"[\u0980-\u09FF]+",
    "latin":      r"[a-zA-Z]+",
    "digits":     r"\d+",
}


def tokenize(
    text: str,
    lang: str = "id",
    keep_punctuation: bool = False,
    split_mixed: bool = True,
) -> List[str]:
    """
    Tokenize text. Handles latin and non-latin scripts.

    Args:
        text: Input string
        lang: Language code
        keep_punctuation: Whether to include punctuation tokens
        split_mixed: Split tokens that mix scripts

    Returns:
        List of token strings
    """
    if not text or not text.strip():
        return []

    if lang == "id":
        return _tokenize_latin(text, keep_punctuation)
    elif lang in ("hi",):
        return _tokenize_devanagari(text, keep_punctuation, split_mixed)
    elif lang == "bn":
        return _tokenize_bengali(text, keep_punctuation, split_mixed)
    else:
        return _tokenize_latin(text, keep_punctuation)


def _tokenize_latin(text: str, keep_punctuation: bool) -> List[str]:
    if keep_punctuation:
        pattern = r"\w+|[^\w\s]"
    else:
        pattern = r"\w+"
    return re.findall(pattern, text)


def _tokenize_devanagari(text: str, keep_punctuation: bool, split_mixed: bool) -> List[str]:
    pattern = r"[\u0900-\u097F]+|[a-zA-Z]+|\d+"
    if keep_punctuation:
        pattern += r"|[^\w\s]"
    tokens = re.findall(pattern, text)
    return tokens


def _tokenize_bengali(text: str, keep_punctuation: bool, split_mixed: bool) -> List[str]:
    pattern = r"[\u0980-\u09FF]+|[a-zA-Z]+|\d+"
    if keep_punctuation:
        pattern += r"|[^\w\s]"
    tokens = re.findall(pattern, text)
    return tokens


def detokenize(tokens: List[str], lang: str = "id") -> str:
    """Rejoin tokens into a string."""
    return " ".join(tokens)
