# Near-optimal thinnings cannot create many long bad forward intervals

Fix the \(A>2,\lambda=2/5\) and endpoint/bulk certificate from
`forward-sums.md`. Denote the *after*-half bounds there by
\(e<1.859,\ b<.784\). Take a small \(\zeta>0\) with
\(s=-\log b-\lambda\zeta>0\).
For an interval of \(j\) successive roots starting at \(i+1\) write
\[
 V_{i,j}=A^{r_{i+j}}\prod_{k=i+1}^{i+j-1} A^{r_k}u_k .
\]
We may replace the bulk \(u_k\) by \(u_k^{.99}\) if desired.
For every fixed \(\delta>0\), take the rank cap \(K\) large enough at
the full crossing, and then choose a fixed integer \(\ell\) sufficiently
large. Under the full finite-word \(\pi_{K,D}\), the event of more
than \(\delta D\) starting sites with *some* \(j\ge\ell\) and
\(V_{i,j}\ge e^{-\zeta j}\) has probability \(e^{-\Omega_\delta(D)}\).
It tends to zero under every \(q_D\) with
\(D(q_D\Vert\pi_{K,D})=o(D)\).

Indeed, the union of witnessing intervals covers at least the
bad starting sites. Choose a longest interval, delete all touching
it, and repeat. The deleted intervals are contained in its triple
(or a grid-end enlargement of size at most two), so the disjoint
chosen intervals have total length at least \(\delta D/4\) for
large \(\ell,D\). Each bad interval costs the factor
\((e/b)\exp(-sj)\): tilt it by \(V_{i,j}^{\lambda}\), keep its
endpoint and bulk own masks and its compulsory halves. Between
these intervals retain the entire true partition of each gap:
for a complete older prefix, every old factor is compulsory and
all normalized later-gap masks inject into the original coupon
list. These gap masks and the interval own masks are disjoint.
At the full after-half crossing the unrestricted \(Z_g^{1/g}\to1\),
so for every \(\varepsilon>0\), \(Z_{K,g}\le
Z_g\le C_\varepsilon e^{\varepsilon g}\). With
\(m\le D/\ell\) chosen intervals the gap and endpoint constants
cost at most \(C_\varepsilon^{m+1}(e/b)^m e^{\varepsilon D}\).
There are at most \(\exp[(o_\ell(1)+o_D(1))D]\) endpoint lists
(choose their \(2m\) endpoints with repetitions at adjacent
boundaries, or use stars and bars). The denominator
\(Z_{K,D}\ge e^{-\varepsilon D}\) follows from arity approximation
and submultiplicativity for every sufficiently large \(K\). Choose
\(2\varepsilon<s\delta/8\), then \(\ell\) large. Binary entropy,
\(q(E)\log(1/\pi(E))\le D(q\Vert\pi)+\log2\), transfers the result.

Outside this small exceptional set of sites the entire remainder
\(\sum_{j\ge\ell}V_{i,j}\le\sum_{j\ge\ell}e^{-\zeta j}\). This
complements the true record-length quantile for the *finite first*
\(\ell\) terms at eligible marked sites. The finite terms are a
cylinder for `hour9/fork/forward-retention.md`. On the exact
marked \(d\mid E\) event at a bounded-slack prefix, the true
pre-to-post inflation is bounded by a finite constant depending on
the chosen \(r\) and reset, **not** on \(K\): current E-only
coupons are finite, the small-past and proper-marked crossing
estimates are uniform over the future, and a complete high prefix
with a nonempty tail is already post-band. There is only one
exact \(d\mid E\) event per occurrence, not \(\binom {K\ell}{r}\)
possible marks. Therefore \(\delta\) can be chosen below the
fixed positive target density and its marked inflation constant
*before* choosing \(K\). For almost all such financed sites the
good first-\(\ell\) nominal marked tail retains a bounded full
forward sum after thinning. This conclusion concerns nominal
predictive cash; no real mixed response is supplied by entropy.

**Backward endpoint for ancestor holes.** `moments.py` additionally
certifies \(2375806003802/10^{12}\) before half for
\((B^r u^{.99})^\lambda\) at \(B=(44/25)^{5/2}>4\). The first and
last global supersolution multipliers both become 18 rather than
17: \(10(44/25)<18\), while the original \(Tf\le.9f\) checks
remain unchanged. Put this finite endpoint on the *first* head
of a bad interval and use the contracting \(A\)-bulk on the rest.
The identical disjoint-interval argument controls all but
\(\delta D\) **end** positions with a bad long backward tail.
To bound the short \(\ell\) previous ranks, use the uniform finite
mean rank under near-optimal trial words: relative entropy to the
raw product is \(O(D)\), and the raw tilted root has an exponential
rank moment. By summing over positions and choosing a large fixed
rank ceiling only on these \(\ell\) neighbors, their excess occurs
on an arbitrarily small mean fraction of sites. The remaining finite
sum is uniformly bounded there. This yields a good complete-prefix
quantile for the buffered physical ancestor-hole sum
\(\sum_h4^{r_h}u_h\prod_{h<j}2^{r_j}u_j\), even with a polynomial
in the active number of axes. The quantile tolerance may be chosen
relative to the deterministic record density, **before** the rare
incoming reset is defined. It is not a promise about every fixed
earlier actual \(\alpha\).
