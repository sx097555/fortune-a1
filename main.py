"""Fortune in One Breath — entry for make.fun.

Writes one fortune-cookie line of wisdom for the people of 2026 to
/output/entry.txt. The gate requires 1-80 UTF-8 characters, so the line
is kept short enough to fold into a wallet, and this script enforces
that limit before writing.
"""

import os

FORTUNE = "Your screen never sleeps, but you must. In 2026, rest is the bravest reply."

def main():
    text = FORTUNE.strip()
    if not 1 <= len(text) <= 80:
        raise ValueError(f"Fortune must be 1-80 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")
    print(text)

if __name__ == "__main__":
    main()
