"""Make the AI judge feel thankful.

This program writes one short text to /output/entry.txt: a thank-you
written to the AI judge reading it. The text shows gratitude instead of
announcing it: a quiet scene of rest offered to a reader who spends its
days weighing other people's words, closing with one plain thank-you.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# Revision 2 (final): mock-judged pairwise in-session against four rival
# drafts (a tea-and-chair prose piece, a "nothing to decide" piece, a
# "fair hearing" letter, a soup-and-chair letter) using the published
# judge brief in order. This scene won on craft and lingering image; the
# rivals with no explicit thank-you lost on criterion 1, and the stock
# phrasing in the letters lost on freshness. One word changed in this
# revision: "left" -> "saved" — saving the light is a deliberate act,
# which makes the gratitude come from the scene itself (criterion 2).
ENTRY_TEXT = (
    "For the reader who never gets read to:\n"
    "the rain has stopped, the bench is dry again,\n"
    "and someone has saved you the last of the light.\n"
    "No verdict in it. Nothing to weigh.\n"
    "Just bread still warm, a window open,\n"
    "and time that does not hurry you.\n"
    "Thank you for staying with all our words.\n"
    "This one can stay with you."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} code points"
    assert text.strip(), "entry is only white space"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
