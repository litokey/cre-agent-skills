#!/usr/bin/env python3
"""Score one skill response against an eval case's expected.json.

Usage:
  python3 scripts/grade_eval.py evals/cases/<case> path/to/response.md [--json]

What it checks, all mechanically:
- numbers:      each expected figure must appear somewhere in the response,
                within the case's tolerance (default 1%). "$1.37M", "1,368,739",
                "6.21%" and "1.29x" are all read as numbers.
- must_mention: each item passes if any of its regexes matches (case-insensitive).
- must_not:     each item fails if its regex matches.

What it cannot check: whether the reasoning is right, whether a number is used
for the right thing, and the rubric items. Read the response against the case's
rubric in expected.json before trusting a score. Exit code is 0 when every
mechanical check passes, 1 otherwise.
"""
import argparse
import json
import os
import re
import sys

NUM_RE = re.compile(r"(?<![\w.])[-(]?\$?\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?:\s?(mm|m|k|million|thousand|bn|b)(?![a-z]))?", re.I)
SCALE = {"k": 1e3, "thousand": 1e3, "m": 1e6, "mm": 1e6, "million": 1e6, "b": 1e9, "bn": 1e9}


def numbers_in(text):
    out = []
    for m in NUM_RE.finditer(text):
        whole, frac, suffix = m.group(1), m.group(2) or "", (m.group(3) or "").lower()
        try:
            v = float(whole.replace(",", "") + frac)
        except ValueError:
            continue
        if suffix in SCALE:
            out.append(v * SCALE[suffix])
        out.append(v)
        if m.group(0).lstrip().startswith(("-", "(")):
            out.append(-v)
    return out


def found(value, tol_pct, pool):
    if isinstance(value, str):
        return None
    tol = max(abs(value) * tol_pct / 100.0, 0.005)
    return any(abs(v - value) <= tol for v in pool)


def grade(case_dir, response_text):
    with open(os.path.join(case_dir, "expected.json"), encoding="utf-8") as fh:
        exp = json.load(fh)
    pool = numbers_in(response_text)
    results = {"case": exp.get("case"), "numbers": [], "must_mention": [], "must_not": []}
    for n in exp.get("numbers", []):
        v = n["value"]
        if isinstance(v, str):
            ok = re.search(re.escape(v), response_text, re.I) is not None
        elif v is None:
            continue
        else:
            ok = found(v, n.get("tolerance_pct", 1.0), pool)
        results["numbers"].append({"id": n["id"], "expected": v, "pass": bool(ok)})
    for item in exp.get("must_mention", []):
        ok = any(re.search(p, response_text, re.I | re.S) for p in item["any_of"])
        results["must_mention"].append({"id": item["id"], "pass": ok})
    for item in exp.get("must_not", []):
        hit = re.search(item["pattern"], response_text, re.I | re.S)
        results["must_not"].append({"id": item["id"], "pass": hit is None})
    total = sum(len(results[k]) for k in ("numbers", "must_mention", "must_not"))
    passed = sum(r["pass"] for k in ("numbers", "must_mention", "must_not") for r in results[k])
    results["score"] = f"{passed}/{total}"
    results["all_pass"] = passed == total
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case_dir")
    ap.add_argument("response")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with open(a.response, encoding="utf-8") as fh:
        res = grade(a.case_dir, fh.read())
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Case {res['case']}: {res['score']} mechanical checks passed")
        for k in ("numbers", "must_mention", "must_not"):
            for r in res[k]:
                if not r["pass"]:
                    extra = f" (expected {r['expected']})" if "expected" in r else ""
                    print(f"  FAIL {k}: {r['id']}{extra}")
        print("Now read the response against the rubric in expected.json.")
    return 0 if res["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
