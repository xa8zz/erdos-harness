# If only the full support can overload, static stock prices are exact

This is an exact **complete count-model** result. It classifies
three equal-mass product signatures, even when their axes overlap.
It neither declares that an adversarial physical portfolio is
complete nor changes the independent strict game theorem
`d479025`. Values are nonnegative and frozen; labels within a
stock type are interchangeable in this model.

Let \(\mathcal C\subset\mathbb Z_{\ge0}^k\) be a finite downward
pickup menu, with \(B_i>0\) the maximum pure pickup in type
\(i\). Each P turn takes an allowed vector from the current
stocks, earning \(w\cdot c\); each S turn deletes one
remaining ticket. Types of zero capacity are immaterial.
Put \(p_i^0=w_iB_i/(1+B_i)\). A supportwise reference price is
an element of
\[
 \mathcal P=\{p^0\le p\le w:\quad
   (w-p)\!\cdot c\le\max_{i:c_i>0}p_i
       \text{ for every nonzero }c\in\mathcal C\}.
\]
This is a finite union of polytopes indexed by price order.
Suppose \(p^0\) satisfies **all proper-support** cuts, although
there may be overload when all \(k\) types participate.
Then for any limiting stocks \(x\ge0\), either starter,
\[
     \lim_{n\to\infty}V(\lfloor nx\rfloor)/n
                   =F(x)=\min_{p\in\mathcal P}p\cdot x .
\]
It may be strictly larger than \(p^0\cdot x\). The distinction
is that adaptive play does not reduce the *best supportwise
static certificate* further. Without the proper-support
hypothesis, the heterogeneous three-type examples in the
other tracks genuinely do reduce it.

**Upper.** S removes a highest-\(p\) remaining live ticket.
Its removal pays the gain from P's next pickup in the
potential `score + p·remaining`; any nonzero support of
that pickup was available at the S turn. An initial P
move is bounded. Minimize over the initial static price.

**Interior lower.** Write
\[
  \mathcal H(p)=\max_{c\in\mathcal C}(w-p)\cdot c-\max_i p_i.
\]
For a strictly positive \(x\), take *any* convex combination
\(p\) of exact minimizing prices at \(x\). All proper cuts
hold at \(p\), since \(p\ge p^0\). If \(\mathcal H(p)<0\)
the full-support cuts are all strict and \(p\) is feasible.
If \(p_j>p_j^0\), lower this coordinate slightly: all
proper cuts still hold by monotonicity from \(p^0\), and
the full cuts still hold by their strict slack. This gives
a smaller value at the same \(x\), contradiction. If
\(p=p^0\), a pure \(B_i\) move at an index maximizing
\(p_i^0\) already gives \(\mathcal H(p)\ge0\).
Thus \(\mathcal H(p)\ge0\) throughout that entire hull.
This argument does not assume \(\mathcal P\) itself convex.

Use the finite vertex list of the price polytopes and the
soft minimum \(F_h(x)=-h\log\sum_{p}\exp(-p\cdot x/h)\).
On a compact interior slab \(x_i\ge\delta\), uniformly
\(\mathcal H(\nabla F_h)\ge-o_\delta(1)\) as \(h\downarrow0\).
Indeed every subsequential limit of the finite gradient
mixture is supported on limiting exact minimizers at the
limiting point. The previous paragraph and continuity
give the assertion. Also \(|F-F_h|=O(h)\) and the
Hessian norm is \(O(1/h)\).

At each interior P move choose \(c\) maximizing
\((w-\nabla F_h)\cdot c\). Its full vector fits for
large \(n\). Comparing P and the following S strike
using \(nF_h(\text{stock}/n)\), the unscaled potential
drop is at most \(o_\delta(1)+O(1/(nh))\) in the above
smoothing limits. There are \(O(n)\) rounds; an initial
S move costs \(O(1)\).

**Exit.** When one stock first drops to \(\delta n+O(1)\),
omit it in the lower comparison. On the remaining
proper face the pure lower \(p^0\) is attained by
highest-price pure \(B_i\) pickups, with only a bounded
number of leftover tickets per type. An S deletion
outside that face can be treated as a pass. At the
corresponding face of the price problem, \(F=p^0\cdot x\):
extend \(p^0\) on the present types by \(p_j=w_j\) on
absent types, and drop those zero-gain coordinates
from every cut using downward closure. Thus omitting
the low-count type costs at most \(O(\delta n)\) in
the potential. This also deals directly with initial
zero coordinates. First let \(n\to\infty\) for fixed
\(h,\delta\), then \(h\downarrow0,\delta\downarrow0\).

## Every two equal-mass templates have the pure price

For a fixed physical donor, take two distinct type
signatures \(A,B\) of common base total \(t\), each
one named label from each of its component pools.
The same pool has the same positive cost in all the
types using it. Fix all donor multiplicities on
\(T=A\cap B\), write \(K\) for their product and
subtract their occupied cost to leave \(C'\).
If both types are represented, \(A\setminus T\) and
\(B\setminus T\) are disjoint and have equal positive
total. The actual pickups are at most \(K\) times
their private products. The full dedicated maxima obey
\(B_i(C)\ge K B_i^{\rm private}(C')\) by reusing the
same complete donor assignments on \(T\). Apply
`b6dcee5` at \(C'\) and cancel \(K\):
\(\sum_{i=A,B}c_i/B_i(C)\le1\). For just one
represented type the conclusion is immediate. This
works identically for a full sunflower family when,
after removing its common core, all (equal-total)
petals are pairwise disjoint.

It follows that **any three distinct equal-mass
signatures**, not just private types, meet all
proper-support price constraints at \(p^0\).
A subpickup that drops one type from an underlying
donor is covered by applying the result directly to
the remaining pair. The finite-menu theorem above
applies. Thus an adaptive advantage *over supportwise
static prices* in such a complete, synchronized
product menu requires at least four types. This does
not forbid a joint P effect relative to the individual
clone prices, a changing unbalanced scale, or an
identity-sensitive effect on a real sparse/filtered
reservoir. Distinct signatures are essential; one
physical slot scored twice is not two independent
ticket populations.

In the generic geometric regime M4's earlier
`hour5/joint-load/triads.md` proves the *stronger* pure
unit-load inequality for any three internally cancellative
equal-mass support signatures. Applying that result on
every proper face of a **four**-type generic menu now
gives the static-fluid equality for four types as well,
even if the full four-type donor itself overloads. Thus
a genuine adaptive gap beyond the supportwise static
envelope there needs at least five types. This is distinct
from the more elementary pair argument which permits
degenerate equalities on a three-type count model.

## All generic equal-mass **rank-two** cohorts have the pure price

For rank two the signatures are the edges of a graph
on the named prime pools. Every edge \(uv\) has
\(a_u+a_v=t\). In a connected bipartite component
the vertex costs therefore alternate between a common
\(s\) on one side and \(t-s\) on the other. Its
dedicated capacity \(B(s,t-s;C)\) is identical on
every edge. For any donor the total pickups in that
component satisfy
\[
   \sum_{uv\in E}k_uk_v
       \le\left(\sum_{u\in L}k_u\right)
          \left(\sum_{v\in R}k_v\right).
\]
Collapse the component to this single two-axis
private type with cumulative multiplicities and the
same total spending. All such collapsed components
are disjoint and of base cost \(t\); `b6dcee5`
implies \(\sum_e c_e/B_e\le1\) even if their distinct
left costs differ across components. Hence \(p^0\)
is already sufficient on *all* supports, independent
of how many types occur, with pure pairing giving
the matching complete count value.

A nonbipartite connected component contains an odd
cycle and forces every one of its vertex costs
exactly \(t/2\). Each of its two-atom terminal
signatures then has a nontrivial signed difference
zero. It is excluded by the robust angular clearance
on genuine positive-dimensional geometric charts.
A pressure model may not call this diagonal a generic
equality of two freely varying prime logs. This
explains the limitation on lifting the equal-cost
affine three-line toy by a rank-two full-dimensional
ticket model. This rank-two conclusion concerns
plain pair signatures at one genuine synchronized
threshold, not arbitrary incidences or allowances
at differing scales.
