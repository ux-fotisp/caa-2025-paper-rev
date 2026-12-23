#!/usr/bin/env python3
"""Extract a paragraph-indexed Markdown mirror from a Word document."""

import argparse
import os
import re
import sys
from pathlib import Path

try:
    from docx import Document
except ImportError:
    print("python-docx is required; install it with: python -m pip install -r requirements.txt", file=sys.stderr)
    raise SystemExit(1)


WORD_RE = re.compile(r"\b[\w’'-]+\b", re.UNICODE)


def word_count(text):
    return len(WORD_RE.findall(text))


def markdown_cell(text):
    return " ".join(text.split()).replace("|", r"\|")


def table_to_markdown(table):
    rows = [[markdown_cell(cell.text) for cell in row.cells] for row in table.rows]
    if not rows:
        return []
    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]
    output = [
        "| " + " | ".join(rows[0]) + " |",
        "| " + " | ".join(["---"] * width) + " |",
    ]
    output.extend("| " + " | ".join(row) + " |" for row in rows[1:])
    return output


def extract(input_path, output_path):
    document = Document(input_path)
    lines = ["# Manuscript mirror", ""]
    count_text = []
    heading_warnings = []
    paragraph_id = 0

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()
        if not text:
            continue
        paragraph_id += 1
        heading_text = text
        style_name = paragraph.style.name.lower() if paragraph.style else ""
        if style_name.startswith(("heading", "title", "subtitle")):
            match = re.match(r"heading\s*(\d+)", style_name)
            level = int(match.group(1)) if match else 1
            text = f"{'#' * min(level, 6)} {text}"
        lines.append(f"[P{paragraph_id:03d}] {text}")
        lines.append("")
        count_text.append(text)
        if paragraph.style and paragraph.style.name.lower().startswith(("heading", "title", "subtitle")):
            if len(heading_text) >= 75:
                heading_warnings.append((paragraph_id, len(heading_text), heading_text))

    for table_number, table in enumerate(document.tables, start=1):
        lines.append(f"## Table {table_number}")
        lines.append("")
        lines.extend(table_to_markdown(table))
        lines.append("")
        count_text.extend(cell.text for row in table.rows for cell in row.cells)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    total_words = word_count("\n".join(count_text))
    print(f"Extracted {paragraph_id} paragraphs and {len(document.tables)} tables to {output_path}")
    print(f"Total word count: {total_words}")
    if heading_warnings:
        print("Headings at least 75 characters:")
        for number, length, text in heading_warnings:
            print(f"  [P{number:03d}] {length} characters: {text}")
    else:
        print("No headings at least 75 characters.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("inputs/original_submitted.docx"),
        help="source DOCX (never modified)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working/manuscript_mirror.md"),
        help="destination Markdown mirror",
    )
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"input DOCX not found: {args.input}")
    if args.output.resolve() == args.input.resolve() or (
        args.output.exists() and os.path.samefile(args.output, args.input)
    ):
        parser.error("output must not overwrite the input DOCX")
    extract(args.input, args.output)


if __name__ == "__main__":
    main()
