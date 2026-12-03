#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest, slightly unpopular truth about everyday
life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The sentence (84 characters, one sentence, UTF-8):

    You don't hate Mondays, you hate a job that makes Sunday night feel
    like a deadline.

Why this line: everybody blames Monday, but the dread actually starts on
Sunday night — the line says the thing people half-know and rarely admit
out loud, in plain words short enough to repeat to a friend the next day.
"""

import os
import sys

SENTENCE = (
    "You don't hate Mondays, you hate a job that makes "
    "Sunday night feel like a deadline."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    text = SENTENCE
    # Gate self-check: 1-200 characters, not only whitespace, one sentence.
    if not (1 <= len(text) <= 200):
        print(f"entry out of gate: {len(text)} characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the directory
    # itself (the grader may run with a root-owned output dir inside a
    # sticky parent). Best effort: an unremovable stale item must not fail.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                import shutil

                shutil.rmtree(path, ignore_errors=True)
            else:
                os.remove(path)
        except OSError:
            pass

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {target} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
