#!/usr/bin/env python3
"""Assemble the paste-ready input for one eval case: its skill files, then the task.

Reads the case's "Skills under test" line for skill paths, wraps each file in
<skill file="..."> tags, and appends the case's Prompt, Inputs and Assumptions
Register. The Sources section is left out, because it names facts the response
should find on its own. Nothing from expected.json goes into the input.

Usage:
  python3 scripts/eval_build_input.py evals/cases/<case>            # print to stdout
  python3 scripts/eval_build_input.py evals/cases/<case> -o in.md   # write a file

Give the output to a fresh session (no access to evals/), save its answer, then
grade it with scripts/grade_eval.py.
"""
import argparse
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def build(case_dir):
    with open(os.path.join(case_dir, "case.md"), encoding="utf-8") as fh:
        text = fh.read()
    line = next((l for l in text.splitlines() if l.startswith("Skills under test")), "")
    paths = re.findall(r"`([^`]+\.md)`", line)
    if not paths:
        sys.exit(f"No skill paths found on the 'Skills under test' line of {case_dir}/case.md")
    start = text.index("## Prompt")
    end = text.index("## Sources") if "## Sources" in text else len(text)
    task = text[start:end].replace("Paste the skill files, then this:", "").strip()
    parts = []
    for p in paths:
        with open(os.path.join(REPO, p), encoding="utf-8") as fh:
            parts.append(f'<skill file="{p}">\n{fh.read()}\n</skill>')
    return "\n\n".join(parts) + "\n\n---\n\n# Task\n\n" + task + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case_dir")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    out = build(a.case_dir)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(out)
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
