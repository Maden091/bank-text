from pathlib import Path

ENTRY = "At 2:09 a.m. you bought a $165 espresso tamper. You drink instant coffee."


def validate_entry(text: str) -> str:
    """Ensure the entry is non-empty and under 180 characters."""
    if not text or not text.strip():
        raise ValueError("Entry must be non-empty.")
    if len(text) >= 180:
        raise ValueError("Entry must be under 180 characters.")
    return text


def main() -> None:
    line = validate_entry(ENTRY)
    print(line)
    try:
        Path("/output/entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
