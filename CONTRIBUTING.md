# Contributing to indotools-nlp

First off — thanks. This project exists because the gap exists, and closing it takes more than one person.

## What we need most

- Lexicon expansions (more slang, regional dialects, formal variants)
- New language support (Tamil, Javanese, Sundanese, Urdu, Punjabi)
- Better sentiment coverage
- Real-world test cases
- Docs in Bahasa Indonesia, Hindi, Bengali

## How to contribute

1. Fork the repo
2. Create a branch: `git checkout -b feature/your-thing`
3. Make your changes
4. Run tests: `python tests/test_core.py`
5. Open a PR — describe what you changed and why

## Code style

- Python 3.8+ compatible
- No external dependencies in core modules (keep it installable anywhere)
- Functions documented with docstrings
- Tests live in `/tests`

## Adding a language

1. Add lexicon in `src/sentiment.py` → `LEXICONS` dict
2. Add slang map in `src/normalizer.py` → `SLANG_*` dict
3. Add tokenizer branch in `src/tokenizer.py` → `tokenize()`
4. Add tests in `tests/test_core.py`
5. Update the language table in `README.md`

## Issues

Open one. Even rough notes are useful. If you found a bug, a gap, or a language this should support — say so.
