# Combinatorics Final Project

Python emulations and solvers for three impartial games: **Top Entails**,
**Eatcakes** and the five **Nonrepeating Nim** variants, in normal and misère
play. No dependencies beyond Python 3.

The patterns found, with proofs, are in [FINDINGS.md](FINDINGS.md).

## Files

| File | What it does |
|---|---|
| `core.py` | `mex`, `nim_sum`, and a brute-force win/lose and Grundy solver |
| `top_entails.py` | rules, stack nim-values with loony stacks, misère rule |
| `eatcakes.py` | rules (both readings), suspense numbers |
| `nonrepeating_nim.py` | the five variants, per-heap Grundy values |
| `play.py` | play any game against a perfect opponent |
| `verify.py` | checks every claim in FINDINGS.md by exhaustive search |

## Run

```
python3 top_entails.py        # value tables
python3 eatcakes.py
python3 nonrepeating_nim.py
python3 verify.py             # 25 checks

python3 play.py top_entails 5 7
python3 play.py eatcakes 3x4 2x2 --misere
python3 play.py long_local 3 4 5 --computer-first
```
