# The full unrestricted static clone crossing is a true lower-strategy bound

Write \(P_\infty(c)\) for the ideal *before-half* pressure with **all**
finite canonical head ranks in its raw alphabet and the optimal integer
clone product separately on every exterior support. This is the
unrestricted model in M4 `256a382`, not a single joint donor-price
upper bound. Let \(c_{\rm clone,full}\) denote its crossing of two,
and \(\alpha_i(n)=\log(n/L_i(n))/\log\log n\). Then
\[
      \boxed{\quad\limsup_{n\to\infty}\alpha_i(n)
                         \ \le\ c_{\rm clone,full}\qquad(i=1,2).\quad}
\]
There is no matching game upper bound in this proof. In particular
it does not identify the exact minimax exponent or assert that the
static crossing is `.601`. A separate numerical corollary, already
independently audited, is both-starter `<.603` from M1 `5957122` and
M3 `13fa7b6`. In a clean replay the before-half trimer sign was
\(200301301022060/10^{14}>2\); the largest row \(3^ru\)-mean was
\(.48229042775982\) and the end-log upper bound \(-2.1540849122142\).

There are two genuinely different limiting issues. First, give
**every** positive bounded-rank menu the end/angle drifts for the
actual signed game. Second, show that positive pressure in the
literal unrestricted model is witnessed at some finite rank.
Neither follows from exchanging two limits without a uniform
estimate.

## Fractional entropy: keep the head's own proper masks

Fix \(0<c\le61/100\). One head has normalized ordered atoms \(a_i\),
residual \(u=1-\sum a_i\), rank \(r\), and
\(d\nu_c=u^{-c}\prod da_i/a_i\). Its own proper-mask price
\(\Theta(h)\) is the product of \(b_E/(1+b_E)\) for all nonempty
proper subsets \(E\) of *this* head at unit budget. For a full
word its ideal coupon product is at most \(\prod_h\Theta(h)\).
Put \(\lambda=2/5\). We prove the two all-rank integrals
\[
 \int 2^{\lambda r}u^\lambda\Theta^{1-\lambda}\,d\nu_c
   \le 1.760568300536,\qquad
 \int 3^{\lambda r}u^\lambda\Theta\,d\nu_c
   \le 1.935384351341 .
\]
The integration is over the union of **every finite rank**. The
actual comparison is with two (one obligatory half per head).

For any profitable fixed rank bound, use the compact stationary
positive-surplus word source from `7be9696` (M2's bounded-cut
argument is valid for every fixed rank). Let its after-half
surplus be \(\eta>0\), and let \(g^*\) group all exterior coupons
by the head of their minimum pivot. Add \(\lambda\) times the log
of the desired product to the word's log ideal/auxiliary likelihood
and apply Jensen. For \((2^r u/g^*)^\lambda\), a
\((1-\lambda)\)-power of the ideal coupons remains; for
\((3^r u)^\lambda\) all remain. Bound them by the own prices
above. A bounded cut compares stationary and finite-start
coupons; divide by word length and take the limit. This gives
\[
 \eta+\lambda\mathbb E\log(2^r u/g^*)\le\log(1.760568300536/2)<0,
 \quad
 \eta+\lambda\mathbb E\log(3^r u)\le\log(1.935384351341/2)<0 .
\]
Unlike the rank-two raw test, this does not discard the coupon
suppression of long heads. Consequently `13fa7b6` plays every
such bounded-rank positive pressure, with its existing genuine
old low cash and full signed resonance clearance unchanged.

## A one-dimensional bound through infinitely many internal atoms

Read one head in **ascending** order \(x_1<\cdots<x_r\), and put
\(s_i=(u+\sum_{j<i}x_j)/x_i\). Canonical first crossing in
descending order means \(0<s_1<1\) and \(1\le t=s_{i+1}\le 1+s_i\)
thereafter; the last inequality is the atom ordering. The single
step residual fraction is \(s/(1+s)\). The triangular Jacobian
(or \(dv/(1-v)=ds/(1+s)\) for \(v=s/(1+s)\)) turns
\(u^\lambda d\nu_c\) into the product of
\[
       w_p(s)\,ds=\frac1s\left(\frac{s}{1+s}\right)^p ds,\qquad
       p=1+\lambda-c.
\]
This is bounded by the \(p=79/100\) weight used in the certificate.

Only the following distinct proper masks are needed. In each
transition \(i\to i+1\) take the suffix beginning at \(i+1\).
Its extra capacity in units of the smallest retained atom is
\(t\), so the clone product is at most \(2^{\lfloor t\rfloor}\):
each extra copy contributes at most a factor two. Also take the
suffix beginning at \(i\) with \(i+1\) deleted. If \(i+2\) exists,
take two further suffixes beginning at \(i\), deleting only
\(i+2\), or deleting both \(i+1,i+2\). All masks contain a
retained atom, and their minimum or their missing indices
distinguish them. No additional charge is made for any unknown
mask; dropping its factor \(\le1\) bounds the integral upward.

Write \(s=s_i,\ d=(1+s)/t=x_{i+1}/x_i\ge1\). The respective
extra budgets of the three deletion masks, in units of \(x_i\),
are bounded by
\[
       s+d,\qquad s+(1+s)(1+1/t),\qquad s+(1+s)(1+2/t).
\]
Here \(x_{i+2}/x_i\le(1+s)(1+1/t)\) by the failed internal
crossing. Every other retained atom costs at least \(d\).
For extra budget \(E\) the clone product is consequently at most
\(\max_{v\ge0:\,dv\le E}(1+\lfloor E-dv\rfloor)2^v\), counting
extras off the smallest coordinate. A cap upper bound gives a
coupon **upper** bound. Use powers \(\gamma=3/5\) for the
base-2 integral and \(\gamma=1\) for the base-3 integral.

Let \(a\) be an upper bound for \(2^\lambda\) or \(3^\lambda\).
Starting at state \(s\), \(V(s)\) bounds the weighted mass of
at least one more atom. The final transition \(v(s)\) integrates
\(a w_p(t)\) times the suffix and first deletion coupons
(\(\gamma\)-powers). A nonfinal transition operator \(T\)
uses all four coupons. Both integrate \(1\le t\le1+s\).
Thus a majorant for \(v+TV\) covers all finite lengths, and
the required full integral is at most
\(\int_0^1 a w_p(s)(1+V(s))\,ds\).

`full-menu-cert/all_rank_drift.py` and `all_rank_drift.cpp` prove
the displayed bounds using upward integer arithmetic. With
\(f(s)=(1+s)^3\) they verify \(Tf\le.9f\) on \(s<10\) by
outward rectangles. For \(s\ge10\) discard all coupons and bound
the ratio by
\[
 a\{1/3+3/[2(1+s)]+4/(1+s)^2\}<.9
\]
from integrating \((1+t)^3/t\). Since \(v(s)\le as\) and
\(10a\le17\), \(17f\) is a global super-solution. It is kept
beyond the upper grid edge, never set to zero. The 160 downward
updates inside the grid use the minimum of two valid upper
bounds. The integrable initial singularity is handled by
directed integer powers on \(\int s^{p-1}ds\); for \(t\ge1\)
the weight decreases. For a cell with \(s\le s_+\), the
upper integration includes all cells through \(1+s_+\).
All caps and their positive coupon powers round upward;
saturation replaces the coupon by one. The eighth/other root
operations in the input builder use integer comparisons, not
floating logarithms.

```
python3 -B full-menu-cert/all_rank_drift.py
# 2 full-rank upper 1760568300536/1000000000000
# 3 full-rank upper 1935384351341/1000000000000
python3 -B full-menu-cert/all_rank_drift.py 64 20
# 2 full-rank upper 1775432318226/1000000000000
# 3 full-rank upper 1949817980656/1000000000000
```

## Recover finite-rank profitable words from the unrestricted equilibrium

Use the unrestricted equilibrium theorem and ancestor estimate in
M4
[`256a382`](https://github.com/xa8zz/erdos-harness/blob/256a382/erdos-872/order-run/m4-oracle/hour6/joint-pressure/unrestricted.md).
Put \(M=\nu_c(\text{all heads})\), \(\mu=\nu_c/M\).
It gives a stationary \(Q\) with finite entropy rate
\(\mathcal D\) versus \(\mu^{\mathbb Z}\), finite mean rank, and
integrable infinite-future parent cost \(f\ge0\), satisfying
\(\log P_\infty=\log M-\mathcal D-\mathbb E_Q f\). Assume
\(P_\infty>2\). We use good **cut positions**, not uniform
edits at every very high-rank site. A factor exponential in the
neighboring ranks is not automatically integrable from finite mean.

Here are details of the positive-mass word event. Let \(q_k\) be
the conditional density of \(X_0\) against \(\mu\) given its
preceding \(k\) heads under \(Q\). These densities form a martingale
under \(Q_{\rm past}\times\mu\), with uniformly bounded
\(\int q_k\log q_k\) by finite entropy rate. Hence they converge
in \(L^1\) to the full predictive density \(q_\infty\). Under
the actual joint law \(\log q_k\to\log q_\infty\) in probability.
Their negative tails are uniformly integrable
(\(Q(\log q_k<-t)\le e^{-t}\)); their means tend to
\(\mathcal D=\mathbb E\log q_\infty\) by monotone conditional
relative entropy and the finite chain rule. Thus convergence is
also in \(L^1(Q)\). The normalized log density of \(Q_d\) versus
\(\mu^d\) differs in \(L^1\) by \(o(1)\) from the average of
the shifts of \(\log q_\infty\). The finite ideal negative log
cost \(F_d\) is at most the sum of the \(d\) corresponding shifts
of \(f\). By the ergodic theorem, the log likelihood per site of
the raw tilted measure \(e^{-F_d}\nu_c^d\) relative to \(Q_d\)
is therefore bounded below in probability by a stationary invariant
variable of mean \(\log P_\infty\), up to \(o(1)\). Equivalently
on the \(Q\)-support one uses \(M^d e^{-F_d}/(dQ_d/d\mu^d)\);
additional raw mass is only favorable. No ergodicity or uniqueness
of \(Q\) is required. There are fixed \(\eta,p_0>0\) such that for
all sufficiently large \(d\), a \(Q\)-event of probability \(>p_0\)
has raw likelihood at least \(2^d e^{\eta d}\).

For a site \(j\) write \(s_j=r_j+r_{j+1}+r_{j+2}\) (this is
a rank sum, not the internal coordinate above). At a cut after
site \(d\), the new portion of energy at ancestor \(j\le d\)
from subsets reaching past this cut is at most
\(C2^{s_j}2^{-(d+1-j)}\), by M4's ancestor bound; the finitely
many adjacent cases use its whole-parent bound. This bound does
not depend on the ranks farther past the cut.

Choose fixed \(K\) so the following goodness conditions fail with
probability \(<p_0/2\), uniformly in \(d\): the first two ranks
are \(\le K\), and for every \(j\le d\),
\(s_j\le K+(d-j)/2\). Indeed \(\mathbb E_Qs_0<\infty\) and
stationarity give \(s_{-l}/l\to0\) almost surely by the first
Borel–Cantelli lemma; then take a quantile of the finite supremum.
One may project to the finite word, using truncated sums at its
last two sites. Intersecting with the likelihood event above
still gives raw mass \(\ge(p_0/2)2^d e^{\eta d}\).

Concatenate *any* such finite words. At a cut, an earlier site
inside one whole word satisfies \(s_j\le K+(d_{\rm cut}-j)/2\)
by goodness at its own ending cut. If its three-site rank sum
straddles a word end, its previous and next boundary ranks instead
give \(s_j\le3K+2\). Therefore all extra cross costs are at most
\(C'(K)\sum_{l\ge0}2^{-l/2}\) per cut, independent of both word
length and maximum head rank; count a coupon that spans several
cuts more than once if necessary. Choose \(d\) **after \(K\)** so
this fixed bill is much smaller than \(\eta d\).

Only now truncate this one finite-dimensional integral: each sample
has finite maximum rank, so by monotone convergence some finite
\(R\) retains more than \(2^d\exp(\eta d/2)\) of raw mass, with
room for the seam bill. Finite compact restriction and lower
rectangle approximation preserve a strict gain (rank sequences
and the boundary rank conditions are discrete). Concatenation
then proves \(P_{\le R}(c)>2\). This avoids any need for a rate
comparing M2's \(C_R\) to the rank tail. The converse implication
from a fixed \(R\) to unrestricted positivity is immediate.

Combine this positivity equivalence with the all-rank fractional
moments and `13fa7b6`. Every \(c\le.61\) with \(P_\infty(c)>2\)
has the strict both-starter game consequence. Since each raw
residual is \(\le1/2\), increasing \(c\) by \(h>0\) increases
the pressure by at least \(2^h\); and the audited `.603` sign
places the crossing below `.61`. Taking \(c\) down to that
crossing proves the claimed limsup inequality, without demanding
a strict gain at the crossing itself.
