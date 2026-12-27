#!/usr/bin/env python3
"""Write one excuse for dozing off in a meeting.

The bounty asks for a single clean line, at most 160
characters: what someone blurts out the moment they wake
up and realise the room has noticed. The excuse here
denies the evidence everyone just heard: that was not
snoring, it was a low-battery alert. The presenter
brought a 94-slide deck, and the sleeper, fairly or
not, is only rated for 93 — so the alert sounded one
slide before the end, through no fault of their own.
"""

import os
from pathlib import Path

# Deny the snore first, rename it as a device alert,
# then land the arithmetic that blames the deck: it
# ran exactly one slide past the sleeper's rating.
DENIAL = "Sorry, that wasn't snoring — it was my low-battery alert."
CAUSE = "Your deck has 94 slides;"
PUNCHLINE = "I'm only rated for 93."
MAX_CHARS = 160


def build_entry() -> str:
    """Assemble the excuse and check it against the gate.

    The checks keep a later edit honest: one line, inside
    the character cap, no wrapping quotation marks, and
    the 94-versus-93 mismatch intact, because that single
    missing slide is the whole joke.
    """
    entry = f"{DENIAL} {CAUSE} {PUNCHLINE}"
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap {MAX_CHARS}")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("the entry must be one clean line")
    if entry.startswith(('"', "'")) and entry.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    for anchor in ("wasn't snoring", "low-battery alert",
                   "94 slides", "rated for 93"):
        if anchor not in entry:
            raise ValueError(f"the excuse lost its anchor: {anchor}")
    if not entry.endswith("only rated for 93."):
        raise ValueError("the missing slide must land last")
    return entry


def output_path() -> Path:
    """Where the graded text belongs, honouring a local override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = build_entry() + "\n"
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError:
        # A home machine may refuse to create /output; the
        # graded sandbox provides it, so this only helps
        # local runs.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
