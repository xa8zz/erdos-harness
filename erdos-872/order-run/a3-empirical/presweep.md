# A2's prime pre-sweep against burn-squared

**Specific legal policies, not minimax bounds.** The implementation follows `a2-upper@afc662a`. At each active quotient `q`, use primes in `[q^a,q^b]`, and track its live squarefree composite self-rough roots having only eligible factors. The weight is `⌊q/r⌋/log(2⌊q/r⌋)^.431`. Multiply by the original price `1/[(1+m)(1+S−m)]` if no factor was preempted; otherwise multiply by `1/(1+sum of the costs of its unpreempted factors)`. Choose the live eligible prime of greatest total incident price, taking the smallest in a tie. A local prime is preempted precisely when a previous P move is a multiple of its global tagged value. Dead roots are dropped. When no eligible prime remains, defer the already-touched cones as external leftovers and restart the descending-weight root sweep on the rest, recursively. `pretop` omits the prime phase below the top. These finite cutoffs need **not** be the particular asymptotic cutoffs witnessing the analytic theorem.

| n | Unmodified root sweep | Pre-sweep (.01,.49) | Top-half deletion | Smallest legal prime |
|---:|---:|---:|---:|---:|
| 10,000 | 2,556 | 2,244 | 2,182 | 2,199 |
| 100,000 | 21,803 | 18,666 | 18,710 | 18,562 |
| 1,000,000 | 187,894 | 160,608 | 156,767 | 159,230 |
| 10,000,000 | not sampled | 1,410,468 | 1,385,947 | 1,393,916 |

At 1M the pre-sweep improves the baseline by 14.5%, yet it still allows 2.45% more moves than deleting the most upper-half targets. It takes 86 top-level prime turns and 186 local ones. Of 22,569 initially good roots, 4,293 remain live at restart; 87 top-level touched cones are deferred. Old root opens with `1009,1013,1019,1021` against this P. The new pre-sweep starts `17,29,41,53`, the same first four S moves as immediate upper-half deletion. The narrower (.10,.35) window gives 171,835 at 1M; top-only (.01,.49) gives 161,360. Across all nine pre-sweep variants, none beats the strongest old S at `10⁴,10⁵,10⁶`.

Over `10k,30k,100k,300k,1M`, the fixed-pair fitted exponent of `length/n` against `1/(log n)^a` is .831 for the new wide pre-sweep versus .766 for the old root and .820 for upper-half deletion. The prefactors differ; **a larger empirical exponent does not mean a smaller game at every sampled size**, let alone the stated worst-case exponent.

`presweep.csv` is nine cutoff/recursion variants across nine sizes; `presweep_all_P.csv` tests all nine P policies against the wide window; `presweep_large.csv` contains two additional stress sizes. `check_arena.py` independently replays the price and recursive scheduling decisions, including active subgames with genuine local prime moves. To reproduce one cell: `/tmp/a3-arena 1000000 burnsq presweep_1_49` (`1,49` are percentages). The raw long-double prices are used only for policy choice; all moves and lengths are integral.
