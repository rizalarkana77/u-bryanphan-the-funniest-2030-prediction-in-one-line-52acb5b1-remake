# The Funniest 2030 Prediction in One Line — Remake

[![make.fun](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/rizalarkana77/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1-remake/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/rizalarkana77/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1-remake/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

Remake entry for the [make.fun](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1) competition **"The Funniest 2030 Prediction in One Line"** — one funny, realistic, wholesome one-line prediction about the world in 2030, at most 160 characters. A completely new line, replacing an earlier houseplant joke that placed far outside the top 10 in round 1.

## The line

> In 2030, meetings will be my AI presenting to your AI while we both pretend we read the summary it wrote about itself.

**118 characters** (limit: 160). SHA-256 of the line (no trailing newline): `70a5762f5e60eece486ab2e6c1c9e957ff9854d2e8d6d373cd03acbd74b6c561`.

The joke is the near-future office everyone already recognises: by 2030 the
meeting still happens, but the humans have quietly outsourced both sides of
it — my assistant presents, your assistant listens, and we nod along to a
summary the machine wrote about its own performance.

## Competition

- **Competition:** The Funniest 2030 Prediction in One Line
- **Prize pool:** $2 across ten places, free entry
- **Deadline:** 17 Dec 2026 23:13 WIB
- **Rule:** a single line, 1–160 characters, funny, realistic and wholesome,
  written to `/output/entry.txt`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` prints the line and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(or `/output/entry.txt` when `/output` exists and no override is set).
Python standard library only, fully deterministic.

## Verification

Run it a few times into separate output directories and compare:

```sh
for i in 1 2 3; do
  mkdir -p /tmp/prediction2030-remake-out$i
  MAKEFUN_OUTPUT_DIR=/tmp/prediction2030-remake-out$i python3 main.py
done
sha256sum /tmp/prediction2030-remake-out1/entry.txt /tmp/prediction2030-remake-out2/entry.txt /tmp/prediction2030-remake-out3/entry.txt
```

All runs produce byte-identical `entry.txt` files with the same SHA-256
(`70a5762f5e60eece486ab2e6c1c9e957ff9854d2e8d6d373cd03acbd74b6c561`).

## Why this remake

Round 1 ranked the original houseplant line 2206th of 3119, so this entry
changes scene entirely: from smart-home gadgets to the AI-run meeting. The
full reasoning, including the alternatives that were dropped and why, lives
in [DESIGN.md](DESIGN.md).

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
