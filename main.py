import os
import sys

LINE = "The rain started, I caught a gust, and I'm now living with a guy named Greg."


def validate_line(text: str) -> str:
    if not text or text != text.strip():
        raise ValueError("Entry must be non-empty without leading or trailing whitespace.")
    if any(ch in ("\n", "\r", "\x00") for ch in text):
        raise ValueError("Entry must be a single line without control characters.")
    words = text.split()
    if not (12 <= len(words) <= 16):
        raise ValueError(f"Expected 12-16 words, got {len(words)}.")
    return text


def resolve_output_dir() -> str:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return raw if raw else "/output"


def main() -> int:
    line = validate_line(LINE)
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
