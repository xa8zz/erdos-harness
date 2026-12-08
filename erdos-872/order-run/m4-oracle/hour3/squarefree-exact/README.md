# Exact squarefree rough endpoint minimax

The board \(K(N,B)\) contains the nonempty sets of distinct primes \(p>B\)
whose product is at most \(N\). It has no vertex 1 and every vertex has
unit weight. P takes a live maximal face and scores all its live subsets,
including itself. S takes a live minimal face and removes all its live
supersets without scoring for P. The table gives the two exact finite
minimax scores \(E_P,E_S\) of this **rootless** game, not length values or
the rooted Hanner mean. M1's squarefree exponent bridge is `c02956a`.

The primorial shortcut already fails at **rank two**. At \(N=600,B=5\)
there are 45 semiprimes and no triple, and \(E_P=69,\ E_S=62\).
The optimal P openings are 161, 203 and 217; the primorial \(7\cdot11=77\)
guarantees 68. This is independently reproduced by `rank2_audit.py`,
which tracks live and P-claimed atoms, counts their one-endpoint leaf
edges, and records a bank of isolated vertices. It does not use the
prime-dominance shortcut.

## Measured frontier

`exact.csv` has 941 exact rows, of which 654 have a pair of rank-three
faces sharing a rank-two face. The primary cutoff is covered densely
through \(N=250\) and sampled through \(N=425\). The \(B=2\) sensitivity
is dense through \(515\) and sampled beyond it. The wider grid explicitly straddles the first
rank-three face and first shared rank-two face for each cutoff where
those thresholds are computationally accessible.

| \(N\) | \(B\) | Interacting | Rank 3 | Sharing a rank-2 face | \(E_P\) | \(E_S\) |
|---:|---:|---:|---:|---:|---:|---:|
| 425 | 1 | 222 | 47 | 326 | 110 | 75 |
| 850 | 2 | 258 | 33 | 187 | 142 | 111 |
| 1500 | 3 | 279 | 19 | 77 | 188 | 166 |
| 2500 | 5 | 335 | 11 | 31 | 264 | 238 |
| 3600 | 7 | 361 | 4 | 5 | 334 | 311 |
| 4000 | 11 | 324 | 0 | 0 | 343 | 327 |
| 10000 | 43 | 196 | 0 | 0 | 651 | 642 |

The large rough rank-two point is easier than much smaller overlapping
boards because most of its vertices are isolated. For example it has
1,182 initial isolates, compared with 437 on \(N=3600,B=7\).
The least-prime identity certifies \(E_S(4000,7)=343\) using the
\(B=11\) P solve, and \(E_S(4199,11)=343\) using the \(B=13\) P solve.
Incomplete starters remain separate in `attempts.csv`.
These are finite observations, not
logarithmic-exponent estimates.

## A least-prime theorem, and its limit

**The least available prime is an optimal S opener.** More precisely, if
\(a\) is the smallest prime \(>B\) and \(a\le N\), then
\[
E_S(N,B)=E_P(N,a).
\]
There is also an exact second-move rule: after a single P opening on a
facet \(F\), S can optimally remove the filter of the smallest prime
outside \(F\), if any. Every remaining face contains a prime outside
\(F\), so at this particular point S has no other minimal faces.

To prove this, write \(M_a=M\setminus\uparrow a\) and compare it with
\(M_b\) for \(a<b\) both live primes. Replace \(b\) by \(a\) in all
\(b\)-containing faces of \(M_a\), leaving the others alone. On the
initial knapsack this map lands in \(M_b\) since the product decreases.
It preserves inclusion, and its image is a downset **in \(M_b\)**:
any smaller face containing \(a\) is the image of its \(b\)-version,
which divides a feasible \(b\)-face. The same proof applies after
deleting all subsets of \(F\) if neither \(a\) nor \(b\) belongs to \(F\).
By downset monotonicity the continuation with S's deletion of \(a\)
is no greater for P than the one with deletion of \(b\).

The downset monotonicity used here is that adjoining vertices to a
weighted poset, keeping the old poset a downset and all additional
weights nonnegative, cannot lower P's score for either starter. To see
this, couple P on the larger board against a virtual play on the
downset, maintaining that on old vertices the real P-colored set
contains the virtual P-colored set and the real S-colored set is
contained in the virtual S-colored set. Extend each virtual P move to
a real maximum above it when still live; if already real P-colored,
any real maximal move works. A real S move outside the old downset
cannot remove any old vertex; otherwise match its filter in the virtual
board by a virtual minimum below it if live, or any minimum if already
virtual S-colored. This preserves both containments. If either game
ends first, all eventual virtual P-colored vertices are real
P-colored or can only increase the real total.

**At deeper positions the solver only prunes other prime choices, not
composite minima.** For live primes \(a,b\), a move retaining both
cannot use a face containing either: P would claim that prime, and
such a face is not an S minimum unless it is the prime itself. The
deletion predicates for these moves are therefore invariant under
swapping \(a,b\). Thus the preceding relative-downset property survives
all moves retaining the pair. In particular, a surviving prime
\(a\le\sqrt N\) dominates every larger live prime \(b\) as an S choice.

The fiber canonicalization below preserves this property for each
fixed core prime \(a\). If \(b\) is also a core prime, substituting one
for the other acts only on core faces or within each exterior fiber's
cofactors. If \(b\) is an exterior root, moving its whole live fiber
just relabels the source of each substitution \(bc\mapsto ac\);
the latter product lies in the fixed core. Its possible smaller
faces containing \(a\) also lie there. Removing a disconnected
switch does not alter any surviving prime's fiber of incident faces.

If no live prime in the core remains, the solver prefers the exterior
root whose surviving fiber has the most vertices. The surviving
cofactors for any two live exterior roots are nested prefixes of a
common cofactor list: their initial capacities are prefixes; a P move
retaining a root touches none of its fiber; and an S move retaining
both roots affects them only if it is in the core, by deleting the
same cofactor multiples in both. Canonicalization permutes whole
profiles, and stripping a component with a live root removes its
entire profile. A shorter profile is a downset in a longer one, so
relabeling again proves the S comparison. Unrepresented bank moves
are never pruned by these rules.

Composite minima are genuinely necessary. A legal \(N=35,B=0\) line
starting with P is
`P19 S23 P29 S31 P33 S13 P35 S21 P14`. On the resulting S turn the
live vertices are \(\{6,10,15,17,22,30,34\}\). S can achieve 3 by
playing 6, 10 or 15, but the only legal prime move 17 leaves 4.
This is a counterexample to pruning **all** but a prime S move.

## Exact search and complexity

- Prime powers are absent by construction. A prime with no eligible
  partner \(q\ne p\) satisfying \(pq\le N\) is an initial isolated
  unit switch. Its count is kept outside the board mask. The geometry
  uses `interacting` for the remaining vertices, and `core` for the
  remaining vertices all of whose factors are at most \(\sqrt N\).
- Different primes \(p>\sqrt N\) have disjoint, mutually incomparable
  fibers. Their live order is the order on their squarefree rough
  cofactors. A core face divides \(pc\) iff it divides \(c\). The
  full cofactor lists are prefixes of the same list in increasing
  product order, so sorting the live submasks decreasingly into slots
  of decreasing capacity preserves the induced poset. Equal live
  patterns need only one representative. Fibers wider than 64
  cofactors remain at their original positions.
- A whole component with both a least and a greatest element is a
  weighted one-move switch \(d\): P takes \(d\), S takes zero. Two
  independent switches of equal weight contribute a fixed \(d\);
  either player can pair replies on them while maintaining that
  player's strategy on the rest. Among remaining switch options, the
  largest is sufficient for either actor: replacing a retained smaller
  switch by a larger one increases every leaf score by at most their
  difference and never decreases it. This proves the alternating
  descending draft rule when only switches remain. A unit isolate
  is a **positive** switch, not a neutral pass.
- While another unit-weight board remains, neither actor needs to
  choose an isolated weight-one switch instead of an endpoint on that
  board. For S, take a minimum \(a\) and relabel the retained switch
  as \(a\). The continuation is the downset obtained by deleting the
  strict upset of \(a\), versus the full board if S spent the switch.
  For P, take a maximum \(z\) and relabel the retained switch as \(z\).
  The continuation is what remains after preassigning the strict
  ideal of \(z\) to P, plus the one unit scored either way. Preassigning
  that ideal to P can only help P, by M1's fixed-actor color monotonicity.
  The rest of the bank is unchanged in both comparisons.
- Two legal maxima with the same live strict ideal, or two minima with
  the same live strict filter, can be interchanged by an automorphism
  fixing the rest. They need only one move; signature hash collisions
  are checked by full-mask equality before dropping anything.
- Null-window minimax stores proved lower and upper scores; table
  entries validate both complete masks before reuse. The solver uses
  nonnegative initiative \(V_P\ge V_S\) and switch-only bounds as in
  Hour 2. It computes the first S response directly when applicable
  and searches all retained later relevant moves. Guesses and move
  scores only order search. Opening witnesses satisfy the appropriate
  threshold at the exact value. `primorial_optimal` tests the largest
  initial product of consecutive eligible primes; it is not assumed
  optimal (see `N=78,B=0`).

`faces2`, `faces3`, and `faces4plus` count faces of those ranks before
compression. `pairs3_share_face` counts unordered pairs of distinct
rank-three faces sharing a rank-two face (the same semiprime).
`nodes` is a number of threshold calls, not distinct positions;
`seconds` depends on table size, machine and implementation revision.
`solver=unpruned` denotes an earlier run without the prime comparison,
`core-prime` only uses the core-prime comparison and initial S rule,
`prime-dominance` also uses the exterior comparison and two-ply rule,
and `unit-prune` is the supplied solver with the unit-switch rule.
All four are exact.

## A stronger restriction fails at \(B=2\)

The optional `-DPRIME_ONLY_S` build compares a different game:
whenever a live nonisolated prime exists, S can choose only a live
prime or an isolated unit vertex. When no such prime remains, S can
use all its legal minima. This mode strips only isolated vertices,
not larger switches, and does not use the initiative bounds, the
first-move reductions, or the dynamic twin/prime pruning.

`prime-only.csv` joins both exact models at every \(2\le N\le515\)
for \(B=2\), plus \(N=78,B=0\) as a positive control. The first
P-start difference in that \(B=2\) scan is \(N=239\): the free value
is 46 and the restricted value is 47, both with the P opener 105.
At \(N=299\) the values are 55 and 57. There are 191 affected P-start
rows (including plateaus where the same board recurs), while none of
the S-start entries changes over this finite interval. This restriction
is not the admissible comparison **among prime options** proved above.

For reproduction, build a separate `-DPRIME_ONLY_S` binary and run
`check.py` on it with `--prime-only`. Give both binaries input
`78 0` and the pairs `2 2` through `515 2`. Join their outputs using
`python3 compare_prime_only.py FREE.csv RESTRICTED.csv`.

## Reproduction and audit

The primary cutoff is `B = floor(ln(ln(N)))`, including `B=-1` at
`N=2`. `plan.py` certifies it with rational intervals, not floats. It
computes \(\ln r\) for \(1\le r<2\) via
\(2\sum_{j\ge0}t^{2j+1}/(2j+1)\), \(t=(r-1)/(r+1)\), bounds the tail
by \(2t^{2J+1}/((2J+1)(1-t^2))\), and uses powers of two to reduce
the argument. Apply the same bracketing again to both endpoints for
\(\ln\ln N\), and require equal floors. `B=0` and `B=1` generate the
same prime set. Other `B` values are sensitivity cohorts, not primary
cutoffs.

```sh
g++ -O3 -march=native -std=c++20 -DWORDS=8 squarefree.cpp -o /tmp/sq
printf '78 0\n165 2\n455 3\n1309 5\n2717 7\n' | /tmp/sq 21
python3 plan.py primary B5
python3 check.py /tmp/sq --csv-file exact.csv
python3 rank2_audit.py 600 5
```

The optional second solver argument is a node budget per starter.
Use `-DWORDS=4,8,16,32` (one value) as needed for the interacting
vertex count; memory and time, not raw \(N\), are the binding limits.
For the widest builds, raise the process stack limit (the larger runs
used `ulimit -s 65536`).
`attempts.csv` identifies `node_limit`, `witness_limit`, `mask_limit`,
and unreported searches. `s_from_next_cut` is an independently
certified S value through the least-prime identity, without both
starters and witnesses. Only `exact` rows appear in `exact.csv`;
a blank result should not be read as zero.

`check.py` generates the same knapsack independently via recursive
prime-subset enumeration. On small boards it uses direct backward
induction and tries every legal move; it represents only the initial
interchangeable isolated primes by a count and never compresses
dynamically (217 boards, 36,074 raw memo states for the free game).
It checks both scores, the reported opener witnesses,
and the least-prime reply after every possible initial P move.
`--m1-binary` also compares M1's separately built raw solver at 78.
For additional tests, build with `-DAUDIT_PRIME_DOMINANCE` to assert
every ignored prime's explicit relative-downset certificate during
search; `-DNO_PRIME_DOMINANCE -DNO_TWIN_MOVES` disables those two
search reductions for independent consistency runs, and
`-DNO_UNIT_BANK_PRUNE` retains traversal of unit switches.
