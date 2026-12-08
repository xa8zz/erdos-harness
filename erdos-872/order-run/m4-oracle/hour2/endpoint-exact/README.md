# Exact weighted endpoint game

This computes \(E_P(n)\) and \(E_S(n)\) in the endpoint normal form of M1
(`a508d66`). The board is \(X=\{2,\ldots,n\}\) with divisibility order and
\(w(x)=\mathbf1\{x>n/(\ln n)^2\}\). P can choose a current maximum, score the
weight of its live ideal and delete that ideal. S can choose a current
minimum and delete its live filter without adding to P's score. Both
players alternate until the board is empty. These are **not** the exact
length values \(L_i(n)\), and numerical trends in the table do not assert
asymptotics for either game.

`exact.csv` has both starters for every \(2\le n\le216\), plus eleven
sampled boards through \(n=245\). Larger attempted boards were still
incomplete at the handoff cutoff; no values were extrapolated.

Selected exact rows:

| \(n\) | `cut` | Targets | \(E_P\) | \(E_S\) |
|---:|---:|---:|---:|---:|
| 194 | 6 | 188 | 77 | 42 |
| 195 | 7 | 188 | 76 | 42 |
| 200 | 7 | 193 | 78 | 43 |
| 206 | 7 | 199 | 81 | 44 |
| 215 | 7 | 208 | 84 | 45 |
| 225 | 7 | 218 | 87 | 47 |
| 236 | 7 | 229 | 91 | 49 |
| 240 | 7 | 233 | 93 | 50 |
| 245 | 8 | 237 | 94 | 51 |

The target band changes at \(n=195\); the fall in \(E_P\) there is not a
sampling gap. The \(215\) run took about \(6.3\times10^8\) threshold
calls with a \(2^{23}\)-entry table; call counts depend on search order
and table size and are not counts of distinct states.
The \(245\) run took \(7.17\times10^8\) calls (about 636 seconds).

## Exact reductions

For live set \(M\), use the recurrence
\[
 V_P(M)=\max_{z\in\max M}\{w(M\cap\downarrow z)+V_S(M\setminus\downarrow z)\},
 \qquad
 V_S(M)=\min_{y\in\min M}V_P(M\setminus\uparrow y),
\]
with empty score zero. `endpoint.cpp` decides the corresponding integer
threshold query \(V_i\ge k\). P uses an existential branch and S a universal
one. Integer search asks adjacent thresholds to certify each reported
value. The transposition table stores proved intervals for both actors,
matches the complete live and bank masks before reusing them, and uses
\(V_P\ge V_S\) from M1's nonnegative-initiative lemma to transfer the
appropriate one-sided bound. Move ordering does not prune moves.

**Flag-preserving fiber symmetry.** For \(p>\sqrt n\), its fiber consists
of \(p,2p,\ldots,\lfloor n/p\rfloor p\). Each vertex has at most one such
prime factor. Within one fiber the order is cofactor divisibility, and
there are no comparabilities between different fibers. An integer outside
all fibers divides \(jp\) iff it divides \(j\), and it is never a multiple
of \(jp\). The flags are a zero prefix followed by ones, so the grouping
key is \(\min(\lfloor n/p\rfloor,\lfloor c/p\rfloor)\) for
\(c=\lfloor n/(\ln n)^2\rfloor\). A live mask can be moved to any slot
in its group where every cofactor fits: the weighted **induced live**
poset is unchanged, even for two slots of different full widths.
Masks are sorted decreasingly and assigned to slots of decreasing width.
This fits because a decreasing mask is sorted first by its largest
cofactor, and the original assignment already fits all slot widths.
Only one representative of each repeated live pattern is tried.
There is no transfer across different zero-prefix lengths.

**Weighted switches, not free passes.** A whole comparability component
with both a least and a greatest element is a one-move switch of weight
\(d=w(C)\): the P move takes \(d\), the S move takes zero. For two isolated
switches of the same weight, either player can follow their strategy on
the remaining game and reply to the opponent's play on one switch by
consuming the other. The projected turns on the remaining game are
unchanged, and once both switches are consumed P has exactly \(d\);
if play there ends before either switch is used, the final pair also
pays \(d\). Applying that strategy separately to both players proves
two switches equal a fixed contribution of \(d\). The bank therefore
contains at most one of each **positive** weight, plus an exact score
offset subtracted from the threshold.

Among bank moves it suffices for either actor to take the largest weight
\(d\). Replacing a retained smaller switch of weight \(e\) by the
retained \(d\) changes each possible leaf's payoff by between zero and
\(d-e\) while preserving the game tree. For P this cannot outweigh taking
\(d\) now instead of \(e\); for S it cannot improve on deleting \(d\)
instead of \(e\). The bank by itself is thus a decreasing draft, with P
scoring on P turns only. An isolated unit vertex is a weight-one switch,
not a neutral pass.

An independent zero-weight component has no effect: induct on the sum
of game sizes. A move in the scoring game has its usual continuation
value by induction; a move in the zero component only changes the actor
in the scoring game, which is never beneficial to the actor making that
move by nonnegative initiative. If the scoring game has already ended,
the residual score is zero anyway. This justifies discarding actual
zero switches. It also proves cheap threshold bounds: let \(B_i\) be the
bank-only value for actor \(i\), and let the nonbank live weight be \(W\).
Set all nonbank weights to zero. The same game tree then has value \(B_i\)
by independence, and restoring the genuine weights adds between \(0\)
and \(W\) along every play. Thus \(B_i\le V_i\le B_i+W\); applying the
same bounds to a child includes the exact capture or deletion made by
the candidate move. There is no replacement of a general rooted
component by its mean or stand-alone value.

## Cutoff, verification and use

`cutoffs.py` produces integer `n cut` pairs and uses no floating point.
Write \(n=2^k r\), \(1\le r<2\), and use
\(\log r=2\sum_{j\ge0}t^{2j+1}/(2j+1)\) with
\(t=(r-1)/(r+1)\in[0,1/3)\), and the same expression at \(t=1/3\)
for \(\log2\). At \(J\) terms the tail is at most
\(2t^{2J+1}/((2J+1)(1-t^2))\). Both log endpoints and the two implied
floors for \(n/\log^2 n\) are evaluated as exact rationals; the solver
only uses the certified floor. A target is **strictly** `x > cut`. For
integer \(n>1\), the cutoff cannot be an integer: that would make
\(\log n\) nonzero algebraic, contradicting the transcendence of its
exponential \(n\).

```sh
g++ -O3 -march=native -std=c++20 endpoint.cpp -o /tmp/endpoint
python3 check.py /tmp/endpoint --m1 a508d66 --csv-file exact.csv
python3 cutoffs.py 2 150 | /tmp/endpoint 22
python3 cutoffs.py 200 206 --step 6 | /tmp/endpoint 23
```

The solver reads whitespace-separated `n cut` and emits CSV with names
`n,cut,target,E_P,E_S,nodes,seconds`. Argument 1 is the logarithm of the
transposition-table size, not a mathematical parameter. An optional
argument 2 caps nodes per board; a blank value means that starter was
not completed. No incomplete row is included in `exact.csv`. The default
four-word mask supports \(n\le257\); a wider build
(`-DWORDS=5`, for example) raises representation capacity, not the
practical search limit. Computation is single-process, exponential search
and separate boards can be run in parallel.

`check.py` compares both starters with independent Python backward
induction on raw integer-ordered bitsets, without symmetry, switches or
threshold search: 187 boards and 230,834 raw live states, including
synthetic cutoffs that split same-width fibers by weight flags. The same
check passes with `--tt-log 0`, a single-entry transposition table.
With `--m1 a508d66` it additionally runs M1's original
comparison of the unrestricted weighted scoring game against the raw
endpoint recurrence on all 21 natural-tag divisor boards through \(n=22\)
(20,152 unrestricted live states).
Overlapping production runs use different table sizes and the same exact
cutoff rule; those are consistency checks, not a separate large-board
oracle.
