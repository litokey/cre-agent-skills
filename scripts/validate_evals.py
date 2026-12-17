#!/usr/bin/env python3
"""Check the eval set in evals/cases/ is well formed.

- every case folder has case.md and expected.json
- expected.json parses and has case, property_type, skills, numbers, must_mention, rubric
- every skill path in expected.json exists in skills/
- every must_mention / must_not regex compiles
- case.md marks assumed numbers with [A] and has an "Assumptions Register" heading
- the numbers match scripts/eval_expected.py (re-derived, not trusted)

Usage: python3 scripts/validate_evals.py
"""
import json
import os
import re
import subprocess
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CASES = os.path.join(REPO_ROOT, "evals", "cases")
REQUIRED = ["case", "property_type", "skills", "numbers", "must_mention", "rubric"]


def main():
    errors = []
    if not os.path.isdir(CASES):
        print("No evals/cases folder.")
        return 1
    cases = sorted(d for d in os.listdir(CASES) if os.path.isdir(os.path.join(CASES, d)))
    for c in cases:
        d = os.path.join(CASES, c)
        case_md = os.path.join(d, "case.md")
        exp_path = os.path.join(d, "expected.json")
        if not os.path.isfile(case_md):
            errors.append(f"{c}: missing case.md")
        else:
            text = open(case_md, encoding="utf-8").read()
            if "[A]" not in text:
                errors.append(f"{c}: case.md has no [A] assumption markers")
            if not re.search(r"(?m)^##\s+Assumptions Register\s*$", text):
                errors.append(f"{c}: case.md lacks '## Assumptions Register'")
        if not os.path.isfile(exp_path):
            errors.append(f"{c}: missing expected.json")
            continue
        try:
            exp = json.load(open(exp_path, encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{c}: expected.json does not parse: {e}")
            continue
        for k in REQUIRED:
            if k not in exp:
                errors.append(f"{c}: expected.json lacks '{k}'")
        if exp.get("case") != c:
            errors.append(f"{c}: expected.json case is '{exp.get('case')}'")
        for s in exp.get("skills", []):
            if not os.path.isfile(os.path.join(REPO_ROOT, s)):
                errors.append(f"{c}: skill path {s} does not exist")
        for item in exp.get("must_mention", []):
            for p in item.get("any_of", []):
                try:
                    re.compile(p)
                except re.error as e:
                    errors.append(f"{c}: bad regex in must_mention {item.get('id')}: {e}")
        for item in exp.get("must_not", []):
            try:
                re.compile(item.get("pattern", ""))
            except re.error as e:
                errors.append(f"{c}: bad regex in must_not {item.get('id')}: {e}")
        for n in exp.get("numbers", []):
            if "label" not in n:
                errors.append(f"{c}: number {n.get('id')} has no label")
    chk = subprocess.run(
        [sys.executable, os.path.join(REPO_ROOT, "scripts", "eval_expected.py"), "--check"],
        capture_output=True, text=True,
    )
    if chk.returncode != 0:
        errors.append("expected.json numbers disagree with scripts/eval_expected.py:\n" + chk.stdout)
    if errors:
        print("Eval validation errors:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"Eval validation passed: {len(cases)} cases.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
