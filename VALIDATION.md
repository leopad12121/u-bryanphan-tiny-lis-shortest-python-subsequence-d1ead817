# Validation — Tiny LIS solver

All checks run on 2026-12-10 against `main.py` (544 bytes).

## 1. Public sample (stdin mode)

Input tokens: `3 6 10 9 2 5 3 7 5 7 7 7 7 7 8 0 1 0 3 2 3 8 4`
Expected output: `3\n1\n5\n`
Result: **PASS** — byte-exact match (verified with `od -c`).

## 2. Randomized brute-force comparison

260 test cases (10 hand-picked edge cases + 250 random small cases, seed 20261210)
compared against an O(n²) DP reference implementation:

- Edge cases: N=1; all equal; strictly decreasing; strictly increasing;
  negatives increasing/decreasing; int32 extremes (-2147483648 / 2147483647);
  duplicates; mixed; a 50-element all-equal run.
- Random cases: N up to 60, value ranges -100..100, -5..5 (heavy duplicates),
  full int32 range, and sorted samples.

Result: **PASS** — all 260 outputs identical to the reference.

## 3. Performance

T=5 test cases × N=50,000 random int32 values (seed 7):
wall time **0.18 s**, outputs 430 / 442 / 434 / 434 / 437.
O(n log n) patience sorting — comfortably within limits.

## 4. File mode (`/input` + `/output`)

`/input` and `/output` do not exist on this machine, so the driver was tested
with a byte-identical shim copy in which only the two directory literals were
rewritten to a scratch dir (`/tmp/lis_filemode/input`, `/tmp/lis_filemode/output`).
Input `abc123.in` (the public sample) produced `abc123.out` containing
exactly `3\n1\n5\n`. Result: **PASS**.

## 5. Sizes

- Raw: 544 bytes
- `gzip -9`: 368 bytes
- `xz -9`: 452 bytes

No compression stub is used: `main.py` is plain readable source, stdlib only
(`os`, `sys`, `bisect`), Python 3.13 compatible.
