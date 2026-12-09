"""The Funniest Lazy One-Liner.

Writes a single joke about being lazy to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, exactly one line.
"""

import os

JOKE = "I bought a standing desk so I could sit at it with better posture."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The joke is a fixed string: same bytes on every run, no randomness,
    # no clock, no network. The gate below enforces the bounty caps
    # (1-200 characters, exactly one line) before anything is written.
    line = JOKE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the folder itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
