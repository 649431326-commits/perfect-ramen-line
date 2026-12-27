#!/usr/bin/env python3
"""One-line ramen recipe entry for make.fun.

Writes the single-sentence recipe to /output/entry.txt (the harness
artifact) and also prints it to stdout for local checking.
"""
import os
import sys

LINE = (
    "Simmer chicken bones, ginger, scallion 40 min; season 400ml broth "
    "with 2 tbsp soy, 1 tsp miso; add fresh noodles boiled 90 sec, jammy "
    "egg, chashu, nori, chili oil; whisk a yolk in off-heat for silk."
)


def validate(line: str) -> None:
    """Guard the bounty rules: one line, 1-200 characters, no padding."""
    assert 1 <= len(line) <= 200, f"recipe is {len(line)} chars, limit is 200"
    assert "\n" not in line, "recipe must be a single line"
    assert line == line.strip(), "recipe must not have surrounding whitespace"


def main() -> int:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local run outside the harness sandbox.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
