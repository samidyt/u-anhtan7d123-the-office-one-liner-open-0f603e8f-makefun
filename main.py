"""The Office One-Liner Open — make.fun entry.

Writes one office-life joke to /output/entry.txt.
"""

import os

JOKE = (
    "My boss told me to take ownership of the project, "
    "so I renamed the shared folder after myself. "
    "Now nobody else will touch it."
)


def main() -> None:
    # Gate: the entry must be 1-280 UTF-8 characters, not only whitespace.
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        # One line: the joke itself, plus a trailing newline.
        f.write(text + "\n")


if __name__ == "__main__":
    main()
