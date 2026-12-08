# A genuine joint static budget has a strictly lower critical point

There is a strict, nonnumerical gap between **one genuine joint
donor budget** and granting every support the price of its own
optimal integer clone box. The gap persists for **unbounded
canonical root arity**. It does not apply to a relaxation granting
separate phases for each support type, or to an adaptive game
strategy. In particular it does not locate the minimax exponent.

## Precise model

A root \(h=(a_1\ge\cdots\ge a_r>0)\) has residual
\(u=1-\sum a_i\); all prefixes before the last satisfy
\(a_i\le1-\sum_{\ell\le i}a_\ell\), and \(a_r>u>0\). Write
\(\nu_c(dh)=u^{-c}\prod da_i/a_i\) on the disjoint ordered root
domains. Its mass \(M(c)\) is finite for \(0\le c<1\), by the full
root-moment theorem in `a2-upper/round-01-exponent.md`. The
probability reference is \(\mu=\nu_c/M(c)\).

Write \(W_d^\star=\exp(-F_d)\) for the product over all parents in
a depth-\(d\) word and all nonempty exterior subsets of the remaining
tag, applying the ideal survival \(1/(1+1/b_E)\) at each. In each
parent's own capacity units \(b_E\) is its integer clone optimum,
and exterior means the subset does not contain the complete current
head. The root halves are not included in either pressure. The raw
word measure is \(\nu_c^{\otimes d}\).

A normalized static rule gives a common nonnegative price
\(\gamma(E)\) to each multiset of local normalized costs, independent
of other atoms of its target. It must pass **one simultaneous donor
budget on every eligible tied layer** (for the full-dimensional
marks below it is enough to impose it for generic layer data).
In particular \(\gamma(E)\le1/b_E\), by a donor with just that
type. Replace the ideal survivals by \(1/(1+\gamma(E))\).
The result below is uniform even over different such normalized
rules at different levels of a fixed word length; for the
unrestricted theorem no dependence on the other sampled roots
is assumed. The fixed-arity proof permits more external context.

Write \(P^\star(c)\) for the limiting \(d\)-th root of the ideal
partition sum. The limit exists by submultiplicativity (appending
levels only adds exterior coupons). For every \(0\le c<1\) there is
\(\delta(c)>0\) such that
\[
 \liminf_{d\to\infty}\frac1d\log Z_d^\gamma(c)
       \ \ge\ \log P^\star(c)+\delta(c).
\]
The same lower bound holds for the infimum over all such rule lists
at each \(d\).

## The ideal equilibrium

The rank \(r\) has an exponential moment under \(\mu\). Split
rank \(m\) at \(u=e^{-Am}\) for a small \(A>0\). On the larger-\(u\)
part all ordered \(a_i\) are at least \(e^{-Am}\); its \(\nu_c\)-mass
is at most \(e^{cAm}(Am)^m/m!\). On the other part it is at most
\(e^{-(c'-c)Am}M(c')\) for \(c<c'<1\). Both decay exponentially
for a suitable \(A\). Also \(-\log u\) has an exponential moment.

For a two-sided stationary law \(Q\) write \(\mathcal D(Q)\) for
its relative entropy rate against the i.i.d. \(\mu\) law. Write
\(f_L\) for the negative ideal log survival from just parent 0
using the next \(L\) heads including itself, and \(f=\sup_L f_L\).
These are nonnegative. On each finite product of root domains
\(f_L\) is lower semicontinuous: feasibility of an integer clone
count uses a non-strict budget inequality, so its maximum is upper
semicontinuous. Only finitely many counts can occur locally.
Using strict budget instead does not change the partition law:
each finite threshold is a null hyperplane in the atom coordinates,
and the transformation from successive normalized profiles is
triangular and nonsingular.

There is a stationary probability \(Q\) attaining
\[
 \log P^\star(c)=\log M(c)-\mathcal D(Q)-\mathbb E_Q f. \tag{1}
\]
Here are details to avoid any uniqueness or Gibbs-mixing assumption.
For any stationary law the finite entropy inequality gives the
lower bound in (1), since \(D(Q_d\Vert\mu^d)\le d\mathcal D(Q)\)
and \(F_d\le\sum_{i=1}^d f\circ T^i\). Conversely take the exact
length-\(d\) tilted law \(p_d\propto e^{-F_d}\mu^d\). Its relative
entropy plus \(\mathbb E_{p_d} F_d\), divided by \(d\), is exactly
the difference between \(\log M(c)\) and the log pressure at depth
\(d\); it is bounded (restricting to ordinary prime roots with
small residual yields a positive per-letter lower bound by the
bounded-arity cut estimate). Concatenate independent \(p_d\) blocks
and randomize the origin uniformly in one block. This gives a
stationary law \(Q^{(d)}\) with relative entropy rate at most
\(D(p_d\Vert\mu^d)/d\): an interval intersects at most two extra
blocks, then use entropy convexity over the offset. Bounded one-site
entropy gives tight marginals and hence a locally weak stationary
subsequence. Its limit \(Q\) obeys entropy-rate lower
semicontinuity, since the rate is the supremum over finite marginal
entropies divided by their lengths (superadditivity against a
product reference). For fixed \(L,T\),
\[
 \mathbb E_{Q^{(d)}}(f_L\wedge T)
 \le d^{-1}\mathbb E_{p_d}F_d+LT/d.
\]
Use lower semicontinuity and then increase \(L,T\); adding the two
nonnegative lower bounds gives the upper bound in (1).
In particular \(Q_0\ll\mu\), \(\mathbb E_Q r<\infty\), and
\(\mathbb E_Q(-\log u)<\infty\), by one-site entropy and the
exponential moments.

## Finite energy on a positive density of good sites

For an ancestor \(j=i-n\), reserve the first three heads and put
\(s_j=r_j+r_{j+1}+r_{j+2}\), truncating if the word ends. A proper
subset of the ancestor's head misses an atom costing more than
\(u_j\). Even after buying one copy of every selected atom this much
slack remains. The first three heads have at most \(2^{s_j}\) masks.
All atoms *after* these three, measured in units of \(u_j\), have
total mass at most \(1/4\) by two further halvings. For \(k\) of
these atoms with normalized sizes \(y_\ell\), give each one plus
\(\lfloor1/(ky_\ell)\rfloor\) copies. The inverse feasible product
is at most \(k^k\prod_{\ell} y_\ell\). Thus the entire log cost
at this parent is at most
\[
 2^{s_j}\left(\log 2+\sum_{k\ge1}k^k4^{-k}/k!\right).
\]

For \(n\ge3\), mark an atom in site \(i\) or later. The total mass
of these marked atoms is at most \(2^{-(n-1)}\) in units of \(u_j\).
The elementary symmetric sum on the other \(k-1\) atoms is at most
\(4^{-(k-1)}/(k-1)!\). Since \(e/4<1\), both the series above and
\(\sum_{k\ge1}k^k4^{-(k-1)}/(k-1)!\) converge. Hence the portion
of energy at \(j\) that can change upon editing \(i\) is at most
\[
                   C 2^{s_j} 2^{-(i-j)}\qquad(j\le i)
\]
for an absolute \(C\) (use the full parent bound when \(n<3\)).
Earlier-only subsets are unchanged. Later parents use their own
normalized coordinates, unchanged even when the changed residual
rescales every later atom seen from an earlier parent.

Fix \(0<\epsilon<1\). Call \(i\) good if
\(s_j\le K+\epsilon(i-j)\) for every \(j\le i\). Stationarity and
\(\mathbb E_Q r<\infty\) imply \(r_{-n}=o(n)\) almost surely by the
first Borel–Cantelli lemma, so some deterministic finite \(K\)
gives positive probability of goodness. Arbitrary other edits by
roots of rank at most \(K_B\) increase \(s_j\) by at most \(3K_B\).
The geometric series over \(j\le i\) proves that changing a good
site to rank at most \(K_B\) changes **any finite-word ideal energy
by at most \(L_0(K,K_B)\)**, also after arbitrary such other edits.

## The entropy cost of a missing set

In fact \(\mu\ll Q_0\). If not, choose \(B\) with \(\mu(B)>0\),
\(Q_0(B)=0\), restricting to bounded rank \(K_B\).
In a length-\(d\) sample \(X\) from the stationary \(Q\), using
its full surrounding sequence only to find good sites, mark each
good site independently with probability \(t\), and replace it by
an independent \(\mu(\cdot\mid B)\) sample to obtain \(Y\). The mask
\(I\) is identifiable as the positions of \(Y\) in \(B\), since
none of the originals are in \(B\), almost surely.

Put \(p=Q(0\text{ good})>0\), and let \(H(t)\) be binary entropy.
Conditional on each mask, discard the original marked coordinates
(relative entropy cannot increase), then include independent
\(\mu(\cdot\mid B)\) coordinates. The mask is identifiable, so the
entropy of mixing subtracts exactly \(H(I)\). The chain rule gives
\[
 D(Y\Vert\mu^d)
 \le D(X\Vert\mu^d)-H(I\mid X_{1:d})+
                                   \mathbb E|I|\log(1/\mu(B))
 \le D(X\Vert\mu^d)-dpH(t)+dpt\log(1/\mu(B)).
\]
The last conditional entropy is at least that given the entire
original sequence. The good-site estimate gives
\(\mathbb E F_d(Y)\le\mathbb E F_d(X)+L_0dpt\).
Since the log ideal partition sum dominates the free energy of
**any** length-\(d\) trial law, (1) would gain at least
\(p[H(t)-t(L_0+\log(1/\mu(B)))]\) in the limit. This is strictly
positive for sufficiently small \(t\), impossible. Thus the two
one-root measures are equivalent; uniform Gibbs comparison on all
exterior histories, which is false, was not used.

## The strict gap

The rank-49 Hamming patch in `fixed-arity.md` supplies a measurable
one-root marked log gain \(0\le g_\gamma\le\log 2\):
the difference between ideal and actual negative log cost on a
rank-48 exterior subset formed by omitting the largest atom.
Take zero off the patch. Against \(\mu\) it has integral at least
\(a(c)>0\) **uniformly over admissible joint rules**. This uses a
full-dimensional change of variables, not a positive mass claim
on one set of exactly tied costs. Since \(\mu\ll Q_0\), the same
family has \(\mathbb E_{Q_0}g_\gamma\ge\delta(c)>0\) uniformly:
each set \(\{g_\gamma>a(c)/2\}\) has \(\mu\)-mass bounded below,
so its \(Q_0\)-mass is bounded below by absolute continuity.

Use the single trial law \(Q_d\) in the finite entropy inequality.
Every price discrepancy off the marked slot helps too. Each one-site
gain has \(Q_0\)-expectation at least \(\delta(c)\), so (1) proves
the displayed pressure gap, without a rank cutoff.

Finally let \(c_*\) satisfy \(P^\star(c_*)=2\). This is the ideal
full-clone crossing, not the pure crossing. The same \(Q\) at \(c_*\)
can be used as trial law at \(c'=c_*-h\): the change in log raw
weight per site is precisely \(-h\mathbb E_Q(-\log u)\). Choose
\(h>0\) small compared with
\(\delta(c_*)/\mathbb E_Q(-\log u)\). Every such joint static price
system then still has normalized pressure strictly above one
**below** \(c_*\), uniform over the rules. This critical-point
separation has no numerical size here; it is not an improvement on
either certified endpoint of the true game interval.
