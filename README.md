# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/gemarizkyu/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88-entry/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/gemarizkyu/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88-entry/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A small deterministic Python program built for make.fun's
"JSON Cleanup Sprint" bounty. Running it writes one text
to `entry.txt`: the source of a Node.js 22 program that
cleans a JSON array of records.

The Node program reads the array from stdin, keeps the
first record for each `id` in a single `Map` pass (later
duplicates, whatever data they carry, are dropped), sorts
the survivors by ascending numeric `id` — negatives and
large safe integers included, compared with `>` / `<` so
nothing rounds at the extremes — and writes exactly the
resulting JSON array to stdout, every field preserved.
An empty array returns an empty array.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
echo '[{"id":2,"v":"b"},{"id":-1},{"id":2,"v":"dup"}]' | node out/entry.txt
# [{"id":-1},{"id":2,"v":"b"}]
```

## Determinism

The program writes the same fixed text on every run: no
randomness, no network access, no clock, no model calls.
Two runs produce byte-identical output, inside the
1000-character gate.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6?ref=yyra59b6)</sub>
