# Full-board tournament, not minimax

Each match starts with every integer `2..n` legal and Prolonger first. A move removes itself, all divisors and all multiples, including when the heuristic family is exhausted. The simulations play until the board is empty. A matrix maximin or minimax restricts **both players** and gives neither bound on the full game.

The **expanded 9×8 matrix** (`tournament.csv` plus `robustness.csv`) has saddle lengths **2,182**, **18,562**, and **156,767** at `10^4, 10^5, 10^6`: `2.010, 2.137, 2.166` times `n/log n`. `burnsq` attains each restricted maximin; `topkill`, `prime`, `topkill` respectively attain the minimax. The five-size fitted logarithmic exponent is `.821`; the log-log fit has exponent `1.981`. The smaller benchmark below illustrates how a few additional legal policies shift the fitted exponent.

| n | Matrix saddle length | fraction of n | length / (n/log n) |
|---:|---:|---:|---:|
| 10,000 | 2,185 | .21850 | 2.0125 |
| 100,000 | 18,045 | .18045 | 2.0775 |
| 1,000,000 | 154,631 | .154631 | 2.1363 |

The saddle at these three sizes is `burn` versus `divkill`. The log-linear fit at `10k, 30k, 100k, 300k, 1M` gives `length/n ≈ 1.462/(log n)^.856`; fitting against `log log n` instead gives `1.141/(log log n)^2.067`. Neither fit distinguishes the eventual order. In an additional **single match**, `burn/divkill` gives 1,348,840 moves at 10,000,000 (2.174 times `n/log n`).

The uncapped all-scale recursive root sweep does **not** crush high-rank fans at these sizes. At `n=10^6`, A4's rank-2/3/4 selectors against `root` see respectively **73.9%, 29.7%, 24.7%** of their upper-half rank families actually played by either player. Against `maxdeg` the fractions are **50.0%, 8.90%, 3.37%**. At `10^7`, the root/max-degree fractions for rank 3 are 32.2%/7.1%, and for rank 4 20.4%/2.1%. Immediate deletion beats the sweep in these matchups. This does not bear on A2's worst-case upper bound or show that these fractions stay positive.

## Strategies and ties

- `fan2/3/4`: A4's exact heavy-star rule on *all* upper-half targets with `Omega(x)=k`, multiplicity included. Set `r=2^k−2`, weight `(r+2)^(#marked slots)`, scaled by the common denominator. Choose the smallest maximum-weight unmarked slot `v`; in its live star require every slot with frequency **strictly above `r/(r+1)`**. Among admissible targets maximize the sum of live proper-divisor comparability degrees, then the value of the target. This is the published `a4fe04e` rule, not a subset-only board simulation.
- `nested`: A1's successive conditional maximum-star selector (`6485be8`) for all upper-half targets with **at most 32 nontrivial proper divisors**. Use exact weights proportional to `2^(-#unmarked)`; this is a truncation of its target family, not the full all-rank selector. Both selectors count opponent target plays, mark only Prolonger's target slots, and fall back to `lowdeg` after target exhaustion.
- `burn`: among all upper-half legal moves maximize the sum of the **numbers of live strict multiples** of their live proper divisors. This deletes several dangerous Shortener choices at once. Break ties toward larger moves; after this sum reaches zero, use `lowdeg`.
- Additional strategies `burnsq` and `burnsqrt` sum respectively the squares and the integer-scaled square roots of these counts instead. `topkill` takes the lower move killing the most live upper-half targets. `rare` weights each upper-half target by `floor(4096/(1+#initial proper slots))`. These two greedily break ties toward smaller moves and revert to `maxdeg` when no upper-half target can be hit by a proper divisor.
- `lowdeg`: minimum positive comparability degree; if none, largest legal. `largest`: largest legal.
- `maxdeg`: greatest live strict comparability degree. `divkill`: greatest number of live strict multiples, then `maxdeg` when no strict multiple remains. `prime`: smallest live prime, then smallest legal.
- `root`: use *all* divisibility-minimal `t>1` with `t*spf(t)>n` (including singleton cones). Respond inside an already-active cone after a repeat entry, recursively by the same rule on its quotient. Otherwise fire the first live root in decreasing quotient weight (increasing `t`). When no fresh root remains, finish remaining active cones; use local maximum live degree outside their children (`maxdeg` on the top-level remainder). `rootlocal` substitutes local maximum degree for recursion **inside** an active top-level cone. `hybrid` overrides the recursive candidate if a global live degree exceeds twice the candidate's degree plus one. These implement particular legal schedules, not an oracle for the robust envelope.
- Dynamic degree buckets break ties by most recent insertion/update; initialization inserts integers increasingly. This tie rule is deterministic, not uniform random.

## Reproduce

```
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror arena.cpp -o /tmp/a3-arena
python check_arena.py /tmp/a3-arena
/tmp/a3-arena 100 all all audit
/tmp/a3-arena 1000000 base base > original-grid-1M.csv
/tmp/a3-arena 1000000 all all > matrix-1M.csv
python analyze.py tournament.csv .
```

`arena.cpp` checks the exact integer potential bank after **every paired round**, including an unpaired final Prolonger move, for both selectors. `check_arena.py` separately reconstructs legal sets, weights, heavy-slot/nested prefix choices, root scheduling and target scores in Python on 112 traces. `tournament.csv` has 378 complete games; `fit.csv` and `matrix_summary.csv` use only this full grid. `robustness.csv` adds 270 cells; `expanded_fit.csv` and `expanded_matrix_summary.csv` use all 648. `extra.csv` is a separate partial grid at 3M and 10M. `F{k},P{k},S{k}` record upper-half target-family size and exact plays, not all numbers of that rank.
