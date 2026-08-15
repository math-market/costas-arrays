#!/usr/bin/env python3
"""Deterministic checker for Costas arrays.

A Costas array of order n is a permutation p of {1..n} — read as a dot at
(column i, row p[i]) — whose n(n-1)/2 displacement vectors between pairs of dots
are all distinct. Equivalently, for every horizontal shift h, the differences
p[i+h] - p[i] are pairwise distinct.

That equivalence is what makes this exactly checkable in O(n^2) with no
floating point and no search: the property is a finite conjunction of integer
inequalities.

Input JSON:
    {"n": 32, "p": [3, 6, 12, ...]}     one-based permutation, p[i] is the row
                                        of the dot in column i

Exit codes: 0 = VALID, 1 = INVALID (not a Costas array), 2 = malformed input.
"""
import json, sys


def die(msg, code=2):
    print(f"REJECTED: {msg}")
    sys.exit(code)


def main():
    if len(sys.argv) != 2:
        die("usage: check.py <submission.json>")
    try:
        with open(sys.argv[1]) as f:
            data = json.load(f)
    except Exception as e:
        die(f"could not read the submission as JSON: {e}")
    if not isinstance(data, dict) or "p" not in data or "n" not in data:
        die('the submission must be a JSON object with keys "n" and "p"')
    n, p = data["n"], data["p"]
    if not isinstance(n, int) or n < 1:
        die(f'"n" must be a positive integer, got {n!r}')
    if not isinstance(p, list) or len(p) != n:
        die(f'"p" must be a list of exactly n = {n} entries, got {len(p) if isinstance(p, list) else type(p).__name__}')
    if not all(isinstance(x, int) for x in p):
        die("every entry of p must be an integer")
    if sorted(p) != list(range(1, n + 1)):
        missing = sorted(set(range(1, n + 1)) - set(p))
        die(f"p is not a permutation of 1..{n}" + (f" (missing {missing[:5]})" if missing else ""))

    # The Costas condition, shift by shift. Reported with a witness, so a
    # rejection tells the submitter exactly which pairs collided.
    for h in range(1, n):
        seen = {}
        for i in range(n - h):
            d = p[i + h] - p[i]
            if d in seen:
                j = seen[d]
                print(f"INVALID  repeated displacement vector ({h}, {d}): "
                      f"columns {j+1}->{j+1+h} and {i+1}->{i+1+h} "
                      f"(rows {p[j]}->{p[j+h]} and {p[i]}->{p[i+h]})")
                sys.exit(1)
            seen[d] = i

    print(f"VALID  Costas array of order {n}")
    sys.exit(0)


if __name__ == "__main__":
    main()
