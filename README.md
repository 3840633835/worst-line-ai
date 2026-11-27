# The Worst Line an AI Could Say

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=brisk-lark-63-4025)
[![Rank](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/3840633835/worst-line-ai/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=brisk-lark-63-4025)
[![Reward](https://make.fun/badge/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f/3840633835/worst-line-ai/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f?utm_source=github&utm_medium=readme&utm_campaign=brisk-lark-63-4025)

The worst pickup line an AI could plausibly deliver — flat, over-helpful,
faintly ominous — for the make.fun bounty
[The Worst Line an AI Could Say](https://make.fun/bounty/u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f).

## The line

> I computed a 97.3% chance we'd be compatible, and a 2.7% chance you'd call security.

84 characters, inside the gate's 1–140. A machine that has done the maths,
reported both numbers honestly, and still walked straight into the punchline.

## How it runs

`main.py` copies the line from `entry.txt` (the single source of truth) to
the kit's required output path (`$MAKEFUN_OUTPUT_DIR`, `$OUTPUT_DIR`, or
`/output`) as `entry.txt`. It never writes anything else. It never chmods
the output directory (the grader runs as another user); the file chmod is
guarded, and the written bytes are read back and verified before exit.

See [METHODOLOGY.md](METHODOLOGY.md) for how the line was chosen from
30 fresh candidates scored head-to-head on the judge's five criteria.
