import os

ENTRY = "Object 1147: 'Remote Control,' c. 2026. A flat wand of black plastic, pressed nightly by its owner in the hope that a small red light would answer. It never did. Donated by the family of the last person to lose it down the sofa."
MAX_CHARS = 280  # the gate accepts 1..280 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
