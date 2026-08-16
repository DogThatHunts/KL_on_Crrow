#!/usr/bin/env python3
"""Convert Crrow777 Radio transcript PDFs to clean Markdown."""

import subprocess
import re
from pathlib import Path

ROOT = Path("/Users/edward/Projects/kl/KL_on_Crrow/transcripts")
PDFS = sorted(ROOT.glob("*.pdf"), key=lambda p: p.stem)


def pdf_to_text(pdf_path: Path) -> str:
    result = subprocess.run(
        ["pdftotext", str(pdf_path), "-"],
        capture_output=True,
        text=True,
    )
    result.check_returncode()
    return result.stdout


def clean_transcript(text: str) -> str:
    # Replace form-feed characters with a space so page-break continuation lines
    # flow into the previous paragraph instead of creating false paragraph breaks.
    text = text.replace("\f", " ")

    lines = text.splitlines()
    paragraphs = []
    prev_blank = False

    for line in lines:
        stripped = line.strip()

        # Skip standalone page numbers (e.g., "1", "46")
        if re.fullmatch(r"\d+", stripped):
            continue

        # Convert asterisk-only separator lines to a Markdown horizontal rule
        if re.fullmatch(r"[\s*]+", stripped) and "*" in stripped:
            paragraphs.append("---")
            prev_blank = False
            continue

        # Speaker lines always start a new paragraph
        if re.match(r">>\w+:", stripped):
            paragraphs.append(stripped)
            prev_blank = False
            continue

        # Blank lines signal a paragraph break but are not stored
        if not stripped:
            prev_blank = True
            continue

        # Non-speaker text: start a new paragraph after a blank line,
        # otherwise continue the current paragraph.
        # If the line starts with a lowercase letter after a blank, it's
        # almost certainly a page-break continuation — join it back.
        if prev_blank and stripped[0].islower() and paragraphs:
            paragraphs[-1] = paragraphs[-1] + " " + stripped
        elif prev_blank or not paragraphs:
            paragraphs.append(stripped)
        else:
            paragraphs[-1] = paragraphs[-1] + " " + stripped
        prev_blank = False

    return "\n\n".join(paragraphs) + "\n"


def main():
    for pdf in PDFS:
        md_path = pdf.with_suffix(".md")
        raw = pdf_to_text(pdf)
        cleaned = clean_transcript(raw)
        md_path.write_text(cleaned, encoding="utf-8")
        print(f"Wrote {md_path.name}")


if __name__ == "__main__":
    main()
