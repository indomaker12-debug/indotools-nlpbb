"""
indotools-nlp — Claude API Integration Layer
For tasks beyond lexicon-based processing.
Requires ANTHROPIC_API_KEY env variable.
"""

import os
import json
from typing import Optional, Dict, Any


def _get_client():
    try:
        import anthropic
        return anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    except ImportError:
        raise ImportError("anthropic package required: pip install anthropic")
    except KeyError:
        raise EnvironmentError("ANTHROPIC_API_KEY not set")


def analyze(
    text: str,
    task: str = "summarize",
    lang: str = "id",
    extra_instructions: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Use Claude to perform advanced NLP tasks.

    Args:
        text: Input text
        task: 'summarize' | 'classify' | 'extract_entities' | 'translate'
        lang: Source language code
        extra_instructions: Optional additional prompt instructions

    Returns:
        dict with 'result' key and task-specific fields
    """
    client = _get_client()

    task_prompts = {
        "summarize": f"Summarize the following {lang} text in 2-3 sentences. Return JSON: {{\"summary\": \"...\"}}",
        "classify":  f"Classify the topic of the following {lang} text. Return JSON: {{\"category\": \"...\", \"confidence\": 0.0}}",
        "extract_entities": f"Extract named entities from the following {lang} text. Return JSON: {{\"entities\": [{{\"text\": \"...\", \"type\": \"...\"}}]}}",
        "translate": f"Translate the following {lang} text to English. Return JSON: {{\"translation\": \"...\"}}",
    }

    system = task_prompts.get(task, task_prompts["summarize"])
    if extra_instructions:
        system += f"\n{extra_instructions}"

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        system=system,
        messages=[{"role": "user", "content": text}],
    )

    raw = response.content[0].text.strip()

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"result": raw}


def translate(text: str, source_lang: str = "id", target_lang: str = "en") -> str:
    """Shorthand for translation task."""
    result = analyze(text, task="translate", lang=source_lang)
    return result.get("translation", result.get("result", ""))


def extract_entities(text: str, lang: str = "id") -> list:
    """Shorthand for entity extraction."""
    result = analyze(text, task="extract_entities", lang=lang)
    return result.get("entities", [])
