#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry.

Writes one short seven-day desk-break plan for office workers to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt; the file the
grader reads). The plan is a plain string constant: one routine a day,
five minutes or less, no equipment, with stretches, eye rest, posture
work and a breathing reset. No network, no randomness, no external
input, so every run produces byte-identical output.
"""

import os

MAX_CHARS = 1000

PLAN = (
    "7-Day Desk-Break Plan: 5 min a day, no equipment, at your desk. "
    "Move slowly; stop if it hurts. "
    "End each day: 3 slow breaths, in 4s, out 6s.\n"
    "Day 1, 10:00 Neck (4 min): chin tucks x10; ear to shoulder, 15s "
    "each side; shoulder rolls x10 each way.\n"
    "Day 2, 15:00 Eyes (4 min): look 20 ft away 20s x3; slow blinks "
    "x10; palms over closed eyes, rest 30s.\n"
    "Day 3, 10:00 Shoulders (4 min): arms overhead, reach up 10s x3; "
    "squeeze shoulder blades 5s x6; arm across chest 15s each side.\n"
    "Day 4, 15:00 Back (5 min): seated twist 15s each side; hands "
    "behind head, elbows wide 10s x3; stand, hands on hips, gentle "
    "arch 5s x3.\n"
    "Day 5, 10:00 Posture (4 min): sit tall, chin level, feet flat "
    "30s x2; stand, wall angels x8; chin tucks x10.\n"
    "Day 6, 15:00 Wrists (4 min): wrist circles x10 each way; fingers "
    "wide 5s x5; prayer stretch 15s; shake hands 10s.\n"
    "Day 7, 10:00 Full reset (5 min): chin tucks x5; shoulder rolls "
    "x5 each way; seated twist 10s each side; look far away 20s."
)


def main() -> None:
    text = PLAN.strip()
    assert text and not text.isspace(), "plan must not be blank"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"plan must be 1-{MAX_CHARS} characters, got {len(text)}"
    )
    lines = text.split("\n")
    assert len(lines) == 8, f"plan must have 8 lines, got {len(lines)}"
    out_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "written entry does not match the plan"
    assert 1 <= len(written.strip()) <= MAX_CHARS, "written entry out of gate"


if __name__ == "__main__":
    main()
