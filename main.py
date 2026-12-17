import os
import sys

EXCUSE = "The bus stop wind didn't steal me—I jumped because you still haven't fixed my broken rib."


def write_output_file(text: str) -> None:
    """Write entry text to MAKEFUN_OUTPUT_DIR or /output/entry.txt if present."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(output_dir):
        return
    target = os.path.join(output_dir, "entry.txt")
    try:
        with open(target, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass


def sanitize_entry(text: str) -> str:
    """Enforce single-line, <=160 char, no-URL, and trimmed-whitespace guards."""
    line = " ".join(text.strip().splitlines()).strip()
    if not line or len(line) > 160 or "http://" in line or "https://" in line:
        raise ValueError("Entry failed output guardrails")
    return line


def main() -> int:
    entry = sanitize_entry(EXCUSE)
    print(entry)
    write_output_file(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
