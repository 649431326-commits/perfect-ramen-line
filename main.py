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


def main() -> int:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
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
