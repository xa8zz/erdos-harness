# Shortener restricted to minimal live polynomials

On every S turn, allow a live polynomial only if **no proper nonconstant divisor of it is live**. P may play any live polynomial. A legal move by either player still removes its full closed divisibility neighborhood. In particular a polynomial can become S-legal later even if it is reducible.

## Full-board values

| Degree cap \(M\) | Unrestricted P, S | Restricted P, S |
|---:|:---:|:---:|
| 1 | 2, 2 | 2, 2 |
| 2 | 4, 3 | 4, 3 |
| 3 | 7, 5 | 7, 5 |
| 4 | 12, 9 | 12, 9 |
| 5 | 21, 16 | 21, 16 |
| 6 | 41, 28 | 41, 28 |
| 7 | P ≤ 89; S = 52 | P ≤ 89; S = 52 |

The \(M=7\) restricted S root passed threshold 52, and the legal S opening \(t\) failed threshold 53. At the P root, the restricted game failed threshold 90; this is also an upper bound of 89 on **unrestricted** P length, since limiting S can only increase the value. No exact \(M=7\) P value is asserted.

## Conditioned openings

`spectra.csv` gives all 295 labelled legal opening values for both starters through \(M=6\). Each value includes the opening itself. The S labels at the root are precisely the irreducibles; skipped labels are illegal, not unsolved. Comparing with the unrestricted spectra on the same legal labels, there are no differences through \(M=5\). At \(M=6\), the only differences are these fixed P openings, with \(q=t^2+t+1\):

| Bit ID | Opening | Unrestricted | Only the first S reply restricted | Every S reply restricted |
|---:|:---|---:|---:|---:|
| 18 | \(t(t+1)q\) | 37 | 37 | 38 |
| 42 | \(tq^2\) | 30 | 30 | 31 |
| 63 | \((t+1)q^2\) | 30 | 30 | 31 |
| 126 | \(t(t+1)q^2\) | 37 | 37 | 38 |

The first-S-reply column follows from testing just the higher threshold: allowing all later S moves produces a value between the unrestricted and the fully restricted ones. That higher threshold fails in all four cases.

## Smallest reachable local failure

The restriction is not valid as a general simplification of subgames. Exhaustive raw reachability finds no S position with a strictly worse choice of immediately minimal moves at \(M\le3\), even over unrestricted histories. At \(M=4\) the shortest P-start counterexample over unrestricted histories is `(4, 5, 21)`: residual values **7** unrestricted, **8** if only the next S move must be minimal, and **9** if all future S moves must be minimal. The prior S move `5` in this history was not minimal.

If the next player need not be S and we compare whole continuations rather than the next move alone, a divergence occurs even sooner: P-start history `(8,15)` has values **11** unrestricted and **12** restricted. The shortest such P-start history with all earlier S moves minimal is `(8,11,15,13)`, with values **8** and **9** on P's turn.

An explicit counterexample even when all earlier S turns were legal under the restriction:

1. P plays `4` (\(t^2\)), S plays `11` (an irreducible cubic).
2. P plays `5` (\((t+1)^2\)), S plays `13` (the other irreducible cubic).
3. P plays `21` (\(q^2\)).

The remaining IDs are `(6,9,14,18,19,25,31)`. The three isolated quartic irreducibles must each be played, one move apiece. The other component consists of \(t(t+1)q\) (ID `18`) above its three pair products. Unrestricted S plays `18` and the remainder takes **4** moves. Under the restriction S cannot play `18`. Playing a pair product leaves the two other pair products as isolates; playing an isolated quartic gives P a turn to do the same. Hence the restricted value is **6**, and even restricting just this one S turn costs two moves. Exhaustive breadth-first search finds no earlier P-start local failure along restricted-legal histories. The induced three-vertex subboard \(\{t,t+1,t(t+1)\}\) already fails at \(M=2\), but is not a counterexample reachable from the full \(M=2\) board.

## Verification

```sh
g++ -O3 -march=native -std=c++20 -Wall -Wextra solve_minimal.cpp -o /tmp/solve-minimal
g++ -O3 -march=native -std=c++20 -Wall -Wextra check_threshold.cpp -o /tmp/check-minimal-threshold
/tmp/check-minimal-threshold
python3 check_minimal.py /tmp/solve-minimal --samples 100
/tmp/solve-minimal 7 threshold S 0 52 21
/tmp/solve-minimal 7 threshold S 2 53 21
/tmp/solve-minimal 7 threshold P 0 90 23
```

`check_threshold.cpp` independently builds comparabilities by multiplying actual polynomials. It replays both thresholds at every claimed root through \(M=6\) without orbit compression, clique stripping, false-twin pruning or draft reduction. `check_minimal.py` also checks fully labelled raw backward induction and reachability through \(M=4\), sampled induced subboards through \(M=7\), and the saved restricted spectra. A threshold row is `degree,starter,opening,threshold,at_least,nodes`, with `0` in the opening column meaning the entire root. A finished `at_least=0` certifies upper bound `threshold−1`; a stopped search certifies nothing.

The main engine reuses the unrestricted board's degree-preserving factor relabelings but filters `proper_divisors[p] & live` on **every** recursive S turn. A detached clique still contributes exactly one neutral move: its least element is legal for S and any move deletes the whole clique. The two-neutral-move cancellation still applies because either player can play a neutral component at any time. False twins are compared only after move legality is checked: after selecting either twin the remaining twin is isolated and the rest is identical as a poset.

For the multipartite shortcut, the parts of a connected complete multipartite comparability graph form a total order of antichains. Vertices in one part are incomparable, so any vertex in a different part is either above all of them or below all of them, by transitivity. This direction is uniform across both parts. S can only take an element of the bottom part; P can take any part. Taking from one part leaves the other elements of that part as neutral moves. With only such components remaining, sum the bottom-part sizes and draft their nonnegative largest-minus-bottom spreads exactly as in the unrestricted engine. In particular the shortcut does **not** let S choose an arbitrary smallest part. Other pruning uses bounds true of every complete play, irrespective of the S rule.
