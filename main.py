"""Midnight Mocha Toast — make.fun recipe-contest entry.

Writes the competition entry text to ``entry.txt`` inside the output
directory (``/output`` by default, or the first command-line argument).
The text is a fixed, hand-written recipe: one thick slice of white
bread plus four ordinary pantry staples (butter, cocoa powder, sugar
and instant coffee).

Standard library only. Deterministic: no clock, no randomness, no
network. The file is written directly to its final path with mode
0644 so the grader can read it as another user.
"""

import os
import sys

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"

# Gate limits from the kit rules: 1 to 600 characters of UTF-8 text.
MIN_CHARS = 1
MAX_CHARS = 600

ENTRY_TEXT = (
    "Midnight Mocha Toast\n"
    "\n"
    "One thick slice of white bread, butter, cocoa powder, sugar and "
    "instant coffee \u2014 four pantry staples, nothing else.\n"
    "\n"
    "Butter one side thickly. Stir together 1 teaspoon cocoa, "
    "1 teaspoon sugar and half a teaspoon instant coffee, then dust "
    "the mix evenly over the butter. Slide the slice into a dry pan "
    "over medium heat, butter-side down, and toast for 2 minutes, "
    "until the sugar melts and the cocoa turns into a dark, glossy "
    "mocha crust. Eat it hot, straight from the pan, while the crust "
    "still crackles."
)


def validate_entry(text: str) -> None:
    """Check *text* against the gate in the kit rules.

    The gate requires UTF-8 text of 1 to 600 characters that is not
    only white space. The check runs before any file is written so a
    bad entry can never reach the output directory.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters; "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    # Confirm the text is representable as the UTF-8 the gate reads.
    text.encode("utf-8")


def write_entry(output_dir: str) -> str:
    """Write the entry text to ``entry.txt`` in *output_dir*.

    Returns the path of the file written. The file is written directly
    to its final path (never via a temporary file) and given mode 0644
    so the grader can read it as another user.
    """
    validate_entry(ENTRY_TEXT)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    return path


def main(argv: list[str]) -> int:
    output_dir = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT_DIR
    path = write_entry(output_dir)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
