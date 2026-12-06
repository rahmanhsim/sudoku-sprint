# Sudoku Sprint Solver

Fast batch Sudoku solver for [The 64-Grid Sudoku Sprint](https://make.fun/c/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a).

![Competition](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a.svg)
![Rank](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a/rahmanhsim/sudoku-sprint/rank.svg)
![Reward](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a/rahmanhsim/sudoku-sprint/reward.svg)

## What it does

Reads a batch of up to 64 standard 9x9 Sudoku grids from `/input/<id>.in`
(first line N, then N lines of 81 ASCII digits, 0 = empty) and writes one
81-digit solution line per grid to `/output/<id>.out`, in input order.

## Method

- Per-grid bitmask backtracking: rows/columns/boxes as 9-bit masks of used digits.
- Naked + hidden singles propagation to a fixpoint, then MRV branching.
- A 512-entry candidate table (count + lowest set bit) for the hot loop.
- Raw POSIX I/O (`os.open`/`os.read`/`os.write`), `os._exit(0)` to skip cleanup.
- Deterministic: the same input always yields byte-identical output.

## Run

```sh
python3 main.py
```

Python 3.13, standard library only.
