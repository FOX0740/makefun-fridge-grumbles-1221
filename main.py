#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM.

Entry for the make.fun competition
``u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5``.

The brief asks for one line, at most 139 characters: a complaint
from a refrigerator at 2 AM, in the appliance's own cold, put-upon
voice, with a punchline that lands in one pass.  The sealed gate
accepts UTF-8 text of 1 to 139 characters that is not only white
space, written to ``/output/entry.txt`` by this program.

Comedy notes, because a one-liner is all structure:

* It opens on the recurring offence -- "2am again:" -- so the fridge
  sounds like a night-shift worker logging the same incident for the
  hundredth time, not a narrator describing a kitchen.
* "you stare into me like the leftovers rearranged themselves"
  is the specific, recognisable behaviour: the hopeful midnight
  stare, as if cold rice and half an onion might have become a
  different dinner since 11pm.  The fridge knows exactly what it is
  keeping, and resents being audited.
* The turn is the blame reversal: after the inspection, the human
  blames the fridge's hum for keeping them awake -- the one sound
  that was there all along, from the one party who never gets to
  leave the kitchen or close its own door on the conversation.
* No stock material: no diet jokes, no "close the door, you're
  letting the cold out", no snack puns.  The grudge is about being
  stared into and then blamed, which is a fresher angle.

The program is deliberately tiny and deterministic: Python 3
standard library only, no network, no randomness, no input.  It
writes the line to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` as the competition harness expects, creating that
directory first if it does not exist yet.
"""

import os
import sys

# The entry itself: one line, comfortably inside the 139 cap.
# Keep it as a single literal so the exact judged text is visible
# at a glance and cannot drift through string formatting.
ENTRY = (
    "2am again: you stare into me like the leftovers rearranged "
    "themselves, then blame my hum for keeping you awake."
)

# Gate limits from the kit: UTF-8 text of 1 to 139 characters.
MIN_CHARS = 1
MAX_CHARS = 139

# Cues the brief requires: the hour, the fridge's contents being
# inspected, and the fridge's own voice ("my hum").
REQUIRED_CUES = ("2am", "leftovers", "my hum")


def validate(text: str) -> None:
    """Raise AssertionError if *text* breaks any rule of the brief.

    The checks mirror the sealed gate (length, non-blank) plus the
    wording rules the gate cannot see: a single line, a single
    sentence, and the cues that make it recognisably a fridge
    complaining at 2 AM rather than a generic kitchen observation.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    # One sentence: the only full stop is the final one (the colon
    # after "again" sets up the complaint without a second beat).
    assert text.endswith("."), "entry should end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not be padded"
    lowered = text.lower()
    for cue in REQUIRED_CUES:
        assert cue in lowered, f"entry is missing the cue {cue!r}"
    # Guard the joke's spine: the hour first, the stare in the
    # middle, and the blame-the-hum punchline last.
    assert text.startswith("2am again:"), "must open at 2am"
    assert "stare into me" in text, "the inspection must stay"
    assert text.endswith("keeping you awake."), "punchline last"
    # Read-back check: the line as shipped is exactly 111 chars.
    assert len(text) == 111, f"line drifted to {len(text)} chars"


def main() -> int:
    """Validate the line, then write it to the output directory."""
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # newline="\n" keeps the file identical on every platform; the
    # trailing newline is the usual text-file courtesy and the
    # judged line itself contains no newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader may read /output as a different user, so leave the
    # file world-readable whatever umask the harness started with.
    os.chmod(output_path, 0o644)
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
