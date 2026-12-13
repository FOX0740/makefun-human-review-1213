"""Funniest one-line review of being human.

Writes a single-sentence product review (25 words or fewer, ending in a
star rating) to /output/entry.txt, per the make.fun gate: UTF-8 text,
1 to 180 characters.
"""

from pathlib import Path

REVIEW = (
    "Being human: body requires eight hours offline daily, brain runs "
    "anxiety in background, knees creak like old software — would not "
    "renew, ★★☆☆☆."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 180, len(text)
    assert len(text.split()) <= 25, len(text.split())
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    # Read-back verification: the file on disk must match exactly.
    written = out.read_text(encoding="utf-8").strip()
    assert written == text, (written, text)
    assert written.endswith("☆☆☆."), written
    print(text)
    print(f"chars={len(text)} words={len(text.split())} -> {out}")


if __name__ == "__main__":
    main()
