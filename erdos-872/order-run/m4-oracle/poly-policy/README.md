# Completed policy matches on monic F₂[t]

**This is a policy simulator, not an exact minimax solver.** The board contains every nonconstant monic binary polynomial of degree at most `M`, so it has `N = 2^(M+1) − 2` vertices. Each policy plays until no vertex remains. A move deletes itself, its live strict divisors, and its live strict multiples. The endpoint is the total number of plies, including isolated vertices and all moves after the primary policy has run out of positive scores.

## Policies

- P: maximize \(\sum_{d\mid x,\ d\ \text{live proper}}c_d u(d)^2\), where \(u(d)\) is the number of live strict multiples, \(c_d=1\) for irreducibles, and \(c_d\in\{1,.25,.10,.03,0\}\) for composites. `top` restricts to degree `M` whenever any such move remains; `max` restricts to currently maximal live vertices. `top-real` and `max-real` use the `real.cpp` convention on an all-zero score or an empty candidate set: take minimum positive live comparability degree, or highest live label if there is no edge. `top` also uses this fallback when its candidate set is empty.
- S: `topkill` kills the most live proper degree-`M` multiples; `divkill` kills the most live strict multiples of any degree; `prime` plays the lowest-ranked live irreducible, then lowest-ranked live vertex. `anti` sums the weights of the candidate's live strict multiples that are currently maximal. Each such target with `k` live proper divisors has integer weight `round(65536/(1+k))`; this prioritizes targets on the verge of losing their blockers rather than spending moves on targets with many surviving alternatives. When no target can be hit by `topkill`, `divkill` or `anti`, use greatest live comparability degree.
- `label` ranks via the usual monic bit encoding. `reverse` reverses the order **inside every degree**, by complementing coefficients below the monic bit, without changing any polynomial or edge. Positive P ties, and the strict-policy zero ties, prefer the higher rank. `topkill` and `anti` prefer the lower rank. The degree and multiplicity buckets break ties by most recent insertion/update, initially inserted in rank order; thereafter, updates use the same divisor and quotient traversal in both versions. The experiment changes explicit label ties and initialization, not all possible tie-break choices.

`poly.cpp` builds the divisor table by carryless multiplication over all monic divisor–quotient pairs of admissible degree. It generates multiples from the same quotient ranges when needed. Irreducibility is equivalent to having no nonconstant proper divisor in the table. P scores only decrease while eligible, so the priority queue can hold upper bounds and refresh a candidate at the head. Newly maximal candidates are inserted once their last live strict multiple is removed; any outstanding count updates only lower the queued score. The `anti` weights can rise, so their blocker heap also receives increases when a cached upper bound is overtaken.

## Results through degree 20

`matches.csv` has all 4,160 completed cells at `M=8..20`. The table gives the restricted pure-policy row-maximin (take the best P row after minimizing over the four S responses to each row). The `anti` counter is the minimizing column at `M=16..20` for both starters and both rank rules. The row-maximin and column-minimax agree for the settings shown except `M=20`, S-first with `reverse`, where the column-minimax is 233,537. These are properties of the grid, not bounds on the underlying game value.

| M | Board N | P first, label / reverse | S first, label / reverse |
|---:|---:|---:|---:|
| 16 | 131,070 | 22,550 / 22,596 | 16,450 / 16,741 |
| 17 | 262,142 | 41,991 / 42,432 | 31,453 / 31,233 |
| 18 | 524,286 | 82,785 / 82,845 | 62,815 / 62,844 |
| 19 | 1,048,574 | 160,079 / 160,179 | 118,375 / 117,910 |
| 20 | 2,097,150 | 309,315 / 310,069 | 230,052 / 233,494 |

At `M=20`, with P first under `label`, `top-real` against `anti` takes 272,345 plies at full composite weight, 309,315 at `.10`, 298,660 at `.03`, and 285,863 with composite blockers omitted. Against `prime`, `.03` instead takes 435,457. The best tested composite weight depends on the opponent, starter and size: in the `M=20` grid `.10` is best when P starts, while zero is best when S starts. The differences are not always from the opening: at `M=14` against `anti`, full weight and `.03` have the same first two moves but take 5,644 and 6,139 plies. At `M=20` the median absolute change from reversing ties is about 0.34% of the `label` result across fixed matches; the largest change is 3.49%.

### Why the opening is different

At the initial board and `M≥2`, every P score maximizer under either scope contains both monic linears, `t` and `t+1`. If `x` is missing a linear \(\ell\) and has an irreducible factor \(r\) of degree at least 2, let \(y=(x/r)\ell^{\deg r}\). Write \(e=v_r(x)\). All old proper divisors with \(r\)-exponent below \(e\) remain; inject each lost proper divisor \(r^eu\) into the new, proper divisor \(\ell u\). Both terms are composite for \(u\ne1\), and the new divisor has smaller degree and hence more initial strict multiples. If \(u=1\) was lost, the linear term strictly improves on it even at zero composite weight; if it was not lost, there were no lost proper divisors and the linear term is a strict gain. If `x` is instead a pure power of the other linear, replacing one copy by \(\ell\) retains all proper divisors and gains \(\ell\). Thus P-first suppresses both degree-1 moves at once. S-first `topkill`, `divkill` and `prime` play a linear immediately, deleting exactly \(2^M-1=N/2\) vertices. `anti` also opened with a linear in all checked matches. This describes the two policy openings, not optimal play.

### Comparison and local slopes

Measure \(L/N\), \(\rho=L\log N/N\), and the two-point local slope
\[
\alpha_{\mathrm{eff}} =
-\frac{\Delta\log(L/N)}{\Delta\log\log N}.
\]
`fits.csv` gives adjacent and two-step secants, plus five-point trailing least-squares slopes in `log(log N)` (`alpha_fit5`) and `log(log(log N))` (`gamma_fit5`). The size argument `N` always counts vertices: `n−1` for an integer cutoff `n`. The polynomial board also has exactly `I_M` initially isolated vertices, its degree-`M` irreducibles; we report `L/I_M`, not an identification with the integer prime-count floor.

The close comparator for the existing integer `burnsq` policy is polynomial `top-real` at full composite weight: same score and fallback, with a degree-`M` layer replacing the integer upper half. The `topkill`, `divkill` and `prime` comparisons use the P-first historical integer rows in `../../a3-empirical/robustness.csv`. They are arithmetic-matched policies, not isomorphic boards; tie/traversal conventions can differ.

| S policy | F₂[t], `M=19`: plies / \(\rho\) | F₂[t], `M=20`: plies / \(\rho\) | Integers, `n=1,000,000`: plies / \(\rho\) | Five-size \(\alpha\), F₂[t] / integers |
|---|---:|---:|---:|---:|
| `topkill` | 144,511 / 1.911 | 278,334 / 1.932 | 156,767 / 2.166 | .889 / .820 |
| `divkill` | 145,458 / 1.923 | 277,983 / 1.929 | 156,858 / 2.167 | .885 / .818 |
| `prime` | 150,898 / 1.995 | 292,768 / 2.032 | 159,230 / 2.200 | .770 / .803 |

The windows are `M=16..20` and integer cutoffs `10,000..1,000,000`, respectively. The fitted slopes can be numerically close while the normalized lengths differ. The slopes are also sensitive to window and policy: with `top-real` 1 / `topkill`, the last two one-step F₂[t] slopes are 1.087 and .772. For the `label` grid envelope, the five-size slopes are .677 (P-first) and .624 (S-first). These are finite-range descriptions, not a limiting exponent or a universality claim.

## Reproduce and audit

From this directory, using C++20 and Python 3:

```sh
scratch=$(mktemp -d)
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror poly.cpp -o "$scratch/poly"
python3 check.py "$scratch/poly" 10
seq 8 20 | xargs -P 4 -I @ sh -c \
  '"$1/poly" "$2" top,max,top-real,max-real 1,.25,.1,.03,0 topkill,divkill,prime,anti both both > "$1/M$2.csv"' \
  _ "$scratch" @
python3 analyze.py "$scratch" .
```

The Python reference uses polynomial long division (not the C++ multiplication table) over all admissible pairs. It checks every move's side, legality, live-mask size, live divisor and multiple counts, exact maximizing score and tie, deletion, terminal condition, and aggregate row statistics in all **3,200** traces for `M=1..10` (**283,354** plies). The same audit passed with GCC and Clang. A portable GCC build without `-march=native`, with the undefined-behavior sanitizer enabled, passed the `M=1..8` audit and produced byte-identical `M=10` CSV output. The CSV analyzer checks the degree-`M` irreducible count independently using \(\sum_{d\mid M}d I_d=2^M\) and checks the claimed P opening across all grids. A separate 32-match degree-20 run agreed with the corresponding final CSV cells (134.4 s elapsed, 427 MB peak RSS).
