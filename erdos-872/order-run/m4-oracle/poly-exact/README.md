# Exact minimax over \(\mathbb F_2[t]\)

The board contains every nonconstant monic polynomial of degree at most \(M\), exactly once. A move removes the chosen polynomial and every surviving polynomial comparable to it by divisibility. Prolonger (P) maximizes total moves; Shortener (S) minimizes them. Both starting sides have unrestricted moves. A polynomial ID is its binary coefficient mask, so `2` is \(t\), `3` is \(t+1\), and `7` is \(t^2+t+1\).

| \(M\) | Vertices | P starts | S starts |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 |
| 2 | 6 | 4 | 3 |
| 3 | 14 | 7 | 5 |
| 4 | 30 | 12 | 9 |
| 5 | 62 | 21 | 16 |
| 6 | 126 | 41 | 28 |
| 7 | 254 | \([52,107]\); not solved | 52 |

`spectra.csv` gives both **labelled** opening spectra through \(M=6\). Each entry counts the opening move and then evaluates the unrestricted alternating game. At \(M=6\), P's unique best opening is ID `108`, \(t^2(t+1)^2(t^2+t+1)\); S's best openings are `2` and `3`. At \(M=7\), an S opening on `2` has exact total 52, and a P opening on `6` guarantees at least 52. There is no full \(M=7\) spectrum.

## Reproduce

```sh
g++ -O3 -march=native -std=c++20 -Wall -Wextra solve.cpp -o /tmp/poly-solve
python3 check.py /tmp/poly-solve
python3 check_certificate.py
python3 check_certificate.py --solver /tmp/poly-solve --jobs 4 --tt-log2 22
```

`check.py` independently constructs comparabilities by enumerating products, not by polynomial division or labelled fibers. Its raw minimax recurrence uses every vertex and explicitly plays the singleton moves. It checks every labelled opening through \(M=4\); it also checks sampled induced subboards and explicit singleton moves through \(M=7\).

`check_certificate.py` independently factors the polynomials via the multiplication table, checks the degree multiplicities \((2,1,2,3,6,9,18)\), verifies labelled spectrum coverage and orbit consistency, and checks that the \(M=7\) S lower decisions cover every opening orbit. With `--solver`, it also replays all recorded threshold decisions. The CSV decisions are reproducible exact-search evidence, not a standalone proof DAG. The separate `two_move_covers.csv` is constructive evidence: for every \(M=7\) opening orbit it gives an S reply and a chain-cover bound for the resulting board. For the three highest bounds, it also evaluates every P reply and chooses a fourth move from the eight largest remaining closed neighborhoods, minimizing the resulting chain cover. The resulting upper bound is 107. The Python checker verifies the strategy without using the exact solver.

Examples:

```sh
/tmp/poly-solve 6 openings S
/tmp/poly-solve 7 value S 2 0 22
/tmp/poly-solve 7 threshold S 2 53 22
```

The `threshold` columns are `degree,starter,opening,threshold,at_least,nodes`. Opening `0` queries the unrestricted root. Any other opening ID fixes just that first move, counts it toward the threshold, and switches the residual player. `at_least=1` proves a lower bound \(V\ge k\); `at_least=0` proves \(V\le k-1\). A stopped run proves neither. The table size alters runtime, not the threshold decision.

## Why the reductions preserve the game

1. **Board and symmetries.** Unique factorization identifies a polynomial with its vector of irreducible exponents; divisibility is coordinatewise. The exponent cost of a degree-\(d\) factor is \(d\), and types of every integral power of cost at most \(M\) are present. A factor of degree greater than \(M/2\) occurs at most once and cannot co-occur with another such factor. Its fiber consists of its products with all cofactors of the remaining degree budget. Equal-degree high factors can be freely permuted; sorting their surviving cofactor masks is a graph relabelling. Identical masks need one move representative per cofactor. Low factors of the same degree can also be permuted. For full-board openings, sorting the nonzero exponents within each degree gives a complete orbit invariant, not an unlabelled factor-degree product count.
2. **Forced components and neutral moves.** A disconnected clique takes exactly one move. Replace it by a neutral singleton. Two extra neutral singletons always add exactly two to the value with the same starter. Induct on board size and neutral count: for a real move the claim holds in the smaller state. If the base state already has a singleton, the extra-pass option corresponds to that base pass option by induction. When going from zero to two singletons, a new pass can be answered with the other pass, so it cannot improve the moving player's value beyond the shifted real-move optimum. Thus only the count modulo two is needed after paying the paired moves.
3. **Detached stars and pure drafts.** In a disconnected star with \(b\) leaves, taking the center consumes the component in one move; taking a leaf leaves \(b-1\) neutral moves. Equal stars are stored by multiplicity. When \(b\) is odd, both options lead to the same residual turn and pass parity, so P can keep only the leaf action and S only the center action. More generally a complete multipartite component yields the size of the chosen part in eventual moves. For a collection of such components, add the minimum part sizes, then draft the max-minus-min spreads in descending order, alternating from the starter. Either player can guarantee their side of this sum by taking the largest remaining spread whenever they get a turn with any components remaining. While the largest \(j\) spreads are being taken, the opponent can claim at most one between consecutive greedy choices. Thus the bound holds on every sorted prefix and hence for the weighted total. Neutral moves do not invalidate either strategy. If only some components are detached stars, the same greedy argument bounds their contribution separately; the remaining graph's packing and chain-cover bounds hold under any play.
4. **Threshold recurrence and other bounds.** A legal move leaves the live mask minus its closed neighborhood. A threshold \(k\) uses OR over the \(k-1\) child tests on P's turn and AND on S's. The terminal chosen set is independent and dominates the initial residual graph. Pairwise-disjoint residual closed neighborhoods therefore each need a distinct selected vertex (lower bound), while each residual clique or divisibility chain contributes at most one (upper bound). Dynamic false twins with identical open neighborhoods are interchangeable by swapping their labels. Memoization keys compare the full residual mask, starter, pass parity and detached-star counts: a hash collision can discard a cached interval but cannot supply a false one.
