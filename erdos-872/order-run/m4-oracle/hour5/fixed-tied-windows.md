# Fixed real prime pools: population order resolves mixed-rank ties

**A two-sided actual-game theorem, not a claim about a growing
continuum of prime bins.** For fixed \(d\) pick disjoint prime
pools \([c_iN^{v_i},C_iN^{v_i}]\), \(0<c_i<C_i,\ v_i>0\).
Their sizes are \(m_i\asymp N^{v_i}/\log N\). Assume no finite
working integer cost is exactly 1. Give nonnegative weights to a
fixed family of transverse types \(F\): a tuple takes one label
from each of its bins and fits the budget. Write \(W\) for total
weight. Assume bounded incidence concentration, for example
\(\sum_F M_F\max w_F=O(W)\), \(M_F=\prod_{i\in F}m_i\); the
weights themselves may vary with \(N\). Inside every scored family
assume the costs of all different working types are distinct, as in
M2 `5fa9ccd`. Rational independence of its label costs suffices.

Let \(\mathcal E\) contain the nonempty subsets of these \(F\)'s.
For \(E\in\mathcal E\) set \(t_E=\sum_{i\in E}v_i,\ r_E=|E|\),
\(b_E=\max_{\sum_{i\in E} n_iv_i<1}\prod n_i\) (positive integers),
\(\theta_E=b_E/(1+b_E)\). Suppose that for *each* tie class
\(\mathcal C=\{E:(t_E,r_E)=(t,r)\}\) and each feasible donor
\(\sum k_i v_i<1\), the integer unit-load inequality holds:
\[
                 \sum_{E\in\mathcal C}{\prod_{i\in E}k_i\over b_E}\le1 .
\]
No simultaneous unit budget is needed across **different ranks at
the same log cost**. For either starter the actual terminal downset
minimax on this weighted objective is
\[
 (1+o(1))\sum_F\sum_{x\text{ of type }F}w(x)
                    \prod_{\emptyset\ne E\subseteq F}\theta_E .
\]
This is one common objective in one play. M2's simultaneous lower
applies directly; the finite set of fixed-ratio pools needs no
global cost separation. The proof below is the other direction.

**S's schedule.** Process classes by increasing \(t\), and for
equal \(t\) by **decreasing** rank. All strict subfaces of a
transverse target are earlier. A type-\(E\) slot population is
\(M_E\asymp N^{t_E}/(\log N)^{r_E}\); *every* earlier class is
\(o(M_E)\), since there are only finitely many pools. S can complete
each class using at most its number of slots, targeting a live slot
on every turn (a live minimum below it suffices). Hence all preceding
P turns together are \(o(M_E)\). An actual P move contains at most
\(O(1)\) modeled prime factors; unmodeled primes and repeated prime
powers cannot increase that count. The no-budget-tie hypothesis
makes the exact limiting knapsack admissible uniformly for large
\(N\). Early P wins in the current class have negligible total
tracked price by the incidence bound. Early S hits only help S.

At stage entry give each still-tracked target its weight times the
future discounts. By internal separation it has at most one current
projection. A live current slot \(x\) of type \(E\) gets frozen
undiscounted completion weight \(h_x\). Its contribution before the
stage was \(\theta_E h_x\), after the stage either \(h_x\) or zero.
Choose a still-live slot maximizing \(\theta_E h_x\). Pair each P
action with the preceding S action: each new P slot of type \(F\)
gains \((1-\theta_F)h_y\le \theta_E h_x/b_F\). The S loss covers
the sum because the *whole actual donor* obeys the class unit load.
An unmatched P opener costs \(o(W)\), since every nonempty pool
population tends to infinity. Positive-weight slots already have
every proper divisor down; other S side effects need not be charged
to this upper estimate. Summing finitely many stages gives the
upper formula. Its main is bounded below by a fixed multiple of
\(W\). This argument would not justify ordering polynomially many
changing populations using a single factor of \(\log N\).

**New sufficient classes.** `joint-load/triads.md` proves the
integer budget for every three tied internally independent supports,
with arbitrary donor multiplicities. It suffices here if every
feasible donor activates at most three supports in a class. A class
of *any* size is also solved if every support has a private label,
or its total nonprivate cost is at most the tied cost. These
conditions are on the class, not on every target in the objective.

**Arbitrarily large, genuinely noncovered example.** Pick positive
\(w,a_1,\ldots,a_r\) rationally independent with 1, scaled so that
the target fits, and use pools of exponents \(w,a_j,V_j=w+a_j\).
Score the central profile of all \(V_i\) and the \(r\) side
profiles replacing \(V_j\) by \(\{w,a_j\}\). The weights may balance
all \(r+1\) profile totals. Each profile is internally independent.
The original tied family cannot have a positive exact-atom cover:
no binary transversal containing \(w\) can also hit the central
profile without hitting a side twice. In particular the full
joint-load problem for split-stars at general multiplicities may be
left open.

A subface cost is determined by its index set \(I\) of represented
private coordinates and its coefficient of \(w\). Without any
private label, the subface is the one heavy set on \(I\), with or
without the single \(w\). Every other subface has exactly one
\(a_j,\ j\in I\), heavies at the remaining indices, and \(w\)
either absent or present. A heavy-only set and a replaced set can
tie only when the latter includes \(w\); then its rank is larger
by one. Thus every nonsingleton \((t,r_E)\)-class has a private
\(a_j\) on **every** member. The whole fixed weighted split-star,
with all its transverse subprojections, has the exact common
product formula at every fixed rank. This conclusion is a labelled
prime-board minimax, whereas the all-integer cone tests at fixed
donor size are standalone packing statements.

`python joint-load/triad_replay.py` independently reoptimizes small
integer capacities, lifts split Venn groups with unequal donor counts,
and exhaustively classifies the split-star strata through rank 12.
