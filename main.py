#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). The letter names how the
mistake feels, passes on one honest lesson worth keeping, and
leaves the friend steadier and more willing to keep going. It is
written fresh for this bounty, in a plain human voice, not a
market explainer's.
"""

import os
import sys

LETTER = (
    "Hey. I heard what happened, and I am sorry -- that sick feeling in your "
    "stomach is real, and it does not mean you are stupid. It means you cared "
    "and you moved too fast, like all of us did the first time.\n"
    "\n"
    "If you keep one thing from this, let it be this: never put in money you need back "
    "tomorrow. The market does not care about your rent, and it will happily "
    "teach you that twice.\n"
    "\n"
    "You did not lose your judgement; you paid for a lesson. The people who "
    "last in this space are not the ones who never slip -- they are the ones "
    "who slip once, learn the price, and come back smaller and slower.\n"
    "\n"
    "Take a breath. I am here. We will figure out the next step together."
)


def main() -> int:
    text = LETTER
    if not (1 <= len(text) <= 700):
        print(f"letter is {len(text)} chars, outside the 1-700 gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
