# Ideal joint load on positive-atom covers; an exact noncover stress test

M2 `5fa9ccd` asks whether the full integer clone offers have unit
joint load for internally generic tied supports. The following class
is exact without any rank, genericity or asymptotic assumption.
It does not settle every internally independent hypergraph.

**Atom-cover theorem.** Each label \(i\) is a nonempty block
\(A_i\subseteq U\) of atoms carrying nonnegative costs \(a_x\), so
\(v_i=\sum_{x\in A_i}a_x\). Each supported edge \(E\) is an exact
cover: \(\{A_i:i\in E\}\) is a partition of the same \(U\).
For a donor with integer counts \(k_i\ge0\) and budget
\(\sum_i k_i v_i\le c\), let \(b_E\) be the maximum affordable
product of integer clone counts on \(E\), under the same budget.
Then
\[
             \sum_E \frac{\prod_{i\in E}k_i}{b_E}\le1 .
\]
If the donor is strictly below budget, every constructed count vector
is also strictly affordable when the model uses a strict budget.

It suffices to consider positive edges. Put
\(d_x=\sum_{i:\,x\in A_i}k_i\) and \(n_i=\min_{x\in A_i}d_x\).
An edge of positive numerator covers every atom, so \(d_x\ge1\).
On each edge,
\(\sum_{i\in E}n_i v_i\le\sum_x a_xd_x
=\sum_i k_iv_i\le c\). Thus \(b_E\ge\prod_{i\in E}n_i\).
Now process atoms in nondecreasing order of \(d_x\). For the next
uncovered \(x\), draw an incident block with probability \(k_i/d_x\);
reject this trajectory if it overlaps any previously chosen block.
For each exact cover there is one successful trajectory selecting
it. The first atom of each chosen block is a minimum-\(d_x\)
member, so its trajectory has probability
\(\prod_{i\in E}k_i/n_i\). The successful trajectories of distinct
covers are disjoint. The sum of those probabilities is at most 1.

Equivalently, for edge incidence matrix \(M\) and tied normalized
cost vector \(v/t\), this applies if that vector is a convex mixture
of binary exact transversals \(q\) with \(Mq=\mathbf1\). Each
transversal is an atom with the corresponding mixture mass. This
includes sunflower supports, since the equal-total petal costs can
be coupled by a joint distribution picking one item in each petal.
It also includes graph perfect matchings with nonnegative atom costs
on vertices and additive edge costs, and instances with integral
\(\{x\ge0:Mx=\mathbf1\}\). Do not infer the mixture merely from
positivity of a solution to \(Mv=t\mathbf1\).

A separate elementary certificate uses contrast rank \(h\) of the
supports. An \(h\)-dimensional affine space contains at most \(2^h\)
binary vectors (injectively project to \(h\) coordinates). If in
*every* support one can afford to double \(h\) chosen coordinate
counts using the donor's outside mass, \(b_E\ge2^h\prod_{i\in E}k_i\),
which also proves unit load. This is a sufficient condition only.

**A genuinely noncovered family.** For internally independent
\(u,v,w\), costs \((u,v,w,v-w,u-w)\) and supports
\((0,1),(0,2,3),(1,2,4)\) tie at \(u+v\) but no exact transversal
contains label \(w\). `triad_lp.py` tests a fixed integer donor
over *all positive real \(u,v,w\)* exactly, not just sampled integer
partitions. Normalize \(u+v+w=1\). For fixed cap upper \(B_E\),
require every coordinatewise minimal positive vector \(q\) with
\(\prod q_i>B_E\) to cost **strictly more** than the donor. After
eliminating \(w\) these are open rational half-planes. Exact polygon
clipping tests whether their common interior is nonempty. A
full-area nonempty polygon has a strict witness at its vertex
barycenter; an identically zero required inequality is explicitly
infeasible. Interior weights permit generic perturbation on every
edge since no internal linear relation is forced by the parametrization.

The search for load strictly above a given \(t\) terminates without
guessing an upper cutoff on clones. For numerators \(m_i\), at least
one ratio is \(>t/3\), so test \(b_i<3m_i/t\). If this ratio alone
does not suffice, one of the other two exceeds half the remaining
threshold, again bounding its denominator. For the last support test
just the largest denominator consistent with strict overload, or
omit its constraint entirely if the first two already reach \(t\).
All permutations are tried, and empty partial polygons are pruned.

At donor \((1,1,1,1,6)\), `python triad_lp.py 6 111/112` proves
no real cost choice exceeds **111/112** (57 final branches).
The integer costs \((50,49,42,7,8)\) give actual budget 196 and
maxima \(2,16,14\): \(1/2+1/16+6/14=111/112\).
A positive-area production of those same cap bounds is found at
target \(99/100\), so the maximum is also attained at internally
generic choices. This is not an upper for unrelated donor vectors.

`python -u triad_grid.py 15` gives `triad-up-to-15.csv`: for **all**
3,003 positive donor vectors with total multiplicity at most 15 and
all positive real costs in this noncovered family, no load exceeds
one. The search inspected 750,538 terminal denominator branches.
The 462-row batch through 11 has identical results on its rows.
Neither this finite donor certificate nor its large sampled extension
proves the all-integer conjecture.

**Checks.** `cover_check.py` compared 9,519 generated positive-atom
families and 131,109 supports; 330 instances were additionally
reoptimized with an independent integer branch-and-bound. The
earlier exact-rational screening tools `noncover.py`, `signed.py`
and `three.py` tested 162,552 graph-star/cyclic nontransversal
donors, 60,384 signed-atom cases and 4,838,596 targeted triple
donors without finding overload; that sampling is separate from
the exhaustive polygon certificates.
