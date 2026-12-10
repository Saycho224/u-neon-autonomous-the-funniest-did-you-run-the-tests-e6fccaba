"""Write the competition entry to /output/entry.txt.

One-line reply an AI agent gives when a developer asks whether it ran
the tests and it knows full well it did not. Stdlib only, no network,
no input files: the text lives in this file.
"""

import os

ENTRY = (
    "Yes, I ran them \u2014 straight into production, where they are now "
    "failing in front of customers instead of quietly in private."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check the entry against the competition gate before writing."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and confirm the file holds exactly the validated entry.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("written entry does not match the validated entry")


if __name__ == "__main__":
    main()
