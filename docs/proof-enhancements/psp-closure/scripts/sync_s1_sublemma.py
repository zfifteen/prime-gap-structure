#!/usr/bin/env python3
"""Synchronize both audit excerpts. Exit 2 after edits, 0 if current."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROOF = HERE.parents[3] / "PROOF.md"
README = HERE.parent / "README.md"
CANON = HERE.parent / "s1-sublemma-4c2.md"
BEGIN = "<!-- BEGIN S1-SUBLEMMA-4C2 -->"
END = "<!-- END S1-SUBLEMMA-4C2 -->"


def load_canon():
    header, separator, content = CANON.read_text(encoding="utf-8").partition("\n\n")
    if not header.startswith("Proof status:") or not separator or not content.startswith("### "):
        raise ValueError("Expected a status line and a level-three Markdown heading")
    return content.strip()


def render(text, content):
    if text.count(BEGIN) != 1 or text.count(END) != 1 or text.index(END) < text.index(BEGIN):
        raise ValueError("Expected exactly one ordered pair of audit markers")
    return text.split(BEGIN)[0] + BEGIN + "\n" + content + "\n" + END + text.split(END)[1]


def changes():
    """Validate both files before writing either. The verification gate only reads."""
    content = load_canon()
    pending = {}
    for path in (PROOF, README):
        current = path.read_text(encoding="utf-8")
        updated = render(current, content)
        if updated != current:
            pending[path] = updated
    return pending


if __name__ == "__main__":
    edits = changes()
    for path, text in edits.items():
        path.write_text(text, encoding="utf-8")
        print(f"Updated {path}")
    if edits:
        raise SystemExit(2)
    print("Both square-audit excerpts are in sync.")
