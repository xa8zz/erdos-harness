# Bounded heads: a drift-certified higher-rank pressure is playable

Fix a maximum head size \(R<\infty\). A stationary ergodic
full-product clone witness at \(c\) is sufficient for the actual
both-starter conclusion \(L_i(n)\gg n/(\log n)^{c-\epsilon}\)
if it has positive mean log surplus **after** the mandatory halves,
and
\[
 \mathbb E\log(2^r u/g^*)<0,\qquad \mathbb E\log(3^r u)<0 .
\]
Here \(g^*\) is the ideal product at the minimum-pivot grouping.
The root shape law is absolutely continuous on its ordered interior;
we use finite compact box restrictions of its finite-word likelihood
with bounded conditional shape densities, as for the directed
Markov witnesses. A uniform row bound for \(3^r u\) below one is
more than sufficient. A directed stationary bound for the *first
incomplete head* coupon cost gives the identical stationary mean
by the nonnegative displacement sum; no new conditional-pivot
mean bound is required. For rank at most two these drifts follow
automatically from positive raw surplus at \(c\le.61\), by
`round-07-full-menu.md`. For higher ranks the present implication
does not assume this automatic property.

## Intrinsic root and actual guard frontiers

In a local residual log budget \(Y\), read the decreasing actual
prime logs \(a_1Y>\cdots>a_rY\); stop at the **first** index
\(j\) for which \(\sum_{\ell\le j}a_\ell+a_j>1\). For \(j<r\)
the internal step failed, so its atom is at most half the budget
then remaining. The final successful step exceeds half of the
remaining budget. Thus \(t=\min a_j>u=1-\sum a_j\),
\(t\ge2^{-r}\), and \(u<1/(r+1)\le1/2\). If an integer contains
this head, its remaining factors are smaller than every one of
the head atoms. Its sorted initial prefix and first successful
index are consequently the same. A strict *partial* head can
belong to many completions; retain the shared exterior job,
not a hit to any one child. All head bins are distinct on the
chosen compact subset.

A donor using several repeated bins contains an admitted complete
head only if one of its skinny corners already contains it:
select its required label in each distinct head bin. Same-bin
duplicates are never admitted head atoms. Every projection missing
a head atom, all its lower labels included, precedes its next
full-head prefix by \((t-u)Y\). Thus the shared high/low frontier,
one obligatory draft on *whole root tuples*, banded all-low
first-repeat overlays, and joint width-one shadow board apply
unchanged. In far capacity estimates replace \(Y/4\) by
\(2^{-R}Y\), and in counts of possible earlier submasks use
\(2^{\sum r_v}\). The candidate Jacobian comes from
\(s_j=Aa_j/u,\ a_r=1-u-\sum_{j<r}a_j\) at entering low sum \(A\):
\[
    \prod_{j=1}^r ds_j/s_j
     =du\,da_1\cdots da_{r-1}/(u\prod_{j=1}^r a_j)
\]
in absolute orientation. Ordering the atoms introduces no
additional \(r!\).

## Cash and all signed resonances

With \(D\) heads, \(B=\sum r_h\le RD\), still give an old low
price \(2^{-D}P_i\), not \(2^{-B}P_i\). Retaining the individual
atom power in \(Q_i\) multiplies old \(Q_i\) by \(2^{B-D}\).
The high-only price at its smallest-atom head \(h\) is
\(2^{-D}WG_{h+1:D}\) even if the single offending atom removes
many different root tuples. Thus in the same two end equations
use
\[
 H_h=\sum_{\ell=1}^{r_h}2^\ell a_{h,\ell},\qquad
 b_h=2^{r_h}u_h/g_h,\qquad
 T_D=\sum_h\frac{(2^{r_h}-1)u_h}{t_h g_h}\prod_{v>h}b_v .
\]
In \(H_h\), \(\ell=1\) is the largest atom. The factor
\((2^{r_h}-1)2^{\sum_{v>h}r_v}\) counts the first-incomplete-head
mixed masks exactly. Both \(H_h\) and \((2^{r_h}-1)/t_h\)
are bounded solely in terms of \(R\). Use the true common
positive haircut \(\xi=(1-\omega)^{RD}\), cap \(M_0/\xi\)
and last **ordinary** digit in \([b_0\xi^2,2b_0\xi^2]\).
Choose \(R[1+2(1-c)]|\log(1-\omega)|\) below the retained
per-head surplus, and \(R|\log(1-\omega)|\) below its end drift.
The terminal cost and restart estimates are then the same as
`7be9696`. Independent quantiles, the bounded-rank cut estimate,
and compact letters give uniform whole-letter contractions.

For angular clearance use genuine boxes in
\((u,a_1,\ldots,a_{r-1})\) inside the ordered root domain.
At a first differing head \(h\), let the coefficient vector
of the signed difference be \(\sigma\in\{-1,0,1\}^{r_h}\setminus0\).
If all coefficients are identical it is an entire signed head,
so exceeds the inner tail with a compact margin. Otherwise
choose \(j<r_h\) with \(\sigma_j\ne\sigma_{r_h}\). Conditional
on the boxes, all residuals and other coordinates, the head
difference has bounded density in its normalized scale, since
its slope in \(a_j\) is \(\sigma_j-\sigma_{r_h}\in\{\pm1,\pm2\}\).
There are at most \(3^R\) choices at this head and at most
\(3^{\sum_{v>h}r_v}\) smaller signed offsets. With reset ceiling
\(2\beta\), the probability of *any* tie within \(10A\) is at most
\[
 O_{R,\rm boxes}(\beta)\sum_h
              u_h\prod_{h<v<D}3^{r_v}u_v
   = O_{R,\rm boxes}(\beta)
\]
per macro by uniform \(J\)-contraction. The finitely many
within-head subset cancellations of trimers include more than
the pair's simple two-atom swap; the linear-coordinate argument
handles them all. Reject before the common shrink slab.
The \(A^*=2^r u\) remote contraction follows from \(A^*\le J\).
This verifies every rank-dependent change in the global physical
transfer, without an assertion about the full unrestricted-rank
limiting optimizer.
