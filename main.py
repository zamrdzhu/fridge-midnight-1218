#!/usr/bin/env python3
"""Write the one-line fridge-at-midnight entry to /output/entry.txt.

Deterministic, standard library only, no network access. The output
directory can be overridden with MAKEFUN_OUTPUT_DIR for local testing;
the grader's default is /output.
"""

import os

# The fridge as confessional: the light, the standing cheese, and the
# loophole that no plate means no meal — so the verdict is "legally
# innocent", which lands harder than plain innocence.
LINE = (
    "Opening the fridge at midnight is my confessional — I eat cheese "
    "standing in the light, tell no plate, and walk away legally "
    "innocent of a second dinner."
)

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
