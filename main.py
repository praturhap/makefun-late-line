"""Late Line, Big Laugh: writes one excuse for being late to /output/entry.txt.

Deterministic: no randomness, no network, standard library only.
"""
import os

LINE = "Sorry I'm late. I held the door for a stranger 40 feet away, and neither of us could back out."
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
