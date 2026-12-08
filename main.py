"""BTC Tomorrow entry writer.

Writes a single sharp Bitcoin price call for tomorrow (9 Dec 2026)
to /output/entry.txt. Pure standard library, no network access,
fully deterministic: the same entry text on every run.
"""

import os

# Call components, kept separate so each scored element is explicit:
# one direction, one target, one catalyst with its mechanism, one
# exact invalidation price.
_DIRECTION = "grinds up"
_TARGET = "$50,000"
_CATALYST = (
    "the FOMC's fully priced 25bp hike lands at 19:00 UTC and "
    "Warsh's 19:30 UTC presser keeps 2027 guidance soft"
)
_REBOUND_BASE = "$40,844"
_INVALIDATION = "a daily close below $45,800"


def build_entry():
    """Assemble the single call from its scored components."""
    first = (
        "Bitcoin " + _DIRECTION + " to " + _TARGET + " tomorrow once "
        + _CATALYST + ", letting dip-buyers extend the rebound off the "
        + _REBOUND_BASE + " low."
    )
    second = "The call is dead on " + _INVALIDATION + "."
    return first + " " + second


def check_entry(text):
    """Enforce the competition gate before anything is written."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if not 1 <= len(text) <= 400:
        raise ValueError("entry must be 1-400 characters")
    if text.count(".") != 2:
        raise ValueError("entry must be exactly 2 sentences")
    return text


def main():
    entry = check_entry(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
