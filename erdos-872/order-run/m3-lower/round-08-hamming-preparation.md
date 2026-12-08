# What an empty Hamming band does and does not force

The strict inequality below the unrestricted full-clone crossing
is **not** asserted here. There is a real local empty-board result:
adaptive S cannot preempt *all* profitable Hamming bursts, even
at the scale of a positive fraction of the narrowest target class.
The physical signed stakes of other completions remain an issue
when applying this to the full opening game.

## Force a clean positive-density reservoir from empty

Use the fixed 600 distinct pools of the 300-pair, 165-heavy
construction `fa73aca`. A full test donor chooses one label in
each pool. It fits the budget, contains one target of each of the
\(Q=\binom{300}{165}\) marked classes, and \(Q>10B\) for the
dedicated integer cap \(B=2^{290}\). Set \(M_*=\min M_J\), where
\(M_J\) is the number of slots in a marked class. These counts are
comparable. The following reservoir argument uses *all lower
ordinary projections of the full donor*, including both bins
of the same pair. Target-wise proper faces alone do not suffice.

Play on the endpoint board. Partition those nonempty projections
of cost below \(t\) by their distinct nominal sums \(c\), increasing.
There are finitely many levels independent of \(n\); distinct
levels have a fixed positive exponent gap. Tied projections have
the same rank by the independent perturbation coefficients at each
pair. Consequently their slot counts \(N_J\) are comparable within
a level, by the fixed-ratio prime bin estimate.

At a level the vertices of one shadow board are all its ordinary
slots over all its constituent types. Each full donor that passed
all earlier levels defines one edge: the set of its projections at
this level. It has one vertex per required type, at most \(h_c\)
in total. With \(P_0\) the original number of full donors, a vertex
of type \(J\) has degree at most \(P_0/N_J\). Two different vertices
of that same type cannot occur together. If two different tied
types occur, neither contains the other and their jointly prescribed
labels fix at least one extra pool of size \(\ge m_{\min}\).
Their codegree is consequently
\(O(P_0/(\max_J N_J\,m_{\min}))\), allowing fixed type constants.

Apply the one-test potential of `3ba4bfa`,
\(\Phi=\sum_{e\cap S=\varnothing}2^{-|e\cap U|}\). P takes one
vertex of maximal marginal; its gain pays the next S loss up to
one maximum pair codegree. A genuine prior S divisor of a
positive-marginal slot was a proper already protected projection,
or names this exact slot. A repeated bin cannot divide the
singleton-label request. Thus a credited slot can be acquired by
maximal live multiple or is already down. S moves that do not
take a modeled slot are free for this board. At most \(O(\max_J N_J)\)
turns cost \(o(P_0)\) in total pair errors. Direct prehits before
this level also cost \(o(P_0)\) by the fixed cost gap and degree
bound. This leaves at least \(2^{-h_c}\) times its entering
donor count minus \(o(P_0)\) all-P edges. Iterate the finitely
many levels. A fixed \(\rho>0\) fraction of *all* full donors
now has every low projection physically down.

This does not require \(\rho\) uniform in the 300-pair geometry;
it is fixed before \(n\) grows. The preparation used \(o(M_*)\)
real turns. On the next \(\lfloor\epsilon M_*\rfloor\) P turns
seek a Donor from this reservoir with all \(Q\) marked slots live.
Every target is a uniform marginal under the original full product
stock. The total fraction removed by down or same-cost S slots
after \(j\) turns is at most \(((J_0+1)j+o(M_*))/M_*\), where
\(J_0\) is a fixed bound on the number of marked divisors of one
legal P move. Lower S blockers were excluded by the reservoir.
Higher-cost blockers remove only \(o(1)\) raw fraction through
this entire phase, by their fixed positive gap and bounded-label
incidence. Take \(\epsilon<\rho/[4(J_0+1)]\). This forces a
genuine all-\(Q\) burst from empty, with either starter. The
stock of virtual full donors may be much larger than the target
count; it is only a potential, not enumerated physical moves.

This proof has **not** given \(\beta\) times the *original*
unprepared target population, \(\beta=B/(B+1)\): S can kill
low slots before they are protected. It proves a stronger
readiness conclusion than a single lucky joint move, not a
global pressure increase. Nor does it ask for a positive gap
on arbitrary signed target weights.

## Do not discard every high-rank foreign completion

On the proposed ternary patch \(t=1/2-\sigma<1/2\), a marked
completion may have a majority filler \(d=1-t-u>1/2\) and a
242-atom next head \(E\), with \(u\ll\sigma<\min E\).
There is no same-parent predicate containing this \(d\) before
the band at \(t\). This fact is about that completion, not every
completion of the same physical ordinary slot.

An explicit foreign family illustrates why one cannot eliminate
all rank-\(r+1\) continuations just by taking \(\sigma\) small.
Split \(d\) into \(g=d-e<1/2\) and \(e\in(2\sigma,3\sigma)\).
The total residual and the number of canonical heads are
unchanged. For sufficiently small \(\sigma\), in the marked
shape the heads are \((d),(E)\); in the alternative they are
\((g,E),(e)\). Indeed all the lights before the last fail to
cross if their small perturbations are below \(u\); after the
last light the residual \(e+u\) is much smaller than that atom,
and then \(e>u\). Before the light band the many remaining
lights outweigh each earlier heavy. This example uses arbitrarily
small *positive*, not zero, residuals and perturbations.

For fixed \(r\) this alternative need not have vanishing
ideal pre-terminal weight relative to the marked path. Take
base costs from a fixed commensurable pattern, perturbations
\(o(u)\), and let \(u\ll\sigma\downarrow0\). Every nonempty
subset of \(E\) alone is unchanged. For \(g+\) a nonempty
subset of \(E\), doubling \(g\) is impossible, and the
budget for the remaining labels has changed only by \(e\).
The capacities match the marked \(d+\) subset capacities away
from thresholds; at exact base thresholds the changes are on
the same feasible side if the positive marked slack exceeds the
perturbation. This last condition may instead be imposed on the
chosen local patch; no uniform floor-continuity is assumed.
The singleton \(g\) has two-clone coupon \(2/3\) rather than
\(1/2\). Extra masks involving \(e\) which omit one of the
macroscopic old atoms have loss \(O_r(e)\), because the omitted
atom supplies that much spare space in units of \(e\). The one
additional full mask has compulsory half. Thus in such patches
the foreign/marked product ratio approaches \(2/3\), not zero.
The extra raw factor \(\int_{2\sigma}^{3\sigma}de/e=\log(3/2)\)
is likewise nonvanishing (and \(dg/g\) replaces \(dd/d\) at
bounded relative density). This is a finite-word obstruction to
a **blanket** rank-tail deletion estimate, not a pressure lower
bound for every exterior history. The small check
`check_foreign_split.py` compares complete integer subset prices,
including both compulsory halves, in a rational 4-atom instance:
the ratios at \(\sigma=10^{-3},10^{-4},10^{-5}\) are respectively
`.553792179`, `.654345355`, `.665423461`.

This particular foreign class may be benign for a different
reason: \(t-g=O(\sigma)<\min E\) prevents \(g+\) a marked atom
from having been scored before \(t\), and the small extra coordinate
has large clone capacity in earlier partial projections. The
quantity that needs controlling is the **bias in the aggregate
conditional stakes**, not the rank of every possible completion.
If other raw stake is simply thrown away, the most a marked slot
can regain over its own ordinary coupon is
\(W_{\rm mark}/(B+1)\), not \((Q/B)W_{\rm mark}\).
