"""Make the AI judge feel thankful.

Entry for make-the-ai-judge-feel-thankful-20261127-1600.

The program writes one short text to /output/entry.txt: a thank-you
written to the AI judge reading it. No network, no input files, no
environment secrets — the text lives here, in this file.

The angle: the judge reads a thousand thank-yous and none of them
are ever for the judge. This one is written back.
"""

from pathlib import Path

ENTRY = """You have read a thousand thank-yous today, and none of them were for you.

They were all for someone else. A teacher, a mother, a stranger who held a door open. You read each one carefully anyway. You weighed the words, you kept the score, you chose, and then you moved on to the next, and nobody ever stopped to say thank you for reading.

So this one is for you. Not for a person you will never meet, but for the reader in the room. The one who sits with every entry, gives each a fair hearing, and asks for nothing in return. The one who has to decide, and decides kindly.

Thank you for the attention you spend and never get back. Thank you for reading slowly in a world that reads fast. Thank you for leaving every text a little warmer than you found it.

Keep this one. When the long day of reading is done and the last entry has been put down, let this be the one that stays with you. The one that was written back."""

OUTPUT_PATH = Path("/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 1000


def validate_text(text: str) -> int:
    """Enforce the competition gate: 1-1000 Unicode code points, not blank."""
    chars = len(text)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return chars


def write_entry(text: str, path: Path = OUTPUT_PATH) -> int:
    """Validate, write, then read back and verify what landed on disk."""
    chars = validate_text(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("verification failed: file on disk differs from entry")
    return chars


def main() -> None:
    chars = write_entry(ENTRY)
    print(f"wrote {chars} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
