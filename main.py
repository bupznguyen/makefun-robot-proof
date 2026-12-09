#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: a small, stubborn
human habit that no AI could honestly claim as its own.
"""

import os
import stat

SENTENCE = (
    "I still butter my toast on the wrong side every morning, "
    "then eat it anyway because scraping it off feels like "
    "admitting defeat."
)


def main() -> None:
    text = SENTENCE
    # Gate self-check: 1-250 chars, at most 25 words, one sentence.
    # The proof is the habit itself: a machine has no toast to butter
    # wrong, and no pride to swallow when it does.
    if not (1 <= len(text) <= 250):
        raise SystemExit("entry too long: %d chars" % len(text))
    words = text.split()
    if len(words) > 25:
        raise SystemExit("entry too long: %d words" % len(words))
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
