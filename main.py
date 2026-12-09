"""make.fun entry: Funniest I'm Not a Robot Proof Wins."""

from pathlib import Path

TEXT = (
    "I failed the traffic-light CAPTCHA four times, typed my password in all caps, "
    "and ate tomorrow's cookie today — no robot knows that shame."
)

MAX_CHARS = 250
MAX_WORDS = 25
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry has {len(text)} characters (max {MAX_CHARS})")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry has {words} words (max {MAX_WORDS})")


def main() -> None:
    validate(TEXT)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
