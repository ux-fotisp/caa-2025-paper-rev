#!/usr/bin/env python3
"""Export finalized Markdown to a DOCX and verify its word count."""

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
PARAGRAPH_ID_RE = re.compile(r"^\[P\d+\]\s*")


def clean_inline(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"(\*\*|__|\*|_|`)", "", text)


def parse_table_row(line):
    return [clean_inline(cell.strip()) for cell in line.strip().strip("|").split("|")]


def export_markdown(markdown_path, output_path):
    lines = markdown_path.read_text(encoding="utf-8").splitlines()
    document = Document()
    index = 0

    while index < len(lines):
        line = lines[index].strip()
        if not line:
            index += 1
            continue
        if line.startswith("|") and index + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|?\s*$", lines[index + 1]):
            headers = parse_table_row(line)
            index += 2
            rows = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                rows.append(parse_table_row(lines[index]))
                index += 1
            table = document.add_table(rows=1, cols=max(1, len(headers)))
            table.style = "Table Grid"
            for column, value in enumerate(headers):
                table.rows[0].cells[column].text = value
            for row in rows:
                cells = table.add_row().cells
                for column, value in enumerate(row[:len(cells)]):
                    cells[column].text = value
                for column in range(len(row), len(cells)):
                    cells[column].text = ""
            continue
        line = PARAGRAPH_ID_RE.sub("", line)
        if line.startswith("#"):
            heading = line.lstrip("#").strip()
            level = len(line) - len(line.lstrip("#"))
            document.add_heading(clean_inline(heading), level=min(level, 9))
        elif line.startswith(("- ", "* ", "+ ")):
            document.add_paragraph(clean_inline(line[2:]), style="List Bullet")
        elif re.match(r"^\d+[.)]\s+", line):
            document.add_paragraph(clean_inline(re.sub(r"^\d+[.)]\s+", "", line)), style="List Number")
        else:
            document.add_paragraph(clean_inline(line))
        index += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    document.save(output_path)
    return document


def document_word_count(document):
    parts = [paragraph.text for paragraph in document.paragraphs]
    parts.extend(cell.text for table in document.tables for row in table.rows for cell in row.cells)
    return len(WORD_RE.findall("\n".join(parts)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "markdown",
        nargs="?",
        type=Path,
        default=Path("working/finalized_manuscript.md"),
        help="finalized Markdown manuscript",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("working/revised_manuscript.docx"),
        help="destination DOCX",
    )
    parser.add_argument("--max-words", type=int, default=5000, help="maximum allowed word count")
    args = parser.parse_args()
    if args.max_words < 1:
        parser.error("--max-words must be positive")
    if not args.markdown.is_file():
        parser.error(f"Markdown manuscript not found: {args.markdown}")
    source_docx = Path(__file__).resolve().parents[1] / "inputs/original_submitted.docx"
    if args.output.resolve() == source_docx.resolve() or (
        source_docx.is_file() and args.output.exists() and os.path.samefile(args.output, source_docx)
    ):
        parser.error("output must not overwrite inputs/original_submitted.docx")

    document = export_markdown(args.markdown, args.output)
    total_words = document_word_count(document)
    print(f"Exported revised manuscript to {args.output}")
    print(f"Final word count: {total_words}")
    if total_words > args.max_words:
        print(f"Error: manuscript exceeds the {args.max_words}-word limit.", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
