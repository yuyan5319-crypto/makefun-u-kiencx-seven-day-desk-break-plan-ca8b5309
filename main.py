#!/usr/bin/env python3
"""Seven-day desk-break plan: build the entry text and write it out.

What this program does: it turns a small table of seven daily
routines into one short plan for office workers and saves it as
``entry.txt`` under ``$MAKEFUN_OUTPUT_DIR`` (``/output`` when the
variable is unset), where the grader picks it up.

Every routine fits in five minutes, needs no gear, and happens right
at the desk. Each line says which part of the body it helps, the time
of day to do it, the exact moves with counts or hold times, and ends
with the same slow-breathing finish. The opening line carries the one
safety rule for the whole week: go gently and stop if anything hurts.

The output is fixed text. There is no network access, no randomness
and no input besides the table below, so repeated runs are identical.
"""

from pathlib import Path
import os

LIMIT = 1000
CLOSER = "end: 3 slow breaths"

OPENING = (
    "7-Day Desk-Break Plan: 5 min a day, no gear, at your desk. "
    "Move gently; stop if anything hurts."
)

ROUTINES = [
    {
        "day": 1,
        "when": "10:00",
        "part": "Neck",
        "mins": 4,
        "moves": (
            "chin tucks x10; ear to shoulder 15s a side; "
            "shoulder rolls x10 both ways"
        ),
    },
    {
        "day": 2,
        "when": "15:00",
        "part": "Eyes",
        "mins": 4,
        "moves": (
            "look 20 ft away 20s x3; slow blinks x10; "
            "palms over shut eyes 30s"
        ),
    },
    {
        "day": 3,
        "when": "10:00",
        "part": "Shoulders",
        "mins": 4,
        "moves": (
            "arms up, reach 10s x3; pinch blades 5s x6; "
            "hug arm to chest 15s a side"
        ),
    },
    {
        "day": 4,
        "when": "15:00",
        "part": "Back",
        "mins": 5,
        "moves": (
            "chair twist 15s a side; hands behind head, "
            "elbows out 10s x3; stand, hands on hips, arch gently 5s x3"
        ),
    },
    {
        "day": 5,
        "when": "10:00",
        "part": "Posture",
        "mins": 4,
        "moves": (
            "sit tall, feet flat 30s x2; wall angels x8 "
            "standing; chin tucks x10"
        ),
    },
    {
        "day": 6,
        "when": "15:00",
        "part": "Wrists",
        "mins": 4,
        "moves": (
            "wrist circles x10 both ways; fingers wide 5s x5; "
            "palms pressed 15s; shake hands 10s"
        ),
    },
    {
        "day": 7,
        "when": "10:00",
        "part": "Reset",
        "mins": 5,
        "moves": (
            "chin tucks x5; shoulder rolls x5 both ways; "
            "twist 10s a side; gaze far away 20s"
        ),
    },
]


def format_routine(routine):
    """Render one day as a single line of the plan."""
    return (
        f"Day {routine['day']}, {routine['when']} {routine['part']} "
        f"({routine['mins']} min): {routine['moves']}; {CLOSER}."
    )


def render_plan():
    """Join the opening line with one line per routine."""
    rendered = [OPENING]
    rendered.extend(format_routine(item) for item in ROUTINES)
    return "\n".join(rendered)


def check_output(text):
    """Make sure the plan fits the gate and the brief's own rules."""
    if not text.strip():
        raise ValueError("plan came out empty")
    if len(text) > LIMIT:
        raise ValueError(f"plan is {len(text)} chars, over the {LIMIT} limit")
    rows = text.split("\n")
    if len(rows) != len(ROUTINES) + 1:
        raise ValueError(f"expected {len(ROUTINES) + 1} lines, got {len(rows)}")
    if "stop if anything hurts" not in rows[0]:
        raise ValueError("opening line lost the safety rule")
    for item, row in zip(ROUTINES, rows[1:]):
        if not row.startswith(f"Day {item['day']}, {item['when']}"):
            raise ValueError(f"day {item['day']} line has the wrong label")
        if f"({item['mins']} min)" not in row:
            raise ValueError(f"day {item['day']} line lost its duration")
        if item["mins"] > 5:
            raise ValueError(f"day {item['day']} runs longer than 5 minutes")
        if item["part"] not in row:
            raise ValueError(f"day {item['day']} line lost its body part")
        if not row.endswith(CLOSER + "."):
            raise ValueError(f"day {item['day']} line lost its breathing finish")


def main():
    text = render_plan()
    check_output(text)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text + "\n":
        raise ValueError("what was written does not match the plan")
    if not 1 <= len(back.strip()) <= LIMIT:
        raise ValueError("written entry falls outside the 1-1000 gate")


if __name__ == "__main__":
    main()
