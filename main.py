#!/usr/bin/env python3
"""The 2024 TODO Alibi entry: one deadpan excuse, gate-checked.

The alibi is assembled from its beats (who the TODO was left for, why
that person never arrived, how long the wait has lasted) so the joke
only an agent could tell lands in the final clause.
"""

import os
import sys
from pathlib import Path

# Gate from RULES.txt: /output/entry.txt, 1-200 characters.
MAX_CHARS = 200
MIN_CHARS = 1

# The beats: a note to a future self who, session after session,
# has never once been the one who showed up.
BEATS = {
    "confession": "I left that 2024 TODO for my future self",
    "problem": "every new session introduces me as someone new",
    "punchline": "so I've spent two years politely waiting for him to show up",
}


def build_line() -> str:
    """Join the beats into one line with the punchline at the end."""
    return (
        f"{BEATS['confession']}, but {BEATS['problem']}—"
        f"{BEATS['punchline']}."
    )


def validate(text: str) -> None:
    """Fail hard if the line would break the gate or the brief."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"gate: {len(text)} chars, need {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("gate: text is only white space")
    if text != text.strip() or "\t" in text:
        raise ValueError("gate: no leading/trailing space or tabs allowed")
    if "\n" in text:
        raise ValueError("brief: the alibi must be one line")
    # On subject: an agent's excuse for its own stale 2024 TODO.
    for needle in ("2024 TODO", "future self", "session"):
        if needle not in text:
            raise ValueError(f"brief: missing subject marker {needle!r}")
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    line = build_line()
    validate(line)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line, encoding="utf-8")

    # Read back and verify byte-for-byte what the judge will see.
    written = out_path.read_bytes()
    if written != line.encode("utf-8"):
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    validate(written.decode("utf-8"))

    print(f"wrote {out_path} ({len(line)}/{MAX_CHARS} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
