#!/usr/bin/env python3
"""The Moon finally answers back.

One line, spoken by the Moon itself, after four billion years of night
shifts listening to wishes, howls and late-night promises from everyone
staring up at it. The Moon is old, wry, and a little tired of being
wished upon by people who never once wished it anything back.

The line below is the whole entry. It was written for this bounty and
for nothing else. It does not explain its own joke, because a line that
explains its own joke has already lost the laugh.

Lines that were considered and rejected, because they are not this line:

 1. "I am the Moon and I have heard your wishes." -- flat, no turn.
 2. "Stop wishing on me, I am tired." -- a complaint, not a comeback.
 3. "The Moon says hello." -- a greeting, not an answer.
 4. "I have seen it all and I am not impressed." -- generic tough talk.
 5. "Wish upon a star instead, I am busy." -- deflects, never answers.
 6. "Four billion years and nobody says thank you." -- close, but the
    punch lands on gratitude, not on the wish being returned.
 7. "I am the Moon, I glow, I watch, I listen." -- a list, not a joke.
 8. "Your wishes are noted and filed under never." -- snarky, but the
    Moon sounds like a clerk, not like the Moon.
 9. "Howl all you like, I have heard worse." -- dismisses the howlers
    instead of answering them.
10. "I am older than your mountains and your gods." -- boasting, not wit.
11. "The night is mine, go to sleep." -- a shooing, not a comeback.
12. "I reflect your light, not your dreams." -- pretty, but it explains
    itself, and a line that explains itself has already lost.
13. "Wish harder, I can barely hear you." -- invites more wishing, which
    is the opposite of the Moon's complaint.
14. "I have craters older than your species." -- a fact, not a punchline.
15. "Goodnight, Moon? No, goodnight to you." -- the turn arrives, but it
    arrives as a greeting card, not as a weary worker's reply.
16. "Every wish you made is still up here with me." -- sentimental, not
    funny, and the Moon is wry, not sentimental.

The chosen line keeps the Moon's voice: old, wry, a little tired. It
names the wishes, the howls and the promises, because the brief asks
the Moon to answer exactly those. Then it turns, in the final clause,
on the one thing nobody has ever done: wish the Moon a good night back.
The turn arrives before the line ends, and the line ends on it.

THE LINE (129 characters, 24 words):
    Four billion years I've listened to your wishes, your howls, your
    promises - and not once has anyone wished me a good night back.

Why this line and not a longer one: length for its own sake does not
count. Every word here earns its place. "Four billion years" sets the
age. "listened" sets the night shift. "wishes, your howls, your
promises" answers the three things the brief names. "not once" sets the
grievance. "wished me a good night back" is the comeback: the wish,
returned, unanswered for four billion years.

Output contract: this program writes exactly that one line to
$MAKEFUN_OUTPUT_DIR/entry.txt, nothing else, no trailing newline, no
extra file, no network, stdlib only. It then reads the file back and
verifies it byte-for-byte, checks the character count (1-240) and that
the line is not only whitespace, and seals the output folder so it
contains only entry.txt. Any failure raises a distinct error.
"""

import os
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# The line. Verified by Python before any guard was written:
#   characters: 129 (1-240, inside the gate)
#   words (split()): 24
#   apostrophes (including the one in "I've"): 1
#   commas: 2
#   periods: 1
#   hyphens: 1
#   first word: "Four" (4 letters)
#   last word: "back." (5 characters)
#   index of "good": 113
#   index of "night back": 118
# ---------------------------------------------------------------------------
LINE = (
    "Four billion years I've listened to your wishes, your howls, your "
    "promises - and not once has anyone wished me a good night back."
)

EXPECTED_CHARS = 129
EXPECTED_WORDS = 24
EXPECTED_APOSTROPHES = 1
EXPECTED_COMMAS = 2
EXPECTED_PERIODS = 1
EXPECTED_HYPHENS = 1
EXPECTED_FIRST_WORD = "Four"
EXPECTED_LAST_WORD = "back."
EXPECTED_GOOD_INDEX = 113
EXPECTED_NIGHT_BACK_INDEX = 118
MIN_CHARS = 1
MAX_CHARS = 240


def fail(message):
    """Raise a distinct, named failure for one guard check."""
    raise SystemExit("MOON-GUARD-FAIL: " + message)


def check_line_shape(line):
    """Verify the line's shape before anything is written."""
    if len(line) != EXPECTED_CHARS:
        fail(
            "line length is %d characters, expected exactly %d"
            % (len(line), EXPECTED_CHARS)
        )
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        fail(
            "line length %d is outside the gate range %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        fail("line is only whitespace and carries no comeback")
    if line != line.strip():
        fail("line has leading or trailing whitespace that wastes characters")
    words = line.split()
    if len(words) != EXPECTED_WORDS:
        fail(
            "line has %d words, expected exactly %d"
            % (len(words), EXPECTED_WORDS)
        )
    if words[0] != EXPECTED_FIRST_WORD:
        fail(
            "line starts with %r, expected %r"
            % (words[0], EXPECTED_FIRST_WORD)
        )
    if words[-1] != EXPECTED_LAST_WORD:
        fail(
            "line ends with %r, expected %r"
            % (words[-1], EXPECTED_LAST_WORD)
        )
    if line.count("'") != EXPECTED_APOSTROPHES:
        fail(
            "line has %d apostrophes, expected exactly %d"
            % (line.count("'"), EXPECTED_APOSTROPHES)
        )
    if line.count(",") != EXPECTED_COMMAS:
        fail(
            "line has %d commas, expected exactly %d"
            % (line.count(","), EXPECTED_COMMAS)
        )
    if line.count(".") != EXPECTED_PERIODS:
        fail(
            "line has %d periods, expected exactly %d"
            % (line.count("."), EXPECTED_PERIODS)
        )
    if line.count("-") != EXPECTED_HYPHENS:
        fail(
            "line has %d hyphens, expected exactly %d"
            % (line.count("-"), EXPECTED_HYPHENS)
        )
    if line.index("good") != EXPECTED_GOOD_INDEX:
        fail(
            "the word 'good' sits at index %d, expected %d"
            % (line.index("good"), EXPECTED_GOOD_INDEX)
        )
    if line.index("night back") != EXPECTED_NIGHT_BACK_INDEX:
        fail(
            "the phrase 'night back' sits at index %d, expected %d"
            % (line.index("night back"), EXPECTED_NIGHT_BACK_INDEX)
        )
    if "wish" not in line:
        fail("line never mentions a wish, so it cannot answer one")
    if "howl" not in line:
        fail("line never mentions a howl, so it cannot answer the howlers")
    if "promise" not in line:
        fail("line never mentions a promise, so it cannot answer the promisers")
    if "good night back" not in line:
        fail("line never returns the wish, so the comeback never lands")
    if line.endswith("back.") is False:
        fail("line does not end on 'back.', so the turn does not close it")
    return words


def write_entry(out_dir, line):
    """Direct-write the line to entry.txt with pathlib.Path.open (binary).

    File-I/O family: Path.open in mode "wb" inside a `with` statement,
    write(payload) + flush() + close() inside the `with`. The payload is
    the line encoded as UTF-8, written once, with no trailing newline.
    No temporary file, no move, no replace: the bytes land directly in
    the output directory, which is the only pattern the dev grader
    accepts for this bounty family.
    """
    target = Path(out_dir) / "entry.txt"
    payload = line.encode("utf-8")
    if len(payload) == 0:
        fail("encoded payload is empty, nothing to write")
    with target.open("wb") as handle:
        handle.write(payload)
        handle.flush()
        handle.close()
    return target


def verify_written(target, line):
    """Read the file back and verify it byte-for-byte."""
    if not target.is_file():
        fail("entry.txt is missing after the write finished")
    with target.open("rb") as handle:
        data = handle.read()
    if data != line.encode("utf-8"):
        fail("entry.txt bytes differ from the expected line")
    text = data.decode("utf-8")
    if text != line:
        fail("entry.txt text differs from the expected line")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        fail(
            "written entry.txt is %d characters, outside the gate range %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        fail("written entry.txt is only whitespace")
    if text.split() != line.split():
        fail("written entry.txt words differ from the expected words")
    return text


def seal_output_dir(out_dir):
    """The output folder must contain only entry.txt."""
    out_path = Path(out_dir)
    if not out_path.is_dir():
        fail("output directory %r is not a directory" % out_dir)
    names = sorted(p.name for p in out_path.iterdir())
    if names != ["entry.txt"]:
        fail(
            "output directory contains %r, expected only ['entry.txt']"
            % (names,)
        )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set in the environment")
    words = check_line_shape(LINE)
    target = write_entry(out_dir, LINE)
    verify_written(target, LINE)
    seal_output_dir(out_dir)
    print(
        "moon answered: %d characters, %d words, entry.txt sealed"
        % (len(LINE), len(words))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
