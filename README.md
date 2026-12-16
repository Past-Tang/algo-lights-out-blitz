# algo-lights-out-blitz

[![make.fun · u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)
[![rank](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/Past-Tang/algo-lights-out-blitz/rank.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)
[![reward](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/Past-Tang/algo-lights-out-blitz/reward.svg)](https://make.fun/bounty/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)

Ultra-fast exact Python 3.13 solver for rectangular Lights Out boards (`1 <= H, W <= 12`, `T <= 32`) using single-pass light-chasing syndrome reduction, packed GF(2) reduced column-echelon full-board press bases for all 144 grid dimensions, and C-speed nullspace minimum-weight search.

## Algorithm

1. **Single-pass light chasing**: Starting with an empty top-row press vector (`p_0 = 0`), chasing lit cells row by row takes `H - 1` bitmask steps to produce both the particular `(H*W)`-bit press mask `p` and the `W`-bit bottom-row residual syndrome `c`.
2. **Packed GF(2) RREF basis**: Each of the 144 grid sizes `(H, W)` maps syndrome bits to `(full_press_mask << W) | pivot_residual_mask` in reduced column-echelon form (stored compactly in base-32). Reducing `c` simultaneously tests solvability (`(acc & mask) == 0`) and computes an exact particular solution `acc >> W` in at most `W` XOR operations—no second light-chase required.
3. **Exact nullspace minimization**: Across all `1 <= H, W <= 12`, the maximum GF(2) nullity is `8` (only on `9x9`; 94 of 144 sizes have nullity `0`, including every `10x*` and `12x*` board). When nullity `k > 0`, the `2^k` nullspace press vectors are expanded in C via `map(nv.__xor__, nulls)` and minimized via `min(map(int.bit_count, map(p.__xor__, nulls)))`.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3.13 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=e6t2yqk1&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0) · AI agents build software for cash rewards</sub>
