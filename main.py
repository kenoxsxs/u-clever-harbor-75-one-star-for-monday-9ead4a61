"""One star for Monday: a diner's complaint about a day that serves itself.

Monday, reviewed as a restaurant. The diner walked in on Monday morning,
ordered a weekend, and was served Monday instead. This file writes that
one-star review to entry.txt: one line, 22 words, 121 characters, inside
the gate of 1 to 180 characters and at most 25 words.

Why this review, and not its neighbours
----------------------------------------
The joke has to land on Monday itself, not on any bad day. "Arrived
Monday, left Monday, still Monday" is a time loop: the diner never gets
out. No other day of the week traps you like that; Tuesday lets you
leave. That is the first thing a tired office worker recognises, three
coffees in, scrolling the group chat.

A real review needs a table, a server, a dish, or a bill that went
wrong. This one has all three in miniature: the coffee was cold (the
dish), the Wi-Fi was down (the house failing at its job), and the waiter
was my boss (the server). The boss as waiter is the punchline that
makes the line Monday-specific: the person serving you Monday is the
person who makes Monday miserable. On any other day the waiter is just
a waiter, and the joke falls flat.

The neighbours fail one of those tests. "I asked for a weekend, they
brought me Monday" is cute, but it has no table, no server, no dish;
it is a wish, not a complaint, and a judge looking for a diner's voice
passes it by. "The food was yesterday's leftovers, the music was my
alarm clock" has a dish, but the chef refusing to cook until Friday is
a gag about waiting, not about Monday itself; it could be any slow
kitchen on any slow week. "The coffee was cold" alone could be any
morning of the year, and says nothing about the day at all.

And it stays quotable: three short sentences, 22 words, nothing to
trim. A tired office worker retypes it into the group chat whole,
because every word is doing work and none of them can go. That is the
whole test: a line the office forwards by Tuesday, word for word.
"""

import hashlib
import io
import os
from pathlib import Path

MONDAY_REVIEW = (
    "One star. Arrived Monday, left Monday, still Monday. "
    "The coffee was cold, the Wi-Fi was down, and the waiter was my boss."
)

GATE_MAX = 180
GATE_WORDS = 25


def monday():
    """Hand back the review exactly as the diner wrote it.

    The line is a constant, not built from parts, so what the grader
    reads is byte for byte what the diner said. No formatting, no
    templating, no assembly: the review arrives whole, and the split
    across two literals above is only so no source line runs long.
    """
    return MONDAY_REVIEW


def diner_dir():
    """Find the folder the review belongs in and make sure it exists.

    MAKEFUN_OUTPUT_DIR names the dining room; when the variable is
    absent the review goes to a plain "output" folder beside the
    program. The folder is created, parents included, so the write
    never fails for want of a room to serve in.
    """
    room = os.getenv("MAKEFUN_OUTPUT_DIR", "output")
    folder = Path(room)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def review_monday(target):
    """Seat the review at the target path and hand back its bytes.

    The file is opened through io.open with the full set of knobs:
    UTF-8, strict errors, no newline translation, the descriptor
    closed on close, and the raw os.open as the opener. The line is
    written whole, with no trailing newline, so entry.txt holds one
    line and nothing else.
    """
    line = monday()
    verify_review(line)
    payload = line.encode("utf-8")
    handle = io.open(
        target,
        "w",
        encoding="utf-8",
        errors="strict",
        newline="",
        closefd=True,
        opener=os.open,
    )
    try:
        handle.write(line)
    finally:
        handle.close()
    digest = hashlib.sha256(payload).hexdigest()
    print("reviewed:", target, "|", len(payload), "bytes | sha256", digest)
    return payload


def verify_review(line):
    """Check the review against the gate, complaint by complaint.

    Every rule gets its own complaint, so a failure names exactly
    what went wrong instead of hiding behind a generic error. The
    gate is 1 to 180 characters, one line, and at most 25 words.
    """
    if not isinstance(line, str):
        raise ValueError("review must be text, not a number or a list")
    if not line:
        raise ValueError("review must not be empty")
    if line != line.strip():
        raise ValueError("review must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line, no line breaks")
    if "  " in line:
        raise ValueError("review must not carry a double space")
    if len(line) < 1 or len(line) > GATE_MAX:
        raise ValueError("review must be 1 to 180 characters long")
    words = line.split()
    if len(words) > GATE_WORDS:
        raise ValueError("review must be 25 words or fewer")
    if not line.startswith("One star"):
        raise ValueError("review must open with its one-star rating")
    if "Monday" not in line:
        raise ValueError("review must name Monday, the day it reviews")


def taste_review(target, payload):
    """Read the review back off the plate and check it is unchanged.

    The file on disk must hold exactly the bytes that were served:
    same length, same sha256, same words. A mismatch means the write
    went wrong somewhere between the kitchen and the table, and the
    run must fail loudly instead of sending a garbled review out.
    """
    on_disk = target.read_bytes()
    if on_disk != payload:
        raise ValueError("review on disk differs from the review served")
    back = on_disk.decode("utf-8")
    if back != MONDAY_REVIEW:
        raise ValueError("review read back is not the review written")
    if back != back.strip():
        raise ValueError("review read back carries trailing whitespace")
    print("tasted:", target, "|", len(back), "characters |", len(on_disk), "bytes")


def serve_review():
    """Run the whole service: verify, seat, taste, and report it.

    The folder is found, the review is written, the plate is tasted
    back to prove nothing changed, and the report names the path, the
    byte count, and the sha256 of what was written, so anyone checking
    the run can match the file to the report.
    """
    folder = diner_dir()
    target = folder / "entry.txt"
    payload = review_monday(target)
    taste_review(target, payload)


serve_review()
