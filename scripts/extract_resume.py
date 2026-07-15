#!/usr/bin/env python3
"""Extract plain text from PDF, DOCX, Markdown, or text resume files."""

import argparse
import json
import sys
from pathlib import Path


def extract(path: Path) -> dict:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError("Install pypdf or use the bundled PDF runtime.") from exc
        reader = PdfReader(str(path))
        pages = [page.extract_text() or "" for page in reader.pages]
        return {"path": str(path), "type": "pdf", "pages": len(pages), "text": "\n\n".join(pages)}
    if suffix == ".docx":
        try:
            from docx import Document
        except ImportError as exc:
            raise RuntimeError("Install python-docx or use the bundled document runtime.") from exc
        document = Document(str(path))
        text = "\n".join(p.text for p in document.paragraphs)
        return {"path": str(path), "type": "docx", "pages": None, "text": text}
    if suffix in {".md", ".markdown", ".txt"}:
        return {"path": str(path), "type": suffix[1:], "pages": None, "text": path.read_text(encoding="utf-8")}
    raise RuntimeError(f"Unsupported resume format: {suffix or '<none>'}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()
    if not args.path.is_file():
        parser.error(f"Resume file does not exist: {args.path}")
    try:
        result = extract(args.path)
    except (OSError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.as_json else result["text"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

