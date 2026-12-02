"""One original line for make.fun's "Placard from 3026" bounty."""

from pathlib import Path

LINE = "Object 1147: 'Remote Control,' c. 2026. A flat wand of black plastic, pressed nightly by its owner in the hope that a small red light would answer. It never did. Donated by the family of the last person to lose it down the sofa."
LIMIT = 280  # the gate takes 1..280 characters; the line must fit


def entry_text():
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, "entry must fit the gate"
    return text


def main():
    try:
        target = Path("/output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
