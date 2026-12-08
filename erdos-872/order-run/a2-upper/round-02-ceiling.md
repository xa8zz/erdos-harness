# A2 · ceiling of the specified coupon and half-draft certificates

**Obstruction, not a game lower bound.** Even with perfect arithmetic
integration and arbitrarily deep terminal repricing, the specified
prime-only coupons cannot certify exponent \(0.542\). The specified
majority-divisor extension cannot certify \(0.63\). This does *not*
constrain other Shortener strategies, sharper structural game arguments,
different per-target costs, or the true exponent.

There is also an exact, if nonelementary, characterization of each
method's ceiling. For one canonical root let \(\mathbf a=(a_1,\ldots,a_m)\)
be its decreasing prime log-sizes, \(u=1-\sum a_i\). The unweighted law
on the rank-\(m\) region has measure \(\prod_i da_i/a_i\), where all
prefixes before the last satisfy \(a_i\le1-\sum_{j\le i}a_j\) and the
last one crosses strictly. This follows by the same Mertens rectangles
as for semiprimes; first restrict \(u>\delta\), bounding the number of
factors and each factor away from zero; then remove the tail. Total
mass is 1 by the Round 1 quotient law, and \(\mathbb E[u^{-c}]=M(c)\).

Take \(d\) independent roots with this law. At level \(j\), form the
relative prime-log multiset of the remaining terminal tag: a log-size
\(a_{\ell i}\) from level \(\ell\ge j\) is rescaled by
\(\prod_{v=j}^{\ell-1}u_v\). Let \(H_j\) be the product of the prescribed
prime coupons on all these factors of size \(<1/2\), and also the
specified majority-divisor coupons when considering that variant.
Boundaries have zero measure, and fixed-depth cutoff approximations
converge by the block lemma. Put
\[
 Z_d(c)=\mathbb E\prod_{j=1}^d u_j^{-c}H_j,\qquad
 P(c)=\lim_{d\to\infty} Z_d(c)^{1/d}=\inf_{d\ge1}Z_d(c)^{1/d}.
\]
Indeed \(Z_{d+e}\le Z_d Z_e\): appending lower levels adds coupons to
each earlier factor and removes none; the unperturbed blocks are
independent. The infimum therefore characterizes the **exact test**
“some fixed depth has full discounted moment \(<2^d\)”. Its ceiling is
the unique \(c\) with \(P(c)=2\). To see existence/uniqueness, \(P(0)\le1\),
\(P(c)\le M(c)<\infty\) for \(c<1\), and the prime-chain lower bound
below is positive and diverges as \(c\uparrow1\).
\(\log P\) is convex as a pointwise limit of the convex
\(d^{-1}\log Z_d\); \(P(c+t)\ge2^tP(c)\) since \(u\le1/2\).
For prime-only coupons one even has
\(e^{-A}Z_d Z_e\le Z_{d+e}\) for \(A=3\log(3/2)\): appending new
prime factors below a prefix of \(k\) previous levels brings total
relative log mass \(\le2^{-k}\) at that earlier level. This gives a
two-sided finite-block approximation to its pressure.

## Explicit rigorous upper endpoints

For a visible \(0<x\le1/2\), put \(s=\lfloor1/x\rfloor\ge2\).
Then \(-\log\lambda(x)=\log(1+1/s)\le A x\), since
\((s+1)\log(1+1/s)\) is decreasing. At a prime parent visible mass
is at most \(u\); at a composite parent it is at most 1. Thus the
prime-only pressure has the lower bound
\[
 P_{\rm prime}(c)\ge (8/27)(M(c)-I(c))
       +\int_0^{1/2}\frac{u^{-c}e^{-Au}}{1-u}\,du .
\]
The right side exceeds 2 at \(c=0.542\), using the cubic Taylor lower
bound for \(e^{-Au}\) and the previous exact prime-moment enclosure.

For the majority-divisor variant, restrict to paths of **only prime
roots**. At any such parent the total visible log mass is \(\le u\).
The sum of all composite costs of rank \(m\ge2\) is at most
\[
 4(m-1)!\, e_m(\mathbf x)\le 4u^m/m ,
\]
where \(e_m\) is the elementary symmetric sum. This overcounts the offers
by retaining even non-majority and unaffordable subsets, hence is safe
for a *lower* bound on surviving prices. Since \(\log(1+g)\le g\), the
total coupon product below a prime parent is at least
\((1-u)^4 e^{(4-A)u}\). The prime-only paths in the product law give
\[
 P_{\rm majority}(c)\ge\int_0^{1/2}
              u^{-c}(1-u)^3 e^{(4-A)u}\,du .
\]
This exceeds 2 at \(c=.645\) already on replacing the exponential by
its degree-ten Taylor polynomial with all positive terms.

**Three-rank improvement to \(0.63\).** Keep prime, semiprime and
rank-three paths, not just prime chains. For prime parents with \(u\le1/k\)
improve \(A\) in the last integral to \((k+1)\log(1+1/k)\). For a
semiprime parent of top factor sizes \(a,b\), no affordable subset contains
both, since \(a+b>1/2\). All remaining factors total at most \(u\).
For each top \(x\), the sum of composite costs with that single top prime
and a nonempty subset of tail factors is at most
\(4x\sum_{j\ge1}u^j=4xu/(1-u)\). Adding over the top factors gives
\(4u\). Together with pure-tail composite costs the sum is at most
\(-4\log(1-u)\). Thus the price is at least
\(\lambda(a)\lambda(b)e^{-Au}(1-u)^4\). The same reasoning for rank three
\(a\ge b\ge t>u\) has at most one extra top pair \(b,t\) (since
\(a+t>b+u\), \(a+t>1/2\)); all products using both \(b,t\) and \(j\)
extra tail factors cost in total at most
\[
 4bt\sum_{j\ge0}(j+1)u^j=4bt/(1-u)^2 .
\]
This adds a factor \(\lambda(t)\) for the third prime and an exponential
of minus this possible pair cost. The lower bounds depend on the
current root alone, so summing over all paths using these three types
multiplies their one-step lower masses. At \(c=.63\),
`python3 coupon_ceiling.py` gives rigorous contributions at least
\(1.9159134969,\ 0.0672213444,\ 0.0449336408\) respectively; their
sum is \(>2.02806848>2\). The prime integral uses positive exponential
Taylor terms with caps \(k\) on four intervals. The other ranks use
wholly valid Darboux boxes, omitting all ambiguous boxes and using even
the linear lower bound \(e^{-x}\ge1-x\) on the possible extra pair.
Exact numerical roots of the two pressures are not claimed.
