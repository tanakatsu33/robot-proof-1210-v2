"""make.fun entry: Funniest I'm Not a Robot Proof Wins.

Writes a single-sentence entry to /output/entry.txt as UTF-8 with no
trailing newline, after checking it against the contest limits.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I failed the traffic-light CAPTCHA four times, typed my password in all caps, "
    "and ate tomorrow's cookie today — no robot knows that shame."
)

MAX_CHARACTERS = 250
MAX_WORDS = 25
OUTPUT_PATH = Path("/output/entry.txt")


def count_words(text: str) -> int:
    """Count whitespace-separated words."""
    return len(text.split())


def check_entry(text: str) -> None:
    """Raise ValueError if the entry breaks any contest rule."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")

    character_count = len(text)
    if character_count > MAX_CHARACTERS:
        raise ValueError(
            f"entry has {character_count} characters (max {MAX_CHARACTERS})"
        )

    word_count = count_words(text)
    if word_count > MAX_WORDS:
        raise ValueError(f"entry has {word_count} words (max {MAX_WORDS})")


def write_entry(text: str, path: Path = OUTPUT_PATH) -> None:
    """Write the text as UTF-8 bytes, with no trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def main() -> None:
    check_entry(ENTRY_TEXT)
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
