# Exact Results on Permutation-Fair Dice (OEIS A362633) and Multi-Tournament Schutte Games

Author: **Y Jason** (`y22t19053`) · December 2026

This repository provides machine-verified exact values, closed-form combinatorial proofs, and explicit physical dice constructions for two open problems in dice combinatorics:

1. **OEIS A362633** (*Minimum ordering-frequency spread of n fair k-sided dice*): 12 new exact terms `a(29)..a(40)` (resolving `T(4, 6) = 12`) and the complete closed-form theorem for Row `n = 3` across all `k >= 1`.
2. **Multi-Tournament Schutte Property (arXiv:2604.08790)**: A general non-trivial lower bound proving `f(k - 2, k) = k + 4` for all `k >= 5` (confirming `f(4, 6) = 10` and `f(5, 7) = 11` in Figure 7), plus an explicit six-die, 6-sided (`6d6`) realization of `f(2, 3) = 6`.

## Quick Verification

```bash
python3 verify_all.py
```

## Part I: OEIS A362633 — New Exact Terms & Row n = 3 Closed Form

Let `n` fair `k`-sided dice have distinct face labels `{1, ..., n*k}`. Rolling all `n` dice induces one of `n!` strict total orderings; `T(n, k)` is the minimum possible spread `max_{pi} C(pi) - min_{pi} C(pi)`.

### 1. New Exact Values `a(29)..a(40)`

Extending `A362633` across antidiagonal `n + k = 9` (`0, 1, 0, 14, 16, 6, 2, 1`) and the first four terms of `n + k = 10` (`0, 0, 7, 12`):

| (n, k) | Exact T(n, k) | Frequency Range | Total Rolls | Optimal Dice Face Sets |
| :--- | :---: | :---: | :---: | :--- |
| (3, 6) | 0 | [36, 36] | 216 | {1,6,9,10,14,17}, {2,5,7,12,15,16}, {3,4,8,11,13,18} |
| (4, 5) | 14 | [20, 34] | 625 | {1,8,12,13,20}, {2,7,10,15,18}, {3,6,9,14,19}, {4,5,11,16,17} |
| (5, 4) | 16 | [0, 16] | 1024 | {1,10,11,20}, {2,7,16,17}, {3,6,14,19}, {4,5,15,18}, {8,9,12,13} |
| (6, 3) | 6 | [0, 6] | 729 | {1,13,14}, {2,9,18}, {3,10,17}, {4,12,15}, {5,11,16}, {6,7,8} |
| (7, 2) | 2 | [0, 2] | 128 | {i, 15 - i} for i = 1..7 |
| (3, 7) | 7 | [56, 63] | 343 | {1,6,7,12,13,18,19}, {2,5,8,11,14,17,20}, {3,4,9,10,15,16,21} |
| (4, 6) | 12 | [48, 60] | 1296 | {1,8,12,13,17,24}, {2,7,10,15,18,23}, {3,6,11,14,19,22}, {4,5,9,16,20,21} |

In particular, `T(4, 6) = 12` resolves the exact minimum deviation from permutation fairness for four standard 6-sided dice noted as `T(4, 6) > 0` in the OEIS commentary.

### 2. Complete Closed Form for `T(3, k)`

**Theorem.** For three `k`-sided dice (`k >= 1`):
- `T(3, k) = k` for all odd `k >= 1`;
- `T(3, 2) = T(3, 4) = 2`;
- `T(3, k) = 0` if `6` divides `k`;
- `T(3, k) = 1` for all even `k >= 8` not divisible by `6`.

*Proof.* Let `p_{ij}` be the number of pairs `(x, y) in d_i x d_j` with `x < y`. Adding `C(012) + C(021) + C(201) = k*p_{01}` and `C(012) + C(102) + C(120) = k*p_{12}` and subtracting `sum C(pi) = k^3` gives `C(012) - C(210) = k*(p_{01} + p_{12} - k^2)` and its two cyclic shifts. When `k` is odd, all three differences cannot vanish simultaneously (since `k^2 / 2` is not an integer), so at least one opposite pair differs by a nonzero multiple of `k`, proving `T(3, k) >= k`. Equality holds for the alternating block word `(012)(210012)^m` (`k = 2m + 1`), which gives `C(012) = (k^3 + 5k)/6` and `C(pi) = (k^3 - k)/6` for all other `pi`. For even `k >= 6`, appending copies of the permutation-fair `(3, 6)` block `B_6 = 210012102201021120` to pairwise-balanced base words at `k in {6, 8, 10}` (`p_{ij} = k^2 / 2`) adds a uniform constant `3k^2 + 18k + 36` to all six orderings.

## Part II: Multi-Tournament Schutte Property (arXiv:2604.08790)

### 1. Exact Diagonal Theorem `f(k - 2, k) = k + 4` (`k >= 5`)

**Theorem.** For every integer `k >= 5`, `f(k - 2, k) = k + 4`. In particular, `f(4, 6) = 10` and `f(5, 7) = 11`.

*Proof.* The upper bound `f(k - 2, k) <= 3*f(1) + (k - 5)*f(0) = k + 4` follows from Jeffries' Theorem 2.2. Suppose `tau = {T_1, ..., T_{k-2}}` is an `S_k` `(k - 2)`-set on `|V| = k + 3` vertices. In any single tournament `T` on `k + 3` vertices, let `H` be the set of vertices of out-degree at least `k`, and `h = |H|`. Since `h*k <= h*(h - 1)/2 + h*(k + 3 - h)`, we have `h <= 5` for all `k`. Directing all edges from `H` to `V \ H` classifies all Pareto-maximal `k`-subset coverage patterns into three types:
1. **Type 1 (`h = 1`)**: Source `s` of out-degree `k + 2`, covering only subsets avoiding `s`.
2. **Type 2 (`h = 3`)**: Top 3-cycle `C = {a, b, c}` beating `V \ C`, covering `3k + 1` subsets, all satisfying `|U cap C| <= 1`.
3. **Type 3 (`h = 5`)**: Regular 5-tournament `H` beating `V \ H`, covering `5` subsets.

If `r` tournaments are wrapped in Type 1 (sources `s_1, ..., s_r`) and `q = k - 2 - r` in Type 2 or Type 3, `q = 0` leaves any `k`-subset containing `{s_1, ..., s_{k-2}}` uncovered. For `q >= 1`, pad `{s_1, ..., s_r}` to `S_tilde` of size `r = k - 2 - q`; none of the `r` Type-1 tournaments covers any of the `binom(q + 5, 3)` subsets `U` containing `S_tilde`, while each remaining tournament covers at most `max(3q + 7, 5) = 3q + 7` such subsets. Since `binom(q + 5, 3) - q*(3q + 7) = (q*(q - 1)*(q - 5) + 60)/6 > 0` for all `q >= 1`, at least one `k`-subset goes uncovered.

### 2. Explicit `6d6` Realization of `f(2, 3) = 6`

- `D1 = [12, 12, 14, 14, 19, 19]`
- `D2 = [11, 11, 16, 16, 18, 18]`
- `D3 = [13, 13, 15, 15, 17, 17]`
- `D4 = [3, 3, 4, 8, 38, 49]`
- `D5 = [2, 2, 4, 6, 46, 48]`
- `D6 = [2, 6, 7, 10, 38, 40]`

Across all `binom(6, 3) = 20` three-opponent choices, the fourth player always has a remaining die that strictly beats all three opponents simultaneously in either 1-roll comparison or 2-roll sum comparison (minimum net win-loss margin `+43/1296`).
