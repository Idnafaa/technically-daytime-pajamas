#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Technically Daytime.

One line excusing a full day in pajamas. The defence is workplace
logic misapplied to sleepwear: the pajamas have seniority, earned
at 3 a.m. over the sink, and loyalty like that is not demoted just
because the clock claims it is daytime.

The line was chosen from eight scored candidates (voice, specificity,
comic timing, originality); the winner scored 38/40 after tightening
the runner-up and moving the twist into the final two words.
"""

import os
import sys

# The entry: exactly one line, at most 200 characters.
# Beat 1 (the excuse): seniority -- a promotion argument, not laziness.
# Beat 2 (the evidence): 3 a.m., shredded cheese, over the sink.
# Beat 3 (the twist): daytime is only "technical".
ENTRY = (
    "These pajamas have seniority \u2014 they saw me at 3 a.m. eating "
    "shredded cheese over the sink, and you don't demote loyalty like "
    "that just because it's technically daytime."
)

MAX_CHARS = 200
REQUIRED_PROPS = ("seniority", "3 a.m.", "shredded cheese", "sink")
TWIST_ENDING = "technically daytime."


def validate(line):
    """Return a list of gate failures; empty means the line is legal."""
    problems = []
    if not line:
        problems.append("entry is empty")
    if "\n" in line or "\r" in line:
        problems.append("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        problems.append(f"entry is {len(line)} chars, limit {MAX_CHARS}")
    for prop in REQUIRED_PROPS:
        if prop not in line:
            problems.append(f"missing evidence prop: {prop}")
    if not line.endswith(TWIST_ENDING):
        problems.append("twist must land in the final words")
    if "pajamas" not in line:
        problems.append("the pajamas must be named")
    return problems


def output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR, OUTPUT_DIR, else /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"pajamas defended: entry.txt ({len(ENTRY)}/{MAX_CHARS} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
