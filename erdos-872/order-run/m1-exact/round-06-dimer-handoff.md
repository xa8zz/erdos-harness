# Rank-two canonical roots in the one-pivot block interface

This note supplies the chronology and path-regularization changes
for using the [directed gap-four .61 witness](round-06-single-dimer-sign.md)
in the existing root/packet engine. A static sign alone is not
a minimax theorem. In particular one must still use the signed
pending-near completion ledger, not multiply uncoordinated label
sets or add a second mandatory turn for a dimer.

## Partial and complete roots on the actual board

At a local residual log budget \(X\), a prime \(p\) is a root if
\(\log p>X/2\). Otherwise two distinct sorted primes \(p>q\)
form a rank-two root iff \(\log p\le X/2\) and
\(\log p+2\log q>X\). In normalized logs this is M2's
\(a\ge b>u=1-a-b\). Every dimer atom has log at least \(X/4\):
combine \(b\ge1/2-u\) and \(b>u\). Boundary equalities and
same-fine-bin dimer atoms can be excluded from a finite positive
word menu. The two chosen atoms do **not** need to individually
exceed half the local budget.

**Uniqueness.** No feasible integer can contain two distinct
complete roots. If it contained \(R\), all its other prime factors
would be smaller than every member of \(R\), since their combined
remaining log budget is strictly less than the minimum member.
Thus any complete root must be its largest one or two factors;
the first square-root test determines which. This covers two
dimers sharing an atom, as well as the mixed prime/dimer case.
Consequently a full-root attack names at most one unfinished
child. A *partial* dimer atom can hurt many full-root pairs and
is not entitled to that single-child reasoning.

At the parent process all exterior skinny/mixed/packet supports
that omit at least one head atom of an admissible target. The same
actual support can omit a whole prime in one profile or one dimer
atom in another. Its physical operation is the same: the recursive
node is obtained by peeling all admitted complete larger roots
present; the one-pivot near/far classifier uses the remaining
budget and its actual minimum bin. A pure donor outside a complete
admitted root cannot accidentally consume one: a one-pivot
carrier containing such a dimer in two **different** bins has a
skinny corner already containing the whole pair. That corner
cannot have an exterior supporting completion. A pair of distinct
pivot labels *in the same bin* may itself satisfy the numerical
root inequality but is not an admitted dimer; its generator is
still handled as a packet/line threat, not misrouted as a virgin
root. A mixed request repeats only a low pivot and has skinny
highs. Old proper-support blacklists and actual packet guard
containment carry over for the same reason.

**Do not finish all exterior work globally before opening all roots.**
Some dimer-exterior jobs can have log cost \(.75X\) while a pure
root can cost only \(.51X\). Instead use separated readiness. For
a particular root \(R\), every necessary exterior skinny or mixed
projection of a supporting original completion has product at most
\(e^X/\min R\), while the root product is \(e^X/e^{uX}\).
The log-cost gap is \(\min_{p\in R}\log p-uX\). Retain trajectories
with this gap strictly positive on the compact basic word boxes.
Resolve a full-root **microtype** (one bin or two ordered distinct
bins) after all its necessary earlier-cost projection queues are
complete. At that point sort/adjacently pair its nonnegative
signed child values over **root tuples**, not over the labels of
each coordinate independently. One winner per pair gives the
usual weighted half up to a maximum per microtype. A hit to an
already opened root runs its local child; a hit to a virgin active
root advances its mate/appropriate root draft. Distinct complete
roots cannot damage each other's descendants. A partial-root
hit that could damage an already open child has its own earlier
exterior support settled (or its skinny hole already paid).

Use the same logical-product frontier for packet jobs as in the
affine proof: they have \(O_{\tau,R,C}(1)\) actual positions per
skinny label at a fixed cutoff. Inactive complete-root hits
remove their one row; the assigned free turn consumes a distinct
unfinished item of lower logical cost. When a root's prereqs
are ready, high halves can run across separate active microtypes;
there is no need to charge an inactive hit to a completed sibling's
potentially huge work. If the attack named another complete root
it could not simultaneously require an urgent actual reply
inside that sibling. Proper-coatom gaps, and the higher-level
subset-order gaps below, justify the same \(o(N/\log N)\) raw
prehit estimates as the canonical weighted frontier. For a fixed
microtype of product \(P\), even a removed whole root has at
most \(e^X/P\) raw completions. Two-root microtypes have only
polylogarithmically many bin pairs. Before comparing signed
values of different tuples of a microtype, its needed exterior
queues must already be closed.

## Rank-aware end book

Let \(D\) now count **canonical roots** in a macro, with ranks
\(r_h\in\{1,2\}\), total number of new individual atoms
\(B=\sum_h r_h\), normalized residual products \(R_h\), and
\(g_h\) the near/far price attributable to pivots in the \(h\)-th
root. The full head gets **one** half; the proper singleton
submasks of a dimer get their actual exterior coupons. For each
atom, born into the near filter at the first node \(Y/z\le C\),
no previous near pure predicate could refer to it: a smaller
minimum pivot would require an even smaller residual. The bounded
set of pending recent roots has at most twice as many pending
atoms. The signed prebook still acts on actual survivors; it is
not a fiberwise upper cap of the product of two adaptive wins.

There are at most
\((2^{r_h}-1)\prod_{v>h}2^{r_v}\) exterior high masks with first
incomplete root \(h\). At least \(t_h X R_{h-1}\) of budget is
released, \(t_h\) the smallest normalized atom of this root
(\(t_h\ge1/4\)). Put \(z=E/(WA)\) as in the triangular book.
Replacing the pure combinatorial counts gives the mixed relative
upper price of the form
\[
 O(1)z\sum_h
  \frac{(2^{r_h}-1)u_h}{t_h g_h}
     \prod_{v>h}\frac{2^{r_v}u_v}{g_v}.
\]
The low index \(Q_i=2^{a-i+1}P_i\) still counts individual
atoms, since low supports are their subsets. Old \(P_i\)'s divide
by \(2^D\) (one obligatory weighted draft per root), so the old
\(Q_i\)'s multiply by \(2^{B-D}\), a factor two per dimer,
**not** by one. For a high-only ban whose smallest atom is in
root \(h\), use \(2^{-D}W G_{h+1:D}\) per affected complete
target, allowing a one-atom ban to remove every applicable
two-atom row. The new \(E'\) numerator divided by \(2^{-D}W X G\)
is at most
\[
 z\prod_h\frac{2^{r_h}u_h}{g_h}
 +\sum_h\frac{H_h}{g_h}
                \prod_{v<h}\frac{2^{r_v}u_v}{g_v},\qquad
 H_h=\begin{cases}2a_h&(\text{prime}),\\
                    2a_h+4b_h&(\text{dimer}).
       \end{cases}
\]
Indeed the powers are \(2^{1+\#\text{larger individual atoms}}\).
Here \(H_h\le3\). Allow the corresponding bounded near-book
weights/errors from the pending-window ledger. The two end
multipliers are thus \(2^{r_h}u_h/g_h\), not \(2u_h/g_h\).
The separate packet cap term uses \(2^{r_h}\sqrt{u_h}\).

## Making all the signed high-product gaps real

A genuine new obstruction is that \(a-b\) need not exceed the
entire tail: one mask selecting \(a\) and another selecting \(b\)
can nearly tie after smaller signed atoms are added. A pure
superincreasing subset-gap proof would be false. The directed
Markov witness gives \(\sup_s\mathbb E_s[3^{r}u]<.460\), as
well as both end and packet drifts.

First regularize on a fixed, arbitrarily long but finite baseline
word. Its finite single-pivot likelihood has positive log surplus
with high probability, as the stationary finite-state proposal is
ergodic and its all-rank parent cost is integrable by the positive
resolvent. Simultaneously restrict both endpoint sums of
\(\prod 2^{r}u\) and \(\prod 2^{r}u/g\) to large fixed quantiles,
and the whole-word products of \(3^{r}u,\ 2^{r}\sqrt u,\ 2^{r}u/g\)
to values exponentially small in word length. Finite-start
coupons cost no more than stationary ones. These events have
probability bounded away from zero by the verified moments and
ergodic drifts. Replace the resulting weighted word region by
a finite union of compact rectangular **word boxes** retaining
its strict exponential margin. One can integrate coordinates
\((u,\lambda)\), where \(\lambda\) is the relative position of
\(a\) in its interval; discard jump surfaces and endpoint strips,
including \(b-u=0\) and \(a=b\). A mixture of uniform product
laws on those boxes, weighted by within-box lower likelihoods,
keeps positive surplus. In particular, conditional on the box,
all residuals and the other shape coordinates, a particular
dimer split has a bounded density in \(a\), with a finite
constant independent of later concatenation length.

Concatenate iid baseline boxes and insert four fixed-range
ordinary separator digits between them. This preserves at least
four intervening prime roots. To verify the seam price, the sum
of negative log charges for masks first omitting root \(j\) and
last meeting root \(i>j\) is
\(\ll\prod_{j\le v<i}(2^{r_v}u_v)\): the missing head mass is
at least \(1/4\) at the first omission, the final head contributes
at most three choices, and the intervening head subsets give
their \(2^{r_v}\) multiplicities. Thus spans crossing adjacent
word ends total \(O(1)\) by the quantile bounds on prefix and
suffix product sums; spans crossing further words have extra
whole-word geometric contraction. The separator masses also cost
only a fixed amount. Take the baseline word length after these
constants. All whole-word contractions can consequently be made
uniform for the resulting finite word alphabet. Choosing the
block length and then the exterior physical capacity cutoff gives
uniformly vanishing remote dyadic loss: inside one baseline
word the number of masks is finite, across complete words the
sum of the \(\prod 2^{r_v}u_v\) tails decays geometrically. One
can likewise make all remote packet losses small by the fixed
affine \(C_2,R_{\rm sep}\) choices. The auxiliary \(3^r u\)
sum is uniformly bounded in this concatenated family.

For an outer macro take many such words, with one final small
prime digit \(v\in[\beta,2\beta]\). Put \(A/X=R_n v\).
Conditional on the baseline word boxes, residuals, other splits
and this last digit, two different high subset sums that first
differ at root \(j\) have a large gap unless the difference is an
**\(a_j\) versus \(b_j\) swap**. Indeed in all other cases a
noncancelling head difference has size at least the smaller member,
and the absolute sum of smaller differing terms is at most the
full residual. The compact \(t_j-u_j\) margin dominates the final
low residual with a sufficiently small \(\beta\). For a swap,
the head difference \(2a_j-(1-u_j)\) has bounded conditional
density in its local scale. There are at most
\(3^{\sum_{h>j}r_h}\) possible signed tail offsets (including
the final prime costs at most another factor three). The union
of intervals of width \(O(A)\) for all such ties therefore has
conditional probability at most
\[
 O_{\rm boxes}(\beta)\,
              u_j\prod_{v>j}^{n}(3^{r_v}u_v).
\]
The constants include the compact split-density bound and the
chosen safety factor, e.g. reject every gap below \(10A\). Sum
over \(j\) using uniform geometric contraction of complete
baseline words. This is \(O_{\rm boxes}(\beta)\) **per entire
macro**, not \(O(3^D\beta)\). Remove these bad paths from a
fixed-high-probability set *before* the fixed-width residual-slab
pigeonhole. Pick \(\beta\) after the baseline boxes and before
the long final macro length. The resulting common high/low
separator, signed product gaps, verified two-end bounds and
likelihood surplus persist at the cost of a fixed probability
and the polynomial slab division, as in the pure Gibbs sewing.

`dimer_root_checks.py` checks complete-root uniqueness, every
missing-root divisor's gap, and the skinny-corner implication for
same-bin expanded donors on finite actual integer boards. These
checks do not themselves prove the full weighted recursive game.
