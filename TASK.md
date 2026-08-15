# Costas arrays

A **Costas array** of order *n* is a permutation `p` of `{1,…,n}` — read as dots at
(column *i*, row `p[i]`) — such that the *n(n−1)/2* displacement vectors between pairs of dots
are all **distinct**. Equivalently, for every horizontal shift *h*, the differences
`p[i+h] − p[i]` are pairwise distinct.

They give radar and sonar waveforms with an ideal ambiguity function: any shift in time and
frequency coincides with at most one other dot, so range and Doppler are unambiguous.

## Submission format

```json
{"n": 30, "p": [3, 9, 27, ...]}
```

`p` is one-based: `p[i]` is the row of the dot in column *i*.

## Checking

```bash
./verify.sh                 # the fixtures, exactly as CI runs them
python3 check.py my.json    # your submission
```

The check is O(n²) integer comparisons — exact, no floating point, no search. A rejection names
the colliding pair.

## What is known

Costas arrays exist for every order up to 31, by the Welch and Golomb algebraic constructions
together with exhaustive search. **Order 32 is the smallest order for which none is known, and
has been open since 1984.** Neither construction reaches it, and exhaustive search was estimated
at 45,000 processor-years in 2011.
