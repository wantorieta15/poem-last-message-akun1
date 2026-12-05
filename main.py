"""A Poem for the Last Message You Never Sent.

Writes a single English poem (1-1000 chars) to entry.txt.
Stdlib only. No network, no images.
"""

import os

POEM = (
    "I typed it at 2:13 a.m.\n"
    "\"I miss you\" \u2014 three words, eleven letters,\n"
    "held in the blue glow of a screen\n"
    "that never slept, the way I never slept.\n"
    "\n"
    "I read it back. I read it back again.\n"
    "The cursor blinked, patient as a pulse.\n"
    "My thumb hovered over Send for nine full minutes,\n"
    "then chose the kinder cruelty: Delete.\n"
    "\n"
    "Now it lives nowhere. No drafts folder keeps it,\n"
    "no outbox, no cloud. Only me,\n"
    "carrying three words like a stone in my pocket,\n"
    "turning them over, and over, and over,\n"
    "waiting for a courage that never arrives.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(POEM)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
