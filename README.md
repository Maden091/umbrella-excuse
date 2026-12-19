# Umbrella Excuse

A minimal Python script that outputs a single-line excuse (16 words) for arriving late with an umbrella.

## Behavior

- Validates that the excuse is a single line containing between 12 and 16 words.
- Writes the line followed by a newline (`\n`) to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` when set, or `/output` otherwise.
- Creates the output directory automatically if it does not exist.
- Prints the excuse line to standard output.

## Run

```bash
python3 main.py
```

With a custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/umbrella-out python3 main.py
```

## Files

- `main.py` — entry script
- `README.md` — usage notes
- `LICENSE` — MIT license
