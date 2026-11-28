"""
indotools-nlp — CLI
Usage:
  indotools normalize --lang id --input "teks kamu"
  indotools sentiment --lang id --input "ini bagus banget"
  indotools tokenize  --lang hi --input "यह बहुत अच्छा है"
"""

import argparse
import json
import sys

from normalizer import normalize
from tokenizer import tokenize
from sentiment import sentiment


def main():
    parser = argparse.ArgumentParser(
        prog="indotools",
        description="NLP toolkit for Bahasa Indonesia and South/Southeast Asian languages",
    )
    parser.add_argument("command", choices=["normalize", "tokenize", "sentiment"])
    parser.add_argument("--lang", default="id", help="Language code: id, hi, bn")
    parser.add_argument("--input", required=True, help="Input text")
    parser.add_argument("--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    if args.command == "normalize":
        result = normalize(args.input, lang=args.lang)
        if args.json:
            print(json.dumps({"result": result}))
        else:
            print(result)

    elif args.command == "tokenize":
        result = tokenize(args.input, lang=args.lang)
        if args.json:
            print(json.dumps({"tokens": result}))
        else:
            print(" | ".join(result))

    elif args.command == "sentiment":
        result = sentiment(args.input, lang=args.lang)
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
