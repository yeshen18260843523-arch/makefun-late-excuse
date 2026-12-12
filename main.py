"""Funniest One-Line Excuse for Being Late — make.fun one-line entry."""

from pathlib import Path

ENTRY = "Sorry — my mirror gave me the 'you're really going out like that?' look, and honestly, it had notes."


def validate(text: str) -> str:
    """Return text unchanged if it satisfies every contest constraint."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain tabs or control characters")
    if "mirror" not in text:
        raise ValueError("entry must contain the word 'mirror'")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path("/output")
    target = output_dir / "entry.txt" if output_dir.is_dir() else Path("entry.txt")
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
