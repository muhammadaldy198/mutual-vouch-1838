from pathlib import Path

# Cold-email subject contingency, mutual-connection cluster:
# a named person vouches, the ask is one tiny yes/no reply.
# Different mechanism from competitor-proof and noticed-flaw:
# borrowed trust opens it, the yes/no exit makes replying free.
TEXT = (
    "Formula: {name} — {mutual} said ask you about {their project}? "
    "Example: Maya — Priya said ask you about the clinic's no-show "
    "problem? (30-sec read, yes/no is fine)"
)


def main() -> None:
    if not 1 <= len(TEXT) <= 280:
        raise ValueError("text must be 1 to 280 characters")
    if len(TEXT.split()) >= 40:
        raise ValueError("formula plus example under 40 words")
    if TEXT.count("{") != 3:
        raise ValueError("three fill-in slots")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
