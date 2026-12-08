# One clone-price budget for regular rank-one and rank-two stocks

The [four-pool strict example](adaptive-four-pools.md) uses
two atoms of the same normalized cost in each charged slot.
This coincidence matters. On compact **ordinary reciprocal**
one- and two-atom stocks a single supportwise rule has, up
to a vanishing aggregate error, the separate ideal clone
cost. The geometry is for the actual divisors of one donor;
the game conclusion assumes the corresponding strikes are
live at the same bank. It is not an empty-board strategy.

## Exact common frontier

There is one budget \(D\), positive label costs, and a slot
is a singleton of cost \(t\) or a pair of *distinct* labels
of total cost \(t\). Within any pair the two costs differ.
Distinct slots must designate distinct supports; tagging
the same slot twice is not allowed (combine its rewards).
The menu need not include every possible pair. Put
\[
 B_D(a,b)=\max_{j,k\ge1,\;ja+kb\le D}jk,\quad
 B_D(t)=\lfloor D/t\rfloor ,\quad
 \beta_v=B_D(v)/(1+B_D(v)).
\]
Every feasible donor satisfies
\[
                 \sum_{v\ {\rm captured}}1/B_D(v)\le1.       \tag{1}
\]

First ignore the singletons. In the graph of captured pairs,
each connected component has two disjoint sides of respective
costs \(a,t-a=b\). If these sides contain \(L,H\) labels,
then there are at most \(LH\) captured slots; its mass is
\(s=La+Hb\). With only one component \(LH\le B_D(a,b)\).
With multiple components the residual \(r=D-s\) is at least
one full pair-cost \(t\), in particular at least both \(a,b\).
Choose the side of smaller *occupied mass* \(nc\le s/2\),
not necessarily smaller individual cost. Its count can be
increased by \(\lfloor r/c\rfloor\ge r/(2c)\). Thus
\[
                 B_D(a,b)\ge LH(1+r/s)=LH\,D/s.
\]
Sum the disjoint component masses. This works pointwise for
every donor and every subgraph of its marked pairs, regardless
of the ratios of pool populations.

Now let the donor carry \(m\) singleton slots. None of these
labels can lie in a pair. Put \(B_0=\lfloor D/t\rfloor\)
and \(Q=D-mt\). If there is a pair then \(B_0-m\ge1\).
In a maximizing rectangle at budget \(Q\), its smaller integer
side count is at most \(\lfloor Q/t\rfloor=B_0-m\):
otherwise even the mandatory equal number on both sides
costs more than \(Q\). Increasing **both** side counts by \(m\)
costs precisely \(mt\) and multiplies the area by at least
\(1+m/(B_0-m)\). Hence
\[
 B_D(a,b)\ge {B_0\over B_0-m} B_Q(a,b).
\]
Apply the pair-only inequality at \(Q\), and add \(m/B_0\).
If there are no pairs the singleton bound is immediate.

Under (1), for any nonnegative frozen slot weights \(w_v\),
the static prices \(p_v=\beta_vw_v\) satisfy
\[
          \sum_{\rm captured}(w_v-p_v)
             =\sum_{\rm captured}p_v/B_D(v)
             \le\max_{\rm captured}p_v.
\]
One maximum-price S strike before P's capture pays the whole
excess. In the identity-forgetting count game, if each type
admits its full dedicated pure clone pickup, no adaptive
strategy lowers this bill to leading order: the one-dimensional
face restriction in [the finite-type theorem](face-price-program.md)
forces every price coordinate to be at least \(\beta_iw_i\).
This lower comparison does not assert completeness of a
depleted physical prime table.

The same discrete argument works when edge types are partitioned
into disjoint groups of prime labels, each with a single full
transversal cost signature of any rank at least two and of total
\(t\). In a donor the number of group cells is bounded by the
product of its available coordinate counts. The least occupied
axis has mass at most \(s/2\). Increasing it as above gives the
same estimate. Adding \(m\) to *each* coordinate for the singleton
comparison still costs \(mt\). Distinct coordinates here must be
disjoint prime pools even if costs coincide. This hypothesis does
not describe the [overlapping high-rank trade](mixed-capture-count.md).
A common transversal anchor may also be factored out: condition on
its actual multiplicities, subtract their occupied mass and
multiply every residual slot count by their product. Each original
dedicated clone admits this fixed anchor allocation times its
residual dedicated rectangle; (1) follows.

## Nearby outputs, one donor at a time

Set \(D=1\). Work on label costs at least \(u>0\); a donor has at
most \(K=\lceil 2/u\rceil\) labels, allowing bin rounding. Fix
\(\gamma>0\) and delete the pair shapes within \(\gamma\) of
\(a=b\) or \(\lvert ja+kb-1\rvert<\gamma\), and singleton shapes
with \(\lvert jt-1\rvert<\gamma\), for positive integers with
total count \(\le2K\). Suppose the retained slot sums lie in
\([t-h,t+h]\). Choose \(h\) sufficiently small after \(u,\gamma\).

Graph only the retained slots captured **in this donor**, not all
edges in the market. Pair edges go from strictly below \(t/2\)
to strictly above. A captured singleton cannot also be an endpoint
of a captured pair, since every other atom costs at least \(u>2h\).
In a component pick one low vertex of cost \(a\), snap all lows
to \(a\) and all highs to \(t-a\). Following a simple path shows
that the displacement is at most \(Kh\) per coordinate. Snap
singletons to \(t\). The resulting donor fits
\(D'=1+K^2h+o_N(1)\), where the last term allows original
multiplicative prime bins. The integer clearance keeps every
dedicated snapped capacity at \(D'\) identical to its original
one at 1: each relevant integer budget inequality changed by
at most \(O(K^2h)+o_N(1)<\gamma\), and larger multiplicities
cannot fit. Applying (1) at \(D'\) gives the **exact** budget
inequality at all retained original slots in this collar.

## One clock across distant outputs

Let \(X\) be the parent residual log budget. The following scope
condition is important: frozen rewards in common terminal units
must satisfy \(w_v\le C A_X/m_v\), for the *actual* slot product
\(m_v\), with fixed \(C\). Use exact costs \(\log(m_v)/X\), or
bin coordinates differing by \(O(1/X)\). Suppose the total
original reciprocal mass \(\sum_v1/m_v\) is bounded at this
compact cutoff. On the exceptional shapes above, and on light
slots \(w_v<\eta A_X/m_v\), use full price \(w_v\); they have
no excess. On other slots start with \(p_v=\beta_v w_v\).

For one donor consider its cheapest-cost retained heavy slot.
Every retained heavy slot within \(h\) of it is in a single
collar, whose excess is covered by the largest captured \(p_v\).
Each more expensive heavy slot has weight at most
\(O(C\eta^{-1}e^{-hX})\) times that largest price, since the
cheapest is heavy and \(\beta_v\ge1/2\). There are at most
\(O(K^2)\) such slots. Multiply all retained heavy prices by
\(1+O(K^2 C\eta^{-1}e^{-hX})\); this stays below \(w_v\)
for large \(X\) because dedicated caps are bounded. This
is **one** globally valid supportwise price, not separate
S clocks for separate collars.

For full original prime bins, on compact shapes the singleton
and pair reciprocal measures converge to \(da/a\) and at
most \(da\,db/(ab)\). Thus the geometric exceptional weights
sum to \(O_{u,C}(\gamma A_X)+o(A_X)\); the light slots cost
\(O(\eta A_X)\). For any fixed tolerance choose
\(\gamma,\eta\), then \(h\), then take \(X\to\infty\).
The single-clock bill exceeds the separate clone bill by
\(o(A_X)\) in this iterated sense. This does not handle tails
with \(u\downarrow0\) without uniform integrability, singular
weights concentrated on a diagonal, new overlapping higher-rank
supports, history-dependent activation, or S's duties at other
physical banks.
