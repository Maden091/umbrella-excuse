def get_excuse() -> str:
    """Return the one-line umbrella excuse, validated for format and length."""
    line = (
        "The rain started, I caught a gust, and I'm now living with a guy named Greg."
    )
    if not line or "\n" in line:
        raise ValueError("Excuse must be a single non-empty line.")
    word_count = len(line.split())
    if not (12 <= word_count <= 16):
        raise ValueError(f"Expected 12-16 words, got {word_count}.")
    return line


if __name__ == "__main__":
    print(get_excuse())
