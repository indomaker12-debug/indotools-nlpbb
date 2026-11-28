# indotools-nlp

> Open-source NLP toolkit for Bahasa Indonesia and low-resource South/Southeast Asian languages.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## Why this exists

Most NLP libraries are built for English. Bahasa Indonesia, Hindi, Bengali, Tamil — they get scraps. indotools-nlp fills that gap: a lightweight, modular, dependency-minimal toolkit that actually works for these languages without requiring a PhD or a GPU cluster.

Built for developers. Not researchers. Not corporations.

---

## Features

- Text normalization for Bahasa Indonesia, Hindi, and Bengali
- Tokenizer that handles mixed-script input (latin + non-latin)
- Stopword filtering with regional dialect support
- Lightweight sentiment scoring (no model downloads)
- Claude API integration layer for advanced understanding tasks
- CLI tool for quick pipeline use

---

## Install

```bash
pip install indotools-nlp
```

Or from source:

```bash
git clone https://github.com/indomaker12/indotools-nlp
cd indotools-nlp
pip install -e .
```

---

## Quick Start

```python
from indotools import normalize, tokenize, sentiment

text = "Aplikasi ini sangat bagus dan mudah digunakan!"

tokens = tokenize(text, lang="id")
clean  = normalize(tokens)
score  = sentiment(clean, lang="id")

print(score)  # {"label": "positive", "score": 0.87}
```

---

## CLI

```bash
indotools normalize --lang id --input "teks kamu di sini"
indotools sentiment --lang hi --input "यह बहुत अच्छा है"
```

---

## Supported Languages

| Language   | Code | Normalize | Tokenize | Sentiment |
|------------|------|-----------|----------|-----------|
| Indonesian | `id` | ✅        | ✅       | ✅        |
| Hindi      | `hi` | ✅        | ✅       | ⚠️ beta   |
| Bengali    | `bn` | ✅        | ✅       | ⚠️ beta   |
| Tamil      | `ta` | 🔜        | ✅       | 🔜        |

---

## Project Structure

```
indotools-nlp/
├── src/
│   ├── normalizer.py
│   ├── tokenizer.py
│   ├── sentiment.py
│   ├── stopwords/
│   └── claude_layer.py
├── tests/
├── examples/
├── docs/
├── CLI.md
├── CONTRIBUTING.md
└── README.md
```

---

## Contributing

PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).  
If you speak a language this toolkit doesn't support yet — open an issue. That's exactly why this exists.

---

## License

MIT — free forever. No strings.

---

## Maintainer

Solo-maintained. No company. No funding. Just filling a gap that needed filling.  
Contact: indomaker12@gmail.com
