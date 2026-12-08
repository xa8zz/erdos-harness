# Exact empty versus prepared minimax on a full dense pair chart

Take the actual rootless endpoint divisor game on \(\{2,\ldots,N\}\):
P claims the live downset of a maximal live integer, and S bars the
live upset of a minimal live integer. The payoff in this note is
**only the indicated marked subtotal**, not the original game length.
Every other integer and every legal physical move remain available.

Let \(\mathcal P\) be a pool of \(m\) primes such that every two
distinct members fit in capacity \(N\), but no three do. The marked
slots are all \(\binom m2\) products \(pq\) of different members.

* With unit weights, the **exact empty-board** value, P first, is
  \[
      G(3n)=n^2,\quad G(3n+1)=n(n+1),\quad G(3n+2)=(n+1)^2 .
  \]
  With S first it is \(G(m-1)\) for \(m\ge1\) (zero at \(m=0\)).
* At a reachable prepared history, all point primes are P-down while
  all the *same* pair slots are still live and every pair can still
  be picked. Each player then gets one available pair per turn.
  The P value is exactly the ceiling/floor of \(\binom m2/2\)
  for the two starters. The empty/prepared value ratio tends to
  \(4/9\), although the slot counts, weights and one-pair pickup
  cap at the two entries are identical.
* This discrepancy has **positive harmonic mass in open normalized
  log coordinates**, without requiring sparse line slots or a chart
  collapsing to a cost equality. Fix \(1/3<a<b<1/2\), take every
  prime in \((N^a,N^b)\), \(v_p=1/p\), and put weight
  \(v_pv_q\,k(\log p/\log N,\log q/\log N)\) on the pair, for any
  prescribed continuous symmetric nonnegative kernel \(k\) on
  \([a,b]^2\). If \(T\) is the total such weight, the empty-board
  value is \(2T/9+o(1)\), versus \(T/2+o(1)\) prepared, for
  either starter. In particular for \(k=1\), writing
  \(W=\sum_p1/p\to\log(b/a)\), the two values are
  \(W^2/9+o(1)\) and \(W^2/4+o(1)\). The \(o(1)\) is absolute.
* In fact no shape smoothness or factorization of the **marked
  coefficients** is needed. Uniformly for all precommitted symmetric
  label matrices \(0\le K_{pq}\le1\), use weights \(K_{pq}v_pv_q\).
  The same two fractions hold up to \(o(W^2)\) whenever
  \(\sqrt m\,\max_p v_p/W\to0\). This is an absolute error in units
  of the full product mass, not a relative assertion on a negligible
  marked subset.

This solves one real local minimax problem, not the minimax of a
band carrying further signed continuation tickets. It shows concretely
which missing history a count-only state would have to encode.

## Actual moves, not a fictitious projected pass game

Two live point primes have a live product. Otherwise a P-down
multiple would already have banked both, or an earlier S move would
have been one of its prime divisors or that product itself; the latter
is not a minimal live move while a prime divisor remains live.
The same argument works with one live point and one P-down point.
P can claim the live product by taking a maximal live multiple;
any such multiple contains no third designated point. Conversely
every P move banks at most two new points and scores at most one pair.
S can affect at most one point. Apart from striking a point prime,
S can kill at most one pair: each pair's only nonunit divisors are
itself and its two point divisors. Once the points of a remaining
pair are both P-down, the pair itself is a legal minimum, and P can
still take a maximal live multiple. Neutral outside moves do not
oblige the other player to skip a productive move.

In the open chart the preparation is legal: for each \(p\) choose
a fresh off-pool prime \(h_p\in(N/(2p),N/p]\). There are
\(\gg N^{1-b}/\log N\gg m\) choices uniformly. P selects the maximal
\(p h_p\), while S takes unrelated isolated top-half primes. No pair
is then scored or killed. The final mover can be arranged by a neutral
isolated turn. This construction applies also to the unit-weight
result whenever the carriers are available; the empty formula only
requires the pair and triple capacity assumptions. A second literal
upper-shell example uses all \(p\in[.80,.90]\sqrt N\). A single
off-pool \(h\in[.95,1.00]\sqrt N\) can be reused in the preparation:
the different \(ph\)'s are still maximal and live. Every scored \(pq\)
is now a genuine upper-shell integer in \([.64,.81]N\). That example
has shrinking normalized log width, unlike the harmonic example;
the two claims are not exchanged.

## Exact unit-weight formula, including parity

For P-first and \(m\ge2\), put \(k=\#\{\text{eventually P-down
points}\}\), \(s=m-k\). At the end of the point phase the only
possibly scoring pairs are the \(\binom k2\) on the banked points.
On any as-yet-unsettled such pairs, each acting player can take or
kill precisely one; a player who chooses a neutral move can only
help the other player's bound.

For the upper, S always strikes a live point until none remains.
If the phase ends on an S move, P has made \(s\) moves, scored
\(c\le s\) pairs, and moves next. If it ends on P, then \(c\le s+1\)
and S moves next. No S point strike killed a pair between two banked
points. In both cases the P score is at most
\[
                  F_m(k)=\left\lfloor
                    \frac{\binom k2+m-k+1}{2}\right\rfloor .
\]
Since P can bank at most two points per turn,
\(k\le\lfloor 2(m+1)/3\rfloor=\lceil2m/3\rceil\).
At \(k=0,1\) the actual score is zero; from \(k=2\) onward \(F_m\)
is nondecreasing.

For the lower, P takes two fresh points in one pair on each P turn
while at least two remain. At the last singleton P takes its pair
with an already banked vertex; such a vertex exists since \(m\ge2\)
and P started. Every one of these \(t\) P moves scores exactly one
distinct pair. If S ends the phase then \(k=2t,\ s\le t\);
if P ends it then \(k\ge2t-1,\ s\le t-1\).
Thus \(k\ge\lceil2m/3\rceil\). An S move not spent on its \(s\)
point strikes can have killed at most one pair inside this final
bank. There were at most \(t-s\) such moves if S ended the phase
(P next), and at most \(t-1-s\) if P ended it (S next).
Taking one remaining banked pair per P turn gives in both cases
at least \(F_m(k)\), with exactly the same rounding as in the upper.
For example when P ended the phase this lower is
\[
 t+\left\lfloor\frac{\binom k2-t-(t-1-s)}2\right\rfloor=F_m(k).
\]
Substitution of \(\lceil2m/3\rceil\) gives the three formulas. For
S-first the initial S move can kill one designated point, giving the
same game on \(m-1\), or be neutral on all marked slots, in which
case P's lower on \(m\) still applies. Outside up-closures do not
change the live-product argument. Since \(G\) is nondecreasing this
gives exactly \(G(m-1)\).

## Positive-mass shape profiles

First take \(k=1\). More generally the scalar argument works with
nonnegative \(v_p\), \(W=\sum v_p\), \(\Delta=\max v_p\), and error
\(O(m\Delta^2)\). For the upper S takes the heaviest live point;
the **following** P turn can bank weight at most twice that S strike,
apart from an initial unmatched P turn. Thus final banked point
weight \(A\le2W/3+O(\Delta)\). For the lower P takes the two
heaviest live points together; now the **following** S point strike
costs at most half their combined weight, apart from a possible
initial S strike. A last singleton leaves no ensuing point loss.
Thus \(A\ge2W/3-O(\Delta)\). In either strategy the point phase
lasts \(O(m)\) plies. The pair mass on the bank is
\((A^2-\sum_{\rm banked} v_p^2)/2\); separately S-killed or
P-downed pairs there during the phase contribute at most
\(O(m\Delta^2)\). Drafting the remaining edges in decreasing weight
gives half that mass up to one more maximum edge. The prepared argument
is identical with \(A=W\). In the prime chart \(W=O(1)\) and
\(m\Delta^2\ll N^{b-2a}/\log N=o(1)\).

For a nonconstant shape valuation, fix a partition of \([a,b]\) into
\(J<\infty\) types and first suppose \(k_{ij}\) is constant on their
rectangles. Write \(W_i,A_i\) for total and banked point weight in
type \(i\). The normalized pair mass on the bank, ignoring a diagonal
of size \(O(\|k\|_\infty m\Delta^2)\), is the nonnegative quadratic
\(\frac12\sum k_{ij}A_i A_j\). No assumption of independent slot
survival is made.

P's lower policy responds to a point strike in type \(i\) by taking
its two heaviest remaining points there, filling any spare capacity
elsewhere. On a neutral opposing move choose any live points. P takes
two whenever possible, so the point phase is short. For each type
and threshold \(t>0\), each S point strike of weight \(\ge t\) can
be matched with the two subsequent P picks above \(t\), except at
the final depletion of this threshold in that type. The shortfall
is at most two even when the count was exhausted by that S strike.
Integrate thresholds from zero to \(\Delta\). This gives
\(A_i\ge2(W_i-A_i)-2\Delta\) simultaneously for all \(i\).
The compulsory starter's unmatched P pick only helps.

For the upper, after a P move with up to two newly down points
pad its list to two by nulls. S samples one of its two positions
uniformly, freshly after seeing the move. If a real point of type
\(i\) is sampled, S takes the heaviest available point of that type,
otherwise S takes any live point. If the sampled type is exhausted,
take any live point as well. An initial unmatched S move is free.
If P ends the point phase, sample its last list in the analysis
even though no point response remains. For each threshold, at most
the *last* sampled point of that type above threshold misses such an
S response: thereafter all such points are settled. Hence, pathwise,
\[
 W_i-A_i \ \ge\ (\text{sampled weight of type }i)-\Delta .
\]
The sampled weight minus \(A_i/2\) is a martingale sum with increments
at most \(\Delta\), conditional on all earlier decisions and the
newly observed P move. S removes one point whenever any is live;
padding at termination, there are at most \(m+1\) draws. Thus its
expected absolute deviation is at most \(\sqrt{m+1}\Delta=o(1)\).
In particular \(\mathbb E[(A_i-2W_i/3)_+]=o(1)\) for each of the
fixed types. The bounded nonnegative quadratic is increasing in every
coordinate and Lipschitz on \([0,W]^J\). The two policies therefore
match its value at \(2W_i/3\), up to \(o(1)\); for S use expectation
and the finite perfect-information game's pure minimax principle.
This is not a promise that one pure S strategy enforces simultaneous
pathwise bounds on all type weights.

Each settled bank then drafts its pair weights one at a time as above.
This proves the \(2/9\) and \(1/2\) coefficients for finite step kernels.
For continuous \(k\), choose nonnegative lower/upper step kernels
uniformly within any fixed \(\varepsilon\), or use the bound
\(\varepsilon W^2/2\) on **every** realized payment difference.
Take \(N\to\infty\) before \(\varepsilon\to0\). The harmonic density
itself tends to \(ds/s\) on \([a,b]\) by the prime harmonic sum.
In particular \(T\to\frac12\int\!\int k(s,t)\,ds\,dt/(st)\).
The valuation must be prescribed and nonnegative; the argument does
not settle adaptive signed prices at other ancestors.

## Uniformity over every bounded precommitted label matrix

Put \(\pi_p=v_p/W\) and \(K_{pp}=0\). For any \(\varepsilon>0\)
there is a partition into at most \(J=2^{\lceil1/\varepsilon^2\rceil}\)
types such that the block conditional expectation \(\bar K\) under
\(\pi\times\pi\) satisfies
\[
 \left|\sum_{p,q\in D}(K_{pq}-\bar K_{pq})\pi_p\pi_q\right|
                              \le\varepsilon
             \qquad\text{for every }D\subseteq\mathcal P .
\]
Indeed start from one type; if \(D\) fails the estimate, split each
existing type by membership in \(D\). The function \(1_{D\times D}\)
belongs to the new step space and has \(L^2\) norm at most one.
Its inner product with the difference of the new and old conditional
expectations is exactly that discrepancy. By Cauchy–Schwarz and the
orthogonality of these nested projections, the squared \(L^2\) energy
increases by more than \(\varepsilon^2\). It is at most one throughout.
This is a finite weighted weak-regularity argument; it does not require
a limiting graphon or a regularity bound for every subgraph.

Use this partition in the two point policies. For any realized bank
\(D\), including one selected against the policy, its **entire true
pair mass** and its step-quadratic bank mass differ by at most
\(\varepsilon W^2/2\), using the ordered pairs including the new
step diagonal. The true diagonal is zero; if excluded in either
step formula its cost is at most \(m\Delta^2\). At the final draft
use the *actual* \(K_{pq}v_pv_q\), so no approximation is demanded
on the precise half of the edges won later. The total mass of the
step matrix agrees with the original under \(\pi^2\). Nonnegativity
and \(K\le1\) are preserved by conditional expectation.

Let \(t=\sqrt m\,\Delta/W\). The expected excess of each banked
type over target \(2W_i/3\) in the upper is \(O(tW)\); the
lower-side shortfall per type is \(O(\Delta)\). When comparing
two coordinate vectors one-sided by their coordinatewise minimum
or maximum, the quadratic changes by at most a fixed multiple of
\(W\) times their total one-sided excess or deficit (both unaltered
vectors have total \(\le W\)). Thus, uniformly over all \(K\),
\[
 \frac{|E_{\rm empty}(K)-(2/9)T(K)|}{W^2}
     =O\!\left(\varepsilon+
               2^{\lceil1/\varepsilon^2\rceil}t+t^2\right).
\]
For \(t\to0\) take \(\varepsilon^2=2\log2/\log(1/t)\), giving
\(O(1/\sqrt{\log(1/t)})\). At fixed \(1/3<a<b<1/2\) this is
\(O_{a,b}(1/\sqrt{\log N})\) on the harmonic prime chart. The
prepared error is only a final one-pair boundary. For a family of
nonnegative unbounded matrices with uniformly vanishing \(L^1(\pi^2)\)
tails, truncate the kernel first; the payoff on every play changes
by at most the discarded total. Without such a condition the
absolute estimate does not become relative on a few large stakes.

The matrix and partition may depend on \(N\) and on the complete
preannounced valuation. This is not one universal pure strategy
covering all matrices selected *after* S observes the actual bank.

The independent check `python3 -B check-pair-draft.py` used the
uncompressed integer game on 37 small boards (678,548 reachable
live-set/turn states), 406,741 states of a separate point/edge quotient
through 48 named points, 3,150 interior greedy-value equalities, an
actual five-point preparation, 2,154 fully enumerated history-dependent
sampling paths and 7,385 induced-bank discrepancy comparisons with
152 positive partition-energy increments. These examples corroborate,
but do not substitute for, the two strategy bounds.
