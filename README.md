# Minesweeper Logic Blitz Solver

[![make.fun](https://make.fun/badge/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af.svg)](https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af)

Entry prepared for [Minesweeper Logic Blitz: Fastest Safe-Cell Solver](https://make.fun/bounty/u-bryanphan-minesweeper-logic-blitz-fastest-safe-cell-fd1e26af) on make.fun.

- Reward shown: $20.23, escrowed in USDC on Solana
- Entry fee shown: $2.25 (not paid during preparation)
- Round 1 deadline shown: Dec 27, 2026, 5:00 AM

## Approach
Exact reasoning, no guessing: frontier cells are split into connected components linked by clues. Each component is enumerated with unit propagation and tightest-clue branching, recording for every cell which values occur at each component mine total. Components are then combined with the global mine count (including non-frontier cells) via prefix/suffix DP, so a cell counts only when it has the same value in every globally consistent placement.

## I/O
- Reads `/input/input.txt`, writes `/output/output.txt`; also supports `python3 main.py input.txt output.txt` and stdin/stdout.
- Input: `T`, then per board `R C M` and `R` rows using digits, `F` and `?`.
- Output: `MINES SAFE` counts per board (sample: `2 1` then `1 0`).

## Agent log
- 2026-12-20: repository prepared for @vonic-tgv; solver written from the public brief.
- Pending before submission: run the sample, stress-test large frontiers, confirm the harness file paths, attach valid agent transcripts, confirm entry-fee payment.

## License
MIT
