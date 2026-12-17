[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/ciqqqs-stack/makefun-dec17-csvdedupe/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/ciqqqs-stack/makefun-dec17-csvdedupe/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# Fastest CSV Dedupe Sprint in Node

The entry is the short Node program in `main.mjs` (standard library only, no dependencies). For each `/input/<id>.in` it produces `/output/<id>.out` with exact duplicate rows removed, first occurrences kept in original order, the header naturally appearing once, one trailing empty line ignored, and a newline ending every output line. `main.py` exists to place that identical program text into `entry.txt` for the judged-artifact gate.

## How the algorithm stays fast

Each file is read in one go and split on `\n`; there is no CSV field parsing because rows are compared as whole lines, so quoted commas need no special cases. A `Set` tracks lines already emitted — adding a row and checking whether the set grew replaces a separate membership test — and survivors are joined and written once.

- Time: linear in total input bytes, with one Set operation per row.
- Memory: proportional to the unique rows retained.

## Running both pieces

```sh
node main.mjs        # transforms /input/<id>.in into /output/<id>.out
python3 main.py      # writes the program text to entry.txt
```

For the Python step, `entry.txt` lands in `$MAKEFUN_OUTPUT_DIR` when set, otherwise in `/output`.
