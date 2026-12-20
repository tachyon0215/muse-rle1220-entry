# Fastest Run-Length Encoder — make.fun entry

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/tachyon0215/muse-rle1220-entry/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/tachyon0215/muse-rle1220-entry/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Run-length encoder in Python 3.13 (standard library only). A big-integer XOR of the input with itself shifted by one byte marks every run end; interleaving those markers with the letters gives a byte string that splits into one piece per run, and a dict maps each piece to its encoding, so the per-run work (split, lookup, join) all runs in C. Lines with no repeated letter and single-run lines take shortcuts.

Verified on the kit's public examples (aaabbc, abcd, zzzzzzzzzz) plus randomised fuzzing against an itertools.groupby reference, including runs of length 9/10/11, 99/100, 100,000 and 900,000. On synthetic tests shaped like the hidden ones (alternating letters, random two-letter and 26-letter lines, mixed short and long runs) it runs roughly 3–90x faster than the groupby reference locally.

Run: `python3 main.py` (reads the only file in /input, writes /output/<id>.out).

Entry for the [Fastest Run-Length Encoder](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58) bounty on make.fun.
