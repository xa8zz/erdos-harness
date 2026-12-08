# Exact minimax and the finite falsifier

`L_P` and `L_S` count moves to saturation from the full board, with respectively Prolonger and Shortener to move. In contrast to the tournament, these values optimize against **all** opponents. `openings.csv` records every optimal first move, plus the value when only the opening is forced into `(n/2,n]` and both players are unrestricted thereafter. `position` solves both turn orders after a specified legal move sequence.

## Why the reductions preserve the value

1. A disconnected clique takes exactly one move, but that move is an **optional pass** in the rest of the board. Two independent such components contribute exactly two points with no turn change: either player can reserve both, answer any opponent move in the reserved pair with the other, and otherwise follow a strategy on the original board. If the original board empties first, the pair contributes the last two points. The two guarantees, one for each player, give equality. Strip every disconnected clique, credit only the even part immediately, and retain an actual optional pass for the remainder.
2. Prematurely firing **or** indefinitely deferring the last pass is unsound, even on reachable boards. On `n=9`, after `9,5` with P to move, `7` is isolated. The actual remaining value is 3; forcing `7` now gives 2. On `n=75`, after `69,4,73,9,66,7` with P to move, the nine isolates are `41,43,46,47,53,59,61,67,71`. The actual remaining value is **22**, versus 21 if all are reserved to the very end, or 18 if all must be taken immediately. `check_passes.cpp` reproduces both witnesses with fixed seed 872.
3. For every prime `p>sqrt(n)`, collect all numbers `pj` in its fiber (necessarily `j<p`). Distinct such fibers have no edges between them. A number `y` in the remaining smooth core is adjacent to `pj` exactly when `y|j`; the alternative `pj|y` cannot happen. Within the fiber comparability is just divisibility of `j`. Thus a live fiber is fully described by its surviving `j`-mask, irrespective of `p`. Sort the masks in descending numeric order into slots of descending available width. They fit: before sorting each mask fit in its own slot, hence the sorted required widths fit in the sorted initial widths. Equal masks have isomorphic moves at identical coordinates. No general independence additivity is assumed.
4. A remaining graph consisting **entirely** of disconnected complete multipartite components is a special exact terminal case. If the first choice in such a component belongs to a part of size `a`, that component yields exactly `a` total moves: the other `a−1` are neutral. Put `u_i=min(part sizes)`, `d_i=max(part sizes)−u_i`. Its pure-draft value is the number of pre-existing neutral moves plus `sum u_i`, plus the alternating `d_i` when sorted decreasingly (largest goes to P for a P start, second-largest goes to P for an S start). To see this, induct on components and neutral moves. Once the rest consists only of drafts and neutral moves, the remaining neutral count simply adds to the inductive value; hence P picks a largest part, S a smallest. They are then drafting nonnegative spreads, where taking the largest is optimal by exchange/alternating sums. Passing cannot help either drafter since going first weakly benefits each player. The implementation checks the **whole** remaining graph is of this form; it does not add values of arbitrary disconnected components.
5. At a transposition, compare the *full* canonical mask, side, and pass flag; hash collisions only replace entries, never equate positions. The threshold query `length ≥ k` is existential on P and universal on S, with integer lower/upper cached bounds. A disjoint closed-neighborhood packing forces at least one selection per member. Grouping by odd part covers all live vertices by dyadic chains, hence bounds the number of future selections above. Guessing a threshold from the previous `n` changes only search order.
6. In `range` mode one ambient `2..Nmax` graph can serve all prefix boards. Only vertices `≤n` start live on each such board; transposition reuse compares actual canonical graphs, not guessed recurrence relations between consecutive values. `n,L_P,L_S` are reproducible across modes; node counts/times depend on cache size, mode and hardware.

## Reproduce

```
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror exact.cpp -o /tmp/a3-exact
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror -DA3_WIDE exact.cpp -o /tmp/a3-wide
python check_exact.py /tmp/a3-exact --brute 38
/tmp/a3-exact 2 129 19 1 open
/tmp/a3-wide range 160 175 23
/tmp/a3-wide position 75 69 4 73 9 66 7
g++ -O3 -march=native -std=c++20 -Wall -Wextra -Werror check_passes.cpp -o /tmp/a3-passes
/tmp/a3-passes 110 500
```

The corrected Fable P-only table matches at all `n=2..80`; the historical phase1 CSV disagrees at `27,39,40,41,42,43,44,45,46,47,48`. The values and both turn orders match independent unpruned recursion through 38, and the entire opening spectrum matches unpruned recursion for both turns through 32. For an exact falsifier of “Prolonger can always open in the upper half”, `n=65` has unique optimal opening `30`, value 26; the best upper-half opening reaches only 24. Through `n=129`, `2` is an optimal Shortener opening at every `n` (often not uniquely); this is a finite observation, not a theorem for all `n`.

## Optimal lines and forced burns

```
g++ -O3 -march=native -std=c++20 -DA3_WIDE profile.cpp -o /tmp/profile
g++ -O3 -march=native -std=c++20 -DA3_WIDE restricted_open.cpp -o /tmp/restricted
/tmp/profile 100 120 exact.csv 21 4 > prefix.csv
/tmp/profile 120 120 exact.csv 20 200 1 prefix.csv > tail.csv
python collect_profiles.py exact.csv . prefix.csv tail.csv
/tmp/restricted 100 37 3
python check_profile.py /tmp/profile /tmp/restricted
python exact_growth.py exact.csv .
```

`profile` lists every optimal option at each reached position and then chooses the smallest for its principal line. Its positive burn is exactly the dynamic squared-multiple score; when this is exhausted, its fallback uses minimum positive degree, then larger numeric value, rather than a history-dependent bucket tie. `burnsq_regret` compares a *single* prescribed P move with the current exact value, allowing optimal play thereafter. In contrast, `restricted_open` fixes the first `k` P moves to that rule, lets S adversarially choose **any** responses, then allows optimal play on both sides. It returns an exact value of this restricted-start game, hence a genuine finite lower bound on unrestricted `L_P`. It is not the whole-game heuristic tournament. The independent verifier compares 372 optimal-option rows and 78 restricted-start values with unpruned recursion.
