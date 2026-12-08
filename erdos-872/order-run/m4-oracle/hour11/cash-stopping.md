# Fractional forward and backward cash moments at a scale stop

This is an estimate on the *nominal free* stopped integrand, not an
estimate on every actual low debt conditional on a past selected by S.
Use H10's scale comparison with \(c_0=.602\) and a
translation-invariant interior rule. A compact root alphabet may
be capped by the downward-closed floored state in `floored-center.md`.
The fixed-scale bridge is required to end exactly at its floor.
Write \(t(h)=-\log u(h)\), \(M_L\) for the stop index, \(q_L\)
for the normalized full-coupon stopped law, and \(Z(L)=1\) at
nonpositive thresholds. Constants below are independent of the
*new* rank ceiling and horizon (the fixed known bridge may be costly).

Use the usual \(g_i\) grouped by minimum head, \(b_i=2^{r_i}u_i/g_i\),
\[
 S_D=\sum_{i=1}^D{H_i\over g_i}\prod_{h<i} b_h,\quad
 T_D=\sum_{i=1}^D{(2^{r_i}-1)u_i\over t_i g_i}\prod_{h>i} b_h
\]
where only here \(t_i\) in \(T_D\) denotes the minimum normalized
atom, not log shrink. \(H_i\le 2^{r_i}\) since the atom sum is at
most one; \(t_i\ge 2^{-r_i}\). Let \(\lambda=2/5\).
Fractional subadditivity reduces either sum to moments of single
product runs. In the full integrated numerator every \(g_i^{-\lambda}\)
on a marked run leaves \(g_i^{1-\lambda}\), so retaining the M3
disjoint own masks to this smaller power and dropping cross masks
is indeed an **upper** bound. Prefix and suffix costs outside a
run are not divided by that fractional power.

`cash-moments.py <M3 full-menu-cert>` reruns a three-atom-local
coupon upper kernel with coupon power \(3/5\). Directed unhalved
results:

| role | \(p=1-c_0+\) extra \(u\)-power | per-rank factor cap | upper |
|---|---:|---:|---:|
| forward last root \(2^{\lambda r}\) | .398 | 1.32 | 4.418422779134 |
| backward first \(4^{\lambda r}u^\lambda\) | .790 | 1.76 | 5.102184127029 |
| bulk \(2^{\lambda r}u^\lambda\) | .790 | 1.32 | 1.760568300536 |

The last two exponents keep a spare power .008 of \(u\). The old
\((1+s)^3\), .9-contraction polynomial actually **fails** for
these weakened endpoint coupons. Use \(f(s)=(5/4+s)^3\),
\(Tf\le .99 f\), and initial \(200f\). On \(s<10\) this is the
checked upper-grid inequality against the left endpoint of \(f\).
For \(s\ge10\) the no-coupon integral ratio is at most
\[
 a\left[\frac13+\frac{3d}{2(s+d)}
              +\frac{3d^2+d^3}{(s+d)^2}\right]<.99,\qquad d=5/4 .
 \]
Expand \((t+d)^3/t\), use \(1+s\le s+d\) and
\(\log(1+s)\le s\). The final transition itself is at most
\(as\), covered by \(200(1-.99)f\). Thus the two finite endpoints,
the contracting bulk, and all 160 downward integer updates have
global tails. Finiteness of the endpoint, not contraction there,
is the required test.

**Forward.** Fix the first \(j\) roots of total log shrink \(l\);
their available future is at most the fresh \(Z(L-l)\) times
bounded local-recognition distortion. The H10 bridge gives
\(Z(L-l)/Z(L)\ll e^{(c_0-c)l}\), including overshoots. This exactly
retilts the first \(j\) roots to \(c_0\). Drop the condition that
root \(j\) existed for this upper integral. Use the bulk bound on
the first \(j-1\) and forward endpoint bound on its last root.
An \(e^{O(\epsilon)j}\) allowance for small local positive log
bonuses leaves a summable series. Thus \(\mathbb E_{q_L}S_{M_L}^\lambda
=O(1)\).

**Backward.** Let \(U([a,a+1])\) be the mass of *all* fresh
prefixes with ending log shrink in that unit interval, with their
own internal coupons. Then \(U([a,a+1])\ll Z(a)\) for \(a\ge0\):
stop at first crossing \(a\); after it at most \(1+1/\log2\)
complete heads can be added in the strip. Drop their crossing
costs and pay their fixed total raw mass. At zero include the
empty prefix. Now fix a prospective final \(j\)-root suffix with
total log shrink \(l\) and last increment \(w\). The preceding
prefix must end in \([L-l,L-l+w)\cap[0,L)\). Split it into
\(O(1+w)\) unit strips. Each such starting \(a\) is at least
\(L-l-1\); the initial prefix mass divided by \(Z(L)\) is at
most \(C e^{(c_0-c)l}\). The target may fall in a huge last
increment; this one-strip argument does not assume uniformly
bounded overshoot across all new compact cuts. Absorb \(1+w\)
by the spare last factor \(C u_{\rm last}^{-.008}\); if \(j=1\)
put it on the single backward endpoint. Apply the backward first
bound and \(j-1\) bulk bounds. It follows that
\(\mathbb E_{q_L}T_{M_L}^\lambda=O(1)\) uniformly in \(L\).
The same argument, or forward stopping with the bulk moments,
gives \(\prod_{h\le M_L}b_h\to0\) in probability exponentially
in \(L\): paths with fewer than \(cL\) heads have exponentially
small tilted raw mass by a slightly larger residual moment,
and longer paths carry the geometric bulk factor. This last
conclusion needs a positive lower bound on stopped log pressure
close enough to zero to divide the raw large-deviation term.

**A possible alternate restart.** Let the final true reset's
residual be proportional to
\(b_0 e^{-C K_{\rm raw}}/(1+T_{\rm body}+\prod b_h)\). The
one-axis lower on its own price (far total below \(1/2\)) comes
from the first-omission count \(e^{-C K_{\rm raw}}\). Then both
the complete mixed backward sum and whole transported product
are small *wordwise*. A prospective complete-child weight
\(\phi=1/(1+S_D)\) has bounded mean loss in log units on the
nominal stopped law. Before a local intrinsic mark,
\(\prod_{h\le i}b_h\le S_i\) since \(H_i\ge2^{r_i} t_i
>2^{r_i}u_i\). An incoming small genuine prime can make
\(\prod b/(1+S_{\rm pre})\) arbitrarily tiny without requiring
the marked outgoing \(v_*\) be even smaller. After the large E
the additive backward \(T\) may instead be enormous, even with
zero incoming debt. An interior mark can use a sufficiently
long remaining suffix with tiny \(\prod b_{\rm suffix}\) to wash
out that fixed local bill at the terminal. The current book would
need either an aggregate-\(E/(WX)\) child contract (all high
decisions independent of the child’s concrete low labels) or
the wordwise two-flank alternative in `protected-center.md`.
The fractional nominal moment alone does not certify that new
physical restart architecture or an actual saving.
