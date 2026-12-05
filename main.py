"""hundred-play-pitch-jam: a four-line pitch for an original game idea.

Prints the pitch to stdout and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then reads the file back and verifies it matches exactly.
"""

import os
import sys

PITCH = (
    "Name: Tidebreak: The Last Lighthouse\n"
    "Hook: You are the last lighthouse keeper on a drifting island, steering storms away from ships while the sea itself rearranges every night.\n"
    "Core loop: In the first 30 seconds you light the lamp, scan the horizon for wreck-bound ships, and spin the island's crank to swing the beam toward the nearest distress flare.\n"
    "Why replay: Every run redraws the island, the storm track, and the stranded crew, each sailor wants something different, and every rescue spent on one ship leaves another in the dark, so no two nights ever play the same."
)

MAX_WORDS = 120
MAX_CHARS = 800


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    lines = PITCH.split("\n")
    if len(lines) != 4:
        fail(f"pitch must have exactly 4 lines, got {len(lines)}")
    if any(not line.strip() for line in lines):
        fail("pitch lines must not be empty")
    for line in lines:
        if "\t" in line:
            fail("pitch must not contain tabs")
        if any(ord(ch) < 32 for ch in line):
            fail("pitch must not contain control characters")
    words = PITCH.split()
    if len(words) > MAX_WORDS:
        fail(f"pitch has {len(words)} words, over the {MAX_WORDS}-word limit")
    if len(PITCH) > MAX_CHARS:
        fail(f"pitch has {len(PITCH)} characters, over the {MAX_CHARS}-character limit")

    print(PITCH)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")

    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != PITCH + "\n":
        fail("written entry.txt does not match the pitch exactly")


if __name__ == "__main__":
    main()
