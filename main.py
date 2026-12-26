"""Gentle Sunrise Clock, Honest.

Nobody negotiates honestly at dawn. The alarm is not asked for
time so much as bribed with reputation: stay quiet for one
snooze, and in return it gets described to everyone as a gentle
sunrise clock. The threat underneath is the truth, which is
that it is a tiny air-raid siren squatting on the nightstand,
and both parties know exactly which description is accurate.

The bargain is the joke and the recognition at once. We do not
argue with the clock about the hour; we argue about its
character, as if flattery could soften a buzzer, as if the
clock cared what the neighbours hear through the wall. Half
asleep, that feels like a fair trade: silence now, good press
later, dignity for nobody involved in the transaction.

Running this program writes that one line, exactly, to
/output/entry.txt as UTF-8. It uses only the standard library,
works offline, and writes the file directly (world-readable,
mode 0644) so any grader user can read it back afterwards.
"""

import os
import sys

ENTRY = (
    "Please, one quiet snooze and I'll swear you're a gentle "
    "sunrise clock, not the tiny air-raid siren squatting on "
    "my nightstand."
)
OUTPUT_PATH = "/output/entry.txt"
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 160


def check_entry(text):
    """Hold the line to the competition gate before writing it.

    The gate is UTF-8 text of 1 to 160 characters, not only
    white space, on a single line. The shipped line is 126
    characters: long enough for the bribe and the insult it
    is trying to cover up, short enough for one half-asleep
    breath before the snooze button gets slapped anyway.
    """
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError("entry is outside the 1-160 character gate")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must round-trip as UTF-8 for the gate
    return text


def write_entry(text):
    """Write the line where the grader looks, world-readable.

    The file is written directly to its final path, never
    through a temporary file, and chmodded 0644 before
    exiting so the grader user (who is not the owner) can
    always read what was written. The output folder is
    created first when it does not already exist, because
    the program may be run from any working directory.
    """
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


def main():
    """Validate the dawn bargain, then write it out unchanged.

    No arguments, no input, no network: the whole program is
    the one sentence and the promise that it lands exactly
    as written, one line, in the file the grader reads.
    """
    write_entry(check_entry(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
