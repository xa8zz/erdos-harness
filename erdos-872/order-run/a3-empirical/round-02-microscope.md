# Round 2: what the optimal openings do

**True minimax.** `L_P(200)=69`, `L_S(200)=57`. This is backward induction against every opposing strategy, not a fit. The normalized values below use natural logarithms.

| n | L_P | L_S | L_P / (n/log n) | L_S / (n/log n) |
|---:|---:|---:|---:|---:|
| 60 | 24 | 19 | 1.638 | 1.297 |
| 100 | 37 | 28 | 1.704 | 1.289 |
| 120 | 43 | 36 | 1.716 | 1.436 |
| 150 | 52 | 43 | 1.737 | 1.436 |
| 175 | 60 | 51 | 1.771 | 1.505 |
| 180 | 62 | 52 | 1.789 | 1.500 |
| 190 | 65 | 53 | 1.795 | 1.464 |
| 200 | 69 | 57 | 1.828 | 1.510 |

The ratios fluctuate. Over every integer from 60 to 180, fitting `L/n=C/(log n)^a` gives `.675` for P-first, `.333` for S-first; using 100 to 180 gives `.757` and `.278`. These are **not asymptotic estimates**. `exact_growth.csv` gives every solved size, both ratios, prime-count excesses, and turn-order gaps. The exact table covers all `n=2..191` plus `200`; it does not interpolate `192..199`.

**Opening mechanism.** Across **every** `n=60..180`, **every optimal P first move** is one of `30,60,90,120,180`: all protect 2, 3, 5 and their shared composite divisors. They need not be in the upper half. At `n=65`, P must choose `30`, while at `n=100` either `60` or `90` works. At `n=175` the uniquely optimal P opener is `90`; S may reply `4` or `7`. At `n=180` the optimal P openers are exactly `90` and `180`. Over `100..180` the burn-squared opener is minimax-optimal for 35 of 81 sizes, and loses exactly one move at the other 46 (unrestricted optimal continuation). In the other turn order, when S opens `2` she removes every even number. At `n=150` P's unique best reply is `105=3·5·7`.

Some exact lines below use the **smallest optimal integer at each ply**. Thus they show what optimal play *can* do, not that every optimum has the same continuation.

| n | P first: first six plies | S first: first six plies |
|---:|---|---|
| 65 | 30, 4, 63, 11, 26, 17 | 2, 15, 7, 9, 11, 39 |
| 100 | 60, 7, 99, 8, 26, 17 | 2, 15, 7, 9, 11, 39 |
| 120 | 30, 7, 108, 8, 34, 11 | 2, 105, 9, 33, 13, 51 |
| 150 | 60, 7, 99, 13, 88, 16 | 2, 105, 11, 117, 17, 57 |
| 175 | 90, 4, 42, 11, 26, 17 | 2, 105, 11, 117, 17, 57 |
| 180 | 90, 4, 77, 13, 34, 19 | 2, 105, 11, 117, 17, 57 |

`2` is an optimal S opener at **every** checked `n=2..180`. At every one of `n=105..180`, the optimal P reply to `2` is **uniquely** `105`. `optimal_prefixes.csv` supplies both turn orders, four plies and the complete optimal option set at each reached position for all 121 boards `60..180` (968 rows). `optimal_lines.csv` contains complete lines for six milestones, including 180.

The choice of tie really matters: at `n=100`, opening `90` instead of `60` permits S to play `4`, forcing P's unique next optimum `77`; the other optimal S reply `7` forces `88`. `alternative_opening_branches.csv` enumerates *all* optimal first P/S pairs for three milestones. If P is constrained to use burn-squared on its first 1, 2, or 3 turns and then plays optimally against arbitrary S, the exact lengths are respectively `37,36,35` at 100; `43,42,42` at 120; `51,51,51` at 150. These are true **restricted-start** values and lower bounds on unrestricted `L_P`, unlike tournament scores.

**Large-board strategies, not minimax.** At `10^4,10^5,10^6` burn-squared opens `5040,55440,720720`. Its empty-board score is uniformly `n²(σ₋₂(x)−1)+O(n log n)` in the upper half: **every eventual maximizing-opening sequence is divisible by each fixed integer**. This explains the smoothness of the heuristic, not that of minimax asymptotically. At 1M against top-half deletion, 20,997 of 39,251 positive-score P turns kill **no live prime**. P disarms 90,859 composite divisors, 66,928 of them with all their prime factors already dead. During P turns 101–1,000 those composites provide 75.5% of the removed squared threat. The first ten P turns create **zero** newly safe upper-half vertices, while all P turns together create 40,779: the early protection is delayed, not an immediate score.

Changing *only the opener* at 1M from `720720` to its lower-half divisor `360360` raises burn-squared's worst match against five tested S policies from 156,767 to 158,844. The seven-distinct-prime choice `510510` instead gives 151,877. At 100k the half-size choice is worse than the default, so this is not a dominance rule. See `opening_ablation.csv`, `burn_behavior.csv`, and `burn-opening.md`.

**Prime pre-sweep.** A2's recursive `.01,.49` pre-sweep takes the burn-squared match at 1M from 187,894 down to 160,608, but still allows more than top-half deletion's 156,767. At 10M the respective pre-sweep/top-half counts are 1,410,468 / 1,385,947. The pre-sweep's finite fitted exponent is `.831`, not a minimax exponent. See `presweep.md` for the nine variants, local restart and full results.

**Adversarial theory checks.** The actual-integer tagged-carrier audit for A1 `a7e133d` found no scheduling/skinny-prohibition counterexample in 337,669 baseline legal reply checks and a separate full 64-prime batch (`tagged-audit.md`). A follow-up price-maximizing run passed 415,139 legal reply audits, including 41,946 positive alternative-pivot prices. It does **not** prove the lower exponent or check the asymptotic arithmetic. The reciprocal-residual-slot and coatom-only local banks do have explicit counterexamples, separately from the prime-only obstruction (`compression-obstructions.md`).

**Verification boundary and time.** The full numerical values at 200 are certified by the search; the separate run to enumerate *all optimal openers* at 200 and an exploratory run at 210 did not finish by the cutoff. No value above 200 is claimed. Independent unpruned recursion matched 372 exact option/value/one-move-regret rows and 78 restricted-opening values. There were 132 independent scheduled-policy trace replays and six additional telemetry audits; no Lean work in this track.

Round 2: **01:43:55–02:42:00 UTC = 58m05s**. By primary activity: **31m11s theory/coding**, **26m54s solver runs, empirical checking, adversarial audits and reporting**, **0m00s formal verification**. The coding/theory intervals ended at 01:50:27 (6m32s), 01:57:55 (4m47s), 02:03:18 (3m10s), 02:09:45 (3m37s), 02:16:57 (5m02s), 02:20:51 (2m23s), 02:23:24 (2m06s), and 02:29:28 (3m34s); other wall intervals are in the checking/reporting bucket. CPU jobs overlapped, so these are elapsed, not summed CPU minutes. Across both round windows: **51m23s theory/coding, 39m28s empirical/checking/reporting, zero Lean**, plus a 1m36s inter-round handoff between the cutoffs.
