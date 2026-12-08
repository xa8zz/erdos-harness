# A2 Round 2 · coupons for divisors with a majority prime

**Claim (true minimax, interval-certified).**
\[
                       L(N)\ll N/(\log(2N))^{0.53}.
\]
Retain *all* prime coupons of the \(0.5019\) proof. Add, in the same
ascending size bands, prime pairs with cost **\(4xy\)** and all products
of one majority prime and any nonempty set of smaller primes. The
certificate below uses pairs and some triples. Its one-step multiplier
is \(<1.997013\), so the fixed-block proof already given applies.

## Finite support budget

Use the notation and order of bands from `round-02-layer-core.md`.
All primes considered here have normalized log-size at least \(\alpha\).
In a band \((l,h]\) of normalized **divisor** sizes, retain the prime
targets with cost \(1/s\), \(s=\lceil1/l\rceil-1\). Also offer squarefree
divisors \(d=p\prod_{j=1}^m p_j\) in this band, \(m\ge1\), with
\[
 x=\log_N p>h/2,\qquad y_j=\log_N p_j<l/2,\qquad
                 g_d=4x\,m!\prod_j y_j .
\]
Take band width \(<\alpha\), so \(p\) itself is smaller than the lower
edge of the divisor band. In the mesh limit these offers include any
product of size \(<1/2\) whose largest prime is greater than the product
of the others, away from the equality surfaces. In particular every
eligible distinct-prime pair gets \(4xy\).

For any Prolonger selection \(Y\le N\), let \(k\le s\) be the number of
band primes dividing it and \(R\le1-kl\) the remaining log budget of its
distinct primes. The large factors and small factors of its offered
composite divisors have disjoint roles, both disjoint from its band primes;
denote their total log masses by \(R_L,R_S\). For each fixed large \(p\),
the eligible small-prime subsets \(S\) form an antichain under inclusion:
adding another factor adds \(>\!h-l\) to the log-size. If \(R_S>0\), draw
small factors independently with probabilities \(y_j/R_S\). The events
“the first \(|S|\) draws list \(S\) in some order” are disjoint for an
antichain (also for different cardinalities). Their probabilities are
\(|S|!\prod_{j\in S} y_j/R_S^{|S|}\). Since every \(S\) is nonempty
and \(R_S\le1\), the sum of \(|S|!\prod_{j\in S}y_j\) is at most \(R_S\).
Summing over the large \(p\), the composite cost is at most
\(4R_LR_S\le R^2\). If \(k=s\), the unused budget is strictly below
\(l\) (band primes have size *strictly* \(>l\)), so no composite target
can divide \(Y\). For \(0\le k<s\), \(l\ge1/(s+1)\) gives
\((1-kl)^2\le1-k/s\). Thus the total cost of all targets dividing one
selection is \(\le1\), including the full original prime coupons.

For regular terminal tags there is at most one offered divisor \(d\) in
each band. Price its provisional survival by \(1/(1+g_d)\), retaining
all later-band coupons as weights. A Prolonger **multiple** of \(d\)
increases its group's price by \(g_d\) times the current price; the
proved unit budget makes greedy maximum incidence safe. A Prolonger
**divisor** of \(d\) kills that group outright, not a harmful preemption.
Shortener's own composite selections have size \(<\sqrt N\) and stay
outside the top cones. The preceding-band prehit estimate still holds:
all offered targets are \(\alpha\)-rough, so their number up to \(N^l\)
is \(O_\alpha(N^l/\log N+1)\) by the rough-number upper sieve. A single
\(Y\) has only \(O_\alpha(1)\) distinct products of its macroscopic factors.
Each target's price incidence is \(O(CN/N^l)\).

The new negligible irregularity is two **different subsets** of a finite
list of macroscopic prime factors with nearly equal log sums (including
a majority tie). For fixed \(\alpha\), each list length is \(\le1/\alpha\).
Cancel the common factors. The reciprocal-prime product measure of the
remaining tuples converges on \([\alpha,1]^j\) to the absolutely continuous
\(\prod_i dx_i/x_i\) by iterated Mertens. The distinct-sum equality is
a nontrivial hyperplane, of measure zero. The same argument discards
subsets with total size in the vanishing band \((\beta,1/2]\), using
the affine hyperplane \(\sum_{i\in S}x_i=1/2\). The raw density with a tie
within the mesh thus tends to zero as the mesh tends to zero, uniformly
in the required limsup in \(N\). Hölder and the block lemma handle its
normalized price. This is only used for terminal tags, **not** to exclude
any adversarial \(Y\); the finite budget holds even at coinciding log-sizes.

## Three-prime prefix integration

For \(f_c(t)\) the limiting \(c\)-weighted mass of boundary roots with
largest log-prime \(\le t\), \(f_c(1)=M(c)\), \(f_c(1/2)=M(c)-I(c)\).
For \(1/2<t<1\) the density is \(1/[t(1-t)^c]\). For \(0<t<1/2\),
\[
 f_c'(t)=\frac{f_c(t/(1-t))}{t(1-t)^c}. \tag{1}
\]
Indeed, peel off the largest prime \(p\) with log-size \(t\). It did not
cross the boundary by itself; on \(\lfloor N/p\rfloor\) the remaining
factor is exactly a canonical root with largest prime \(\le p\). This
is the earlier largest-prefix bijection with the order cutoff kept,
instead of restricting to a special interval where the cutoff is inert.
Prime repetitions are negligible off a small-quotient tail. Successive
intervals \([1/(j+1),1/j]\), starting at \(1/2\), give (1) and convergence
of the capped masses by induction (Mertens in rectangles and continuity
on the preceding intervals). Finite cap grid lower bounds in the script
use (1) backwards, lower/upper enclosing the positive integrand by its
factor extrema; where its arguments no longer access already computed
grid points, use the lower bound zero.

Consider a descending prefix of three distinct primes of normalized
sizes \(a\ge b\ge t\), first two crossings failed. Write \(R=1-a-b-t\).
If \(0<R<t\), this is a rank-three root, with discounted measure
\(R^{-c}\,da\,db\,dt/(abt)\). If \(R\ge t\), this is a prefix of a
root of rank at least four; the remaining root at the scale with log-size
\(R\) must have largest prime at most \(t/R\). Its total measure is
\(R^{-c}f_c(t/R)\,da\,db\,dt/(abt)\). These formulas concern the
top root only; no conditional independence of the descendants is assumed.

Subtract only provable **positive** savings from the old \(0.5019\)
majorant \(h_{\rm old}\). In a prefix cell, retain all three prime
coupons. Give unknown remaining factors total mass \(R\) (the missing
leaf mass \(z\) is addressed below), and cap \(T=R\) if the third prime
crossed, or \(T=t\) otherwise. The remaining prime-coupon product is
at most \(1/(1+R)\), and also at most
\(\exp[-j\log(1+1/j)R]\) when every remaining prime size is \(\le1/j\).
The following independent target groups supply further factors:

* A known eligible pair \(x,y\): \((1+4xy)^{-1}\). For known \(x\)
  with \(x+T<1/2\), all pairs with a remaining factor are eligible;
  their product costs at most \((1+4xR)^{-1}\).
* In a failed third prefix \(T=t\le1/4\). All pairs among the remaining
  primes are eligible; \(\sum_{i<j}4x_ix_j\ge2R(R-T)\). Because an
  individual \(4x_ix_j\le1/4\), their coupon product is
  \(\le\exp[-1.78R(R-T)]\) by \(\log(1+x)\ge0.89x\) on this range.
* A known eligible triple with majority \(x>y+v\) contributes
  \((1+8xyv)^{-1}\). A known \(x,y\) with \(x>y+T,\ x+y+T<1/2\) gives
  \((1+8xyR)^{-1}\) from triples with one remaining factor. A known
  \(x>2T,\ x+2T<1/2\) gives
  \(\exp[-3.8xR(R-T)_+]\) from triples with two remaining factors:
  each cost is \(\le8(1/6)^3<0.04\), so its log-price saving is at
  least \(0.95\) times its cost.

All those sets of targets are disjoint; unsummed targets may be ignored.
Call the product \(h_{\rm new}\). With only \(R-z\) of the remaining
mass present on a finite path, every factor above worsens by at most
\(\exp(O(z))/(1-z)\) **in total**: there are only three known factors,
the exponents are fixed bounded polynomials on \([0,1]\), and the
reciprocal denominators are bounded below by 1. For \(k\) remaining
levels, \(z\le2^{-k}+o(1)\) off negligible tails. Hence, as before, the
finite-depth losses have bounded product independent of depth.

`pair_coupon_certificate.py` integrates a lower bound for
\((h_{\rm old}-h_{\rm new})_+\) on disjoint, wholly valid prefix boxes,
ignoring other boxes and all rank-two gains. Every box uses the smallest
possible old price, largest possible new price, and smallest possible
weighted volume, with directed integer rounding. The printed lower
savings are subtracted from the **upper** enclosure of the old multiplier.
At \(c=.53\), grid 360, the cutoff-table grid 3000:

| quantity | certified bound |
|---|---:|
| old multiplier | \(\le2.168108786\) |
| extra savings, rank three | \(\ge0.0255588707894\) |
| extra savings, rank four and above | \(\ge0.1455379186528\) |
| new multiplier | \(\le1.997011997<2\) |

Therefore the same finite-block minimax induction proves the claim.
The test `divisor_coupon_audit.py` separately enumerated 10,197 exact
opponent-support/band budgets (including repeated prime log-sizes);
`python3 pair_coupon_certificate.py .53 --grid 360` reproduces the
certificate. Neither the numerical optimum nor a game lower bound is
inferred from these calculations.
