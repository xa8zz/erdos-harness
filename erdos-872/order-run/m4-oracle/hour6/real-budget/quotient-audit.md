# Centered replacement circuits share the elliptic budget

**PASS `79e8dfb` (simultaneous offer theorem, not a numerical
critical-point certificate).** Once compulsory common labels have
been stripped, exact integer prices for pair-locked supports can
replace their smooth prices **without discarding the all-rank
smooth prices on other supports**.

The proof in `harmonic-budget.md` uses a common real vector space,
vanishing unweighted vector sum on every listed edge, and rank at
least its size minus one on each surviving edge. This abstract
statement applies to arbitrary mixed ranks. Restricting to a
positive-coordinate face throws away non-surviving edges, not the
linear independence of any surviving edge's proper subsets. In
the new span the same operator has
\(\mathcal L y^U=|U|(d+1-|U|)y^U\ge0\). Distinct centered circuits
are incomparable: containment would give a nonconstant indicator
relation on the larger one. A zero-vector singleton thus cannot be
in a larger circuit. In zero ambient dimension only singleton edges
survive and the bound is immediate. No scalar lift with a common
last-coordinate total for different ranks is needed.

In M2's application use one actual pair-locked anchor \(E\), not
separate ambient spaces for different omissions. For
\(F=(E\setminus\{v\})\cup U\), represent the costs in their formal
rational span and quotient by **the span of all of \(E\)**. The
identity \(\sum_{i\in U}a_i=a_v\) centers \(U\). Any rational
relation modulo the span of \(E\), on substituting that identity
for its \(a_v\) coefficient, becomes a relation in the internally
independent \(F\). All coefficients on \(U\) were equal, so its
quotient rank is \(|U|-1\), also after extension of scalars.
Different omitted labels have different costs and hence cannot
produce the same \(U\).

Pair-locking means two omitted labels already exceed slack \(s\),
so every nonanchor support omits exactly one \(v\). It replaces
it by at least two distinct labels costing \(a_v\le s\); in
particular no second pair-locked support occurs. At most one
anchor label repeats, with multiplicity \(k\) (take \(k=1\) when
none does). Any refinement must omit a repeated anchor label.
The retained-core counts thus equal one in the donor. For *each*
smooth refinement, fix its retained core to one in the unconstrained
real optimizer's feasible set. This bounds its offer by
\(|U|^{|U|}\prod_U a_i/(s+a_v)^{|U|}\). Taking \(a=\min E\)
and normalizing the outside multiplicities by their **common**
total log mass \(D\), the centered theorem bounds their joint
load by \((D/(s+a))^2\), since \(|U|\ge2\).

Write \(J=1+\lfloor s/a\rfloor\), \(B=1+s/a\in[J,J+1)\). Then
\(D\le s-(k-1)a\); for \(1\le k<J\),
\[
 J(2B-k)-B^2\ \ge\ J-(B-J)^2\ \ge0.
\]
Equivalently \(k/J+(1-k/B)^2\le1\). At \(k=J\) outside mass is
strictly less than \(a\), so not even a single refinement fits.
The full-cost singleton slack argument is the same, using its
remaining capacity \(R-kt\) and non-singleton degrees at least two.

Fresh reproduction from `79e8dfb`: the unequal-fiber witness has
exact load \(39073/51200\), all 127,401 finite donor layers and
280 directed native products reproduced, and the sole overloaded
subfamily found in that finite census fails the required generic
lifting test. The reported particle values at .600 and an
unsuccessful directed sign at that value are not an improved true
exponent.
