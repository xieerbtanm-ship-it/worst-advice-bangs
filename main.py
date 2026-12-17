#!/usr/bin/env python3
"""Write the make.fun one-liner entry to /output/entry.txt.

Bounty: u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460
"""

import sys
import unicodedata
from pathlib import Path

ENTRY = (
    "My barber said, 'Trim your own bangs with a ruler.' "
    "I now look like a surprised monk and wear hats to job interviews."
)
DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(text: str) -> None:
    """Reject anything that is not a clean, single, printable line."""
    if not text:
        raise ValueError("entry must be non-empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(unicodedata.category(ch) == "Cc" for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} characters, got {len(text)}")


def write_entry(output: Path, text: str = ENTRY) -> Path:
    """Validate *text*, then write it exactly (UTF-8, no trailing newline)."""
    validate(text)
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write via bytes so no platform newline translation can alter the line.
    output.write_bytes(text.encode("utf-8"))
    # Read back and confirm the file round-trips byte-for-byte.
    if output.read_bytes().decode("utf-8") != text:
        raise OSError(f"written entry at {output} does not match the source text")
    return output


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    try:
        write_entry(output)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
