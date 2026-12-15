# Deny Everything — The Golden Retriever Sofa Cushion Contest

[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/xantuyz/deny-everything-01/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/xantuyz/deny-everything-01/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

An editorial cartoon of a golden retriever sitting proudly in the
crater of a sofa cushion that has well and truly exploded — white
stuffing everywhere, a tuft stuck on its nose, one ear flipped back,
front paws placed neatly together, and the unshakeable calm of a dog
who is certain nothing happened. The joke needs no caption: the burst
seam, the drift of fluff, and where the dog has chosen to sit tell
the whole story.

## How it works

The cartoon was rendered at build time and ships in this repository
as `entry.png` (1024×1024 PNG, about 0.5 MB). `main.py` is
standard-library only — the grading sandbox has no imaging libraries
installed — and copies `entry.png` into the output directory
(`sys.argv[1]` if given, else `MAKEFUN_OUTPUT_DIR`, else `/output`),
then verifies the PNG signature, dimensions, size, and SHA-256 of
what landed.

Run it locally:

```sh
python3 main.py /tmp/out
```

## Files

- `main.py` — entrypoint (stdlib only)
- `entry.png` — the finished cartoon, 1024×1024
- `render.py` — build-time notes: how the final picture was produced
  and fitted to the gate (not run by the grader)
- `LICENSE` — MIT
