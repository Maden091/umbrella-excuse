"""Entrypoint for the make.fun funniest umbrella excuse competition."""

from pathlib import Path
import os
import sys
import unicodedata

EXCUSE = (
    "My umbrella flipped inside out, caught the bus, "
    "and left me waving at puddles."
)
MIN_WORDS = 12
MAX_WORDS = 16


def validate_excuse(line: str) -> str:
    """Validate that the excuse is a single clean line of 12-16 words."""
    if not isinstance(line, str) or not line:
        raise ValueError("Excuse must be a non-empty string.")
    if line != line.strip():
        raise ValueError("Excuse must not have leading or trailing whitespace.")
    if len(line.splitlines()) != 1:
        raise ValueError("Excuse must be a single line.")
    if any(unicodedata.category(ch) == "Cc" for ch in line):
        raise ValueError("Excuse must not contain control characters.")
    words = line.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        raise ValueError(
            f"Excuse must have between {MIN_WORDS} and {MAX_WORDS} words, "
            f"got {len(words)}."
        )
    return line


def get_output_dir() -> Path:
    """Resolve the judge output directory."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(env_dir) if env_dir else Path("/output")


def main() -> int:
    line = validate_excuse(EXCUSE)

    out_dir = get_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(f"{line}\n", encoding="utf-8", newline="\n")

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
