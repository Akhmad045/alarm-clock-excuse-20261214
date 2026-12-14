"""Alarm Clock Excuse entry.

The alarm clock speaks for itself: nine snoozes read, from its side
of the bedside table, as a committed relationship.
"""

import os

EXCUSE = (
    "I did ring — you snoozed me nine times, so I assumed we were in a "
    "committed relationship and you'd eventually choose me."
)
MAX_CHARS = 200


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("gate: character count out of range")
    if "\n" in text or "\r" in text:
        raise ValueError("brief: must stay one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("gate: control characters are not allowed")
    if not text.startswith("I did ring"):
        raise ValueError("brief: the alarm clock itself must be speaking")
    return text.encode("utf-8")


def main():
    payload = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == payload
    print("alarm excuse written:", len(payload), "bytes")


if __name__ == "__main__":
    main()
