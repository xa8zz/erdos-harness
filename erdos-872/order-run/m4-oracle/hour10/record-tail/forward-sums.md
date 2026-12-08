# Free-boundary angular tightness on a positive density of suffix lengths

At the full clone crossing write \(Z_{K,n}\) for the after-half
partition on \(n\) heads of rank at most \(K\), with the genuine full
coupon energy and unnormalized raw tilt \(c\). Fix \(\epsilon=.01\).
For every large enough \(K\), \(\inf_n n^{-1}\log Z_{K,n}>-\epsilon/2\)
by the audited arity approximation and submultiplicativity. Define
record times \(n\) at which \(\log Z_{K,n}+\epsilon n\) exceeds all
earlier values, starting from \(Z_{K,0}=1\). Since
\(Z_{K,n+1}\le M(c) Z_{K,n}\), the number of records up to \(N\) is
at least \(\epsilon N/[2(\log M(c)+\epsilon)]\) up to endpoint rounding.
At each such \(n\),
\[
                Z_{K,n-j}/Z_{K,n}\le e^{\epsilon j}\quad(0\le j\le n).
\]
This is a *density of deterministic suffix lengths*, not a bound on
all consecutive free-boundary ratios.

Let \(A=(67/50)^{5/2}>2,\ \lambda=2/5\), and let
\((r_i,u_i)\) be successive normalized heads of the **free-boundary
Gibbs law at that same length**. With the unhalved own-mask prices
from `977652c`, the directed \(128\times20\) certificate gives

| Tilt factor before the root half | Before-half integral upper |
| --- | ---: |
| \(A^{\lambda r}\) | \(3716364606042/10^{12}\) |
| \(A^{\lambda r}u^{.99\lambda}\) | \(1566225782594/10^{12}\) |

These work throughout the true game window since \(c\le301/500\).
`moments.py <M3 full-menu-cert directory>` replays the same positive
kernel, its global polynomial tail and all intermediate assertions.
Only the final acceptance threshold in the first case is 4 rather
than 2: the endpoint factor needs to be finite, not contracting.
The \(u^{.99\lambda}\) bulk bound also applies to \(u^\lambda\).

Set
\[
 X_n=\sum_{j=1}^{n} A^{r_j}\prod_{i<j} A^{r_i}u_i .
\]
For the \(j\)-th summand to the power \(\lambda\), leave the exact
partition of the \(n-j\) tail in place. Full prefixes force their own
copies, so this tail and the own-mask and mandatory-half factors of
the first \(j\) roots use **disjoint** coupons; dropping other costs
can only upper-bound the numerator. With \(b,e\) the second and
first displayed bounds, respectively, this gives
\[
 \mathbb E[X_n^\lambda]\ \le\
 \sum_{j=1}^n (e/2)(b/2)^{j-1}
                  Z_{K,n-j}/Z_{K,n}
 \ \le\ \frac{e\,\exp(.01)/2}{1-b\,\exp(.01)/2}<10 .
\]
The first inequality uses subadditivity of the fractional power.
Consequently over \(90\%\) of the free-tail partition at any record
length has \(X_n\le10^5\), uniformly in \(n,K\). One can also replace
every bulk \(u_i\) by \(u_i^{.99}\) in this tail statement. This gives
room for logarithms of residual scale. A final factor polynomial in
the total number of already-seen axes times \(2^{\sum r_i}\) is
dominated by a fixed multiple of \(A^{\sum r_i}\).

**Connection, not a game conclusion.** For the marked \(d\mid E\)
channel of `hour9/fork/factored-fiber.md`, restrict the *subsequent*
free tail of length \(n-2\) to this positive family when \(n-2\) is
a record. Its marked lower loses at most a fixed factor because the
cross-energy upper in that proof is pointwise, not a tail average.
This supplies a quantitative candidate pool for a per-E hidden-tail
guard costing \(O((1+r)2^r v_* X_{n-2})\), without trying to make an
unconditioned failure count smaller than the tiny Hamming reservoir
density. It does not prove that the guard can actually be served or
that an arbitrarily thinned signed menu retains all the same good
tail mass. Record positions and good incoming histories are different
conditions; one may choose the bad-past quantile smaller than the
record density before invoking any positive reset probability.
