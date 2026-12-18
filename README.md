# Witness Protection in a Taxi

[![make.fun competition](https://img.shields.io/badge/make.fun-The%20Funniest%20One--Line%20Excuse-blue)](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
[![GitHub repository](https://img.shields.io/badge/GitHub-umbrella--07f2cf68--v2--20261218-black)](https://github.com/miuoas47-gif/umbrella-07f2cf68-v2-20261218)

An entry for the make.fun competition
[The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain](https://make.fun/competitions/u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68)
(slug: `u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68`).

Repository: https://github.com/miuoas47-gif/umbrella-07f2cf68-v2-20261218

`main.py` (Python standard library only, no network, no arguments)
writes one funny line — the umbrella's own excuse for vanishing in
the rain — to `entry.txt` in `$OUTPUT_DIR`, else
`$MAKEFUN_OUTPUT_DIR`, else `/output`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Or write to a directory of your choice:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc).
