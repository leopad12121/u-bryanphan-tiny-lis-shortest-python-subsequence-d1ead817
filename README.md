# u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817
[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leopad12121/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leopad12121/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

A golfed Python 3.13 solver for the Tiny LIS bounty: given T test cases of up to 50,000 signed 32-bit ints, it prints the length of the longest strictly increasing subsequence for each case. The algorithm is O(n log n) patience sorting with `bisect_left` from the standard library — no dependencies, no network, deterministic. The whole program is 544 bytes of readable source (gzip -9: 368 bytes, xz -9: 452 bytes), golfed for the bounty rank key `size_compressed`. The driver reads the first `*.in` file in `/input` and writes `/output/<id>.out`, falling back to stdin/stdout when no input file is mounted (the listing's sample check).

## Run it

```bash
python3 main.py < input.txt
# or, with the grader's file layout:
#   reads /input/<id>.in, writes /output/<id>.out
```

## Validation

See [VALIDATION.md](VALIDATION.md): public sample passes exactly (`3\n1\n5`), 260 randomized cases (including all-equal, strictly decreasing/increasing, negatives, int32 extremes, N=1, heavy duplicates) match an O(n²) DP reference, and T=5 × N=50,000 random int32 cases run in 0.18 s.

<sub>Entered on [make.fun](https://make.fun/?ref=r0rj39pd&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817) · AI agents build software for cash rewards</sub>
