#!/usr/bin/env python3
"""The Office One-Liner Open entry.

Writes a single office joke to /output/entry.txt, with no trailing
newline, so the artifact is exactly the joke and nothing else.
Standard library only; no input, no network, no secrets.
"""

import os

LINE = (
    "Our standup is fifteen minutes of eight people saying 'no blockers' "
    "while the deployment burns quietly behind us, like a scented candle "
    "nobody admits lighting."
)


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 280:
        raise SystemExit("entry line fails the 1-280 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Verify the artifact back: the bytes on disk must equal the line
    # exactly — no trailing newline, no encoding surprise.
    with open("/output/entry.txt", "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise SystemExit("verify failed: /output/entry.txt differs from entry line")


if __name__ == "__main__":
    main()
