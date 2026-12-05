"""A Poem for the Last Message You Never Sent.

Writes a single English poem (1-1000 chars) to entry.txt.
Stdlib only. No network, no images.

Revision: the poem is stored as a list of lines (one stanza break is an
empty line), assembled by build_poem(), checked against the 1-1000
character gate by validate_length(), and written by write_entry().
"""

import os

# One entry per line; "" marks a stanza break. The em dash is U+2014.
POEM_LINES = [
    "I typed it at 2:13 a.m.",
    '"I miss you" \u2014 three words, eleven letters,',
    "held in the blue glow of a screen",
    "that never slept, the way I never slept.",
    "",
    "I read it back. I read it back again.",
    "The cursor blinked, patient as a pulse.",
    "My thumb hovered over Send for nine full minutes,",
    "then chose the kinder cruelty: Delete.",
    "",
    "Now it lives nowhere. No drafts folder keeps it,",
    "no outbox, no cloud. Only me,",
    "carrying three words like a stone in my pocket,",
    "turning them over, and over, and over,",
    "waiting for a courage that never arrives.",
]

MIN_CHARS = 1
MAX_CHARS = 1000


def build_poem(lines):
    """Join the poem lines, one per line, with a trailing newline."""
    return "\n".join(lines) + "\n"


def validate_length(text):
    """Enforce the competition gate: 1-1000 characters."""
    n = len(text)
    if not MIN_CHARS <= n <= MAX_CHARS:
        raise ValueError(
            "poem must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, n)
        )
    return n


def write_entry(text, out_dir):
    """Write entry.txt directly (no temp file) with mode 0644."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    poem = build_poem(POEM_LINES)
    validate_length(poem)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(poem, out_dir)


if __name__ == "__main__":
    main()
