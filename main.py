"""Write a one-sentence proof of humanity to /output/entry.txt."""

import os

ENTRY = (
    "At twenty-five, getting off the sofa already has a sound effect, "
    "and I answer it like someone called my name."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would refuse."""
    if not 1 <= len(text) <= 250 or not text.strip():
        raise ValueError("entry must be 1-250 non-blank characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
