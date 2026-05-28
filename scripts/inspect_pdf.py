#!/usr/bin/env python3
"""Inspect a PDF for literature-download validation."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _read_edges(path: Path) -> tuple[str, str]:
    with path.open("rb") as fh:
        head = fh.read(16)
        if path.stat().st_size > 64:
            fh.seek(-64, 2)
        else:
            fh.seek(0)
        tail = fh.read()
    return (
        head.decode("latin-1", errors="replace"),
        tail.decode("latin-1", errors="replace"),
    )


def inspect_with_pdfplumber(path: Path) -> dict:
    import pdfplumber

    image_count = 0
    first_page_text = ""
    with pdfplumber.open(str(path)) as pdf:
        page_count = len(pdf.pages)
        if page_count:
            first = pdf.pages[0]
            first_page_text = (first.extract_text() or "").replace("\n", " ").strip()
        for page in pdf.pages:
            image_count += len(page.images or [])
    return {
        "ok": True,
        "parser": "pdfplumber",
        "page_count": page_count,
        "first_page_text": first_page_text[:300],
        "image_count": image_count,
        "has_images": image_count > 0,
    }


def inspect_with_pymupdf(path: Path) -> dict:
    import fitz

    doc = fitz.open(str(path))
    try:
        image_count = 0
        first_page_text = ""
        if doc.page_count:
            first_page_text = doc.load_page(0).get_text("text").replace("\n", " ").strip()
        for page_index in range(doc.page_count):
            image_count += len(doc.load_page(page_index).get_images(full=True))
        return {
            "ok": True,
            "parser": "pymupdf",
            "page_count": doc.page_count,
            "first_page_text": first_page_text[:300],
            "image_count": image_count,
            "has_images": image_count > 0,
        }
    finally:
        doc.close()


def inspect_pdf(path: Path) -> dict:
    head, tail = _read_edges(path)
    base = {
        "path": str(path),
        "size_bytes": path.stat().st_size,
        "header": head[:8],
        "has_pdf_header": head.startswith("%PDF"),
        "has_eof_tail": "%%EOF" in tail,
    }

    errors: list[str] = []
    for fn in (inspect_with_pdfplumber, inspect_with_pymupdf):
        try:
            parsed = fn(path)
            parsed.update(base)
            return parsed
        except Exception as exc:  # pragma: no cover - intentionally broad fallback
            errors.append(f"{fn.__name__}: {exc}")

    base.update(
        {
            "ok": False,
            "parser": None,
            "page_count": None,
            "first_page_text": "",
            "image_count": None,
            "has_images": None,
            "errors": errors,
        }
    )
    return base


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Inspect a PDF for page count, first text, and embedded images.")
    parser.add_argument("pdf", help="Path to the PDF file")
    args = parser.parse_args(argv)

    path = Path(args.pdf).expanduser()
    if not path.exists():
        print(json.dumps({"ok": False, "path": str(path), "error": "file not found"}, ensure_ascii=False, indent=2))
        return 2
    if not path.is_file():
        print(json.dumps({"ok": False, "path": str(path), "error": "not a file"}, ensure_ascii=False, indent=2))
        return 2

    result = inspect_pdf(path)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
