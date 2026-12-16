from pathlib import Path

MAX_CHARS = 180
BANK_TEXT = "Alert: $220 at 2:22 a.m. for a Japanese chef knife. You microwave frozen burritos."


def validate_entry(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Entry must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must be a single line.")
    if len(cleaned) >= MAX_CHARS:
        raise ValueError(f"Entry must be under {MAX_CHARS} characters (got {len(cleaned)}).")
    return cleaned


def main() -> None:
    entry = validate_entry(BANK_TEXT)
    print(entry)
    try:
        Path("/output/entry.txt").write_text(entry + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
