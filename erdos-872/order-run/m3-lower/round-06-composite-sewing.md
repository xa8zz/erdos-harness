# Sewing the one-axis sparse-pair sign, with the real per-atom haircut

Use \(c=61/100\) and the notation of
[the board ledger](round-06-composite-game.md). This argument
selects a *single finite compact menu*, with all constants independent
of \(n\), so the signed endpoint block can be iterated. The corresponding
stationary model need not assert any randomness for the opponent.

## Which numerical fact is needed

For a finite canonical word write \(g_h^\star\) for the product of
all ideal one-smallest-pivot \(\chi=k/(k+1)\) coupons with minimum
in head \(h\), omitting completely selected prefixes. Equivalently
group the log costs by **first incomplete head** instead; a pair has
three proper subchoices and its two nonempty singleton subchoices also
pay their own one-axis coupons. The complete head pays one separate
\(1/2\). The raw laws are
\[
 d\mu_P=\frac{u^{-c}du}{1-u},\qquad
 d\mu_D=\frac{u^{-c}du\,da}{ab},\quad b=1-u-a,\quad
 (1-u)/2<a<\min(1/2,1-2u).
\]
M1 [`01cbb96`](https://github.com/xa8zz/erdos-harness/blob/01cbb96/erdos-872/order-run/m1-exact/round-06-single-dimer-sign.md)
gives a finite irreducible, aperiodic Markov proposal with at least
four prime heads between pairs. Its directed lower mean log likelihood
surplus **after** the mandatory half and all one-axis coupons is
\(18389307648/10^{14}>0\); its before-half pressure lower bound is
\(200036778615296/10^{14}>2\). The proposal prices *all* future
ranks with an upward scalar resolvent. In a clean independent export
we reran `dimer_gap4.py` and `dimer_root_checks.py`:

```
max row E[3^r u], E[2^r sqrt(u)], E[log(2^r u)+parent cost]
          <= 0.45989869534928, 0.65337230610613, -2.24276752433933
stationary dimer frequency in 0.02492588935165 0.02492588935168
pressure >= 200036778615296/100000000000000 > 2
6000 missing-root cost gaps and off-target carrier checks: 11856 244
```

The positive mean **log** surplus and the three drift signs, stronger
than a finite-prefix arithmetic-mean pressure, are used below.
Under the two-sided stationary law the mean coupon log cost by
first omitted head equals the mean cost by minimum pivot: expand
the nonnegative sum as a sum over displacements and shift using
stationarity. Integrability follows from the same resolvent.
For \(A_h^*=2^{r_h}u_h,\ F_h=2^{r_h}\sqrt{u_h},\
J_h=3^{r_h}u_h,\ C_h^\star=2^{r_h}u_h/g_h^\star\), all four have
strict negative stationary mean log drift (Jensen for \(F,J\)).
For this statement take all earlier heads in \(g_h^\star\);
starting a finite word only improves the factors.

## Fixed words that can actually be concatenated

By the ergodic theorem the long finite word has finite-start raw log
surplus \(>\eta L\) with probability tending to one, for a fixed
\(\eta>0\). The products of \(J,F,C^\star\) over the word are
\(<e^{-dL}\) on a joint high-probability event, \(d>0\). At both
ends the sums over prefix/suffix products of \(A^*,C^\star\) have
tight distributions uniformly in length: their infinite versions
are almost surely finite by forward/reverse negative log drift.
Choose a fixed large quantile \(H\), then \(L\) large. These joint
events retain probability bounded away from zero. They are events
on the *finite* word if the stationary coupons are replaced by its
favorable finite-start prices. In particular the raw finite word
integral on them dominates a fixed probability times \(e^{\eta L}\).

Replace this finite word region by finitely many compact interior
rectangles in coordinates \((u,\lambda)\), where \(\lambda\) is the
relative position of \(a\) in its allowed pair interval. Remove
endpoint strips and floor jumps. The proposal or mixture of entering
states is not needed once this lower integral is established (one
can fix an entering state of at least the average). Lower step densities
on disjoint subboxes times their volumes keep, say, \(e^{\eta L/2}\)
mass. Sampling boxes proportionally to these lower masses, and
uniformly inside each, makes the raw standalone tilted mass dominate
\(e^{\eta L/2}\) times this probability law. Within a box conditional
split densities in \(a\) are bounded given all residuals and the
other splits. The split width, \(b-u\) and \(a-b\) have strictly
positive minima in this finite alphabet.

Join independently chosen words with four ordinary heads in fixed
interior prime intervals. Equivalently make each alphabet letter
include its four separators; their raw tilted price and their local
product sums have fixed constant costs. Newly exposed coupons across
a cut do not have arbitrary total cost. For first incomplete head
\(j\) and minimum in head \(i>j\), the sum of log costs is
\[
       O\!\left(\prod_{j\le v<i}2^{r_v}u_v\right).
\]
Indeed the missing log is \(\ge XR_{j-1}/4\), each final pivot
cost is at most its log divided by that missing log, and the
intermediate heads contribute at most \(2^{r_v}\) subchoices
each (constant endpoint factors). Thus cross-cut costs sum to
\(O((1+H)^2)\) per cut by the two endpoint sums and extra whole-word
geometric contraction for longer spans. This bound is independent
of \(L\) and of the particular boxes, so choose \(L\) above it
divided by the strict surplus and drift margins. Incoming cross-cut
costs to **any one** word obey the same bound. After including them
every full letter has uniform exponential product contraction for
\(A^*,F,J,C^\star\); subwords meeting only the two end partial
letters cost a finite alphabet-dependent constant. Similarly the raw
tilted mass for a concatenation dominates its independent sampling
law times \(e^{\eta_1 d_0}\), where \(d_0\) is the total number
of heads and \(\eta_1>0\). Do not run a Markov transition across a
word cut: raw head measure is product, and the four separators
preserve the advertised spacing.

## From the ideal coupons to actual affine service

Let \(s\) be the minimum pivot log at \(i\). At a physical far
skinny whose first incomplete head is \(j\), the one-hole dyadic
cost and the ideal log cost are both \(O(s/(XR_{j-1}))\) by the
missing-atom bound. Sum over its subchoices as above. The total
over first nodes with \(XR_{j-1}/s>C\) tends to zero *uniformly*
per pivot as \(C\to\infty\): a bounded number of letter spans
has bounded scale ratio on the fixed compact alphabet, the remaining
product tails decay geometrically across full letters. Appending a
final ordinary reset with \(u\) near zero does not change this:
the reset **pivot** is comparable to its entering budget regardless
of how small its *outgoing* budget is. Hence the hybrid \(g_h\)
(near exact coupons times far whole-bin survival) differs from
\(g_h^\star\) by arbitrarily little in log per head. In particular
one can preserve strict log mass and whole-letter contraction of
\(b_h=2^{r_h}u_h/g_h\). All \(g_h\) are bounded below by a positive
constant: boundedly many nearby rows with finite prices and uniformly
summable distant bills. These conclusions are uniform in the number
of concatenated letters and down to small reset residuals.

For the unscored affine channel use M1's physical packet theorem
`cde4e2a`, now with one or two atoms per head. Fix \(C\), a tiny
\(\omega>0\) as below, then the top-set density \(\delta>0\).
For \(k\le K=\lceil C\rceil\) take the remote-packet cutoff \(C_2\)
so the analogous remote dyadic loss is small versus the raw
positive \(k\)-packet density in a \(\delta m\)-set. The additional
line losses summed at pivot \(i\) are bounded by
\(O_K(2^{\#\text{larger atoms}}/q_i)\), for
\(q_i^2\asymp R_{\rm aff}X/s_i\). The sum of
\(2^{\#\text{larger atoms}}\sqrt{s_i/X}\) is uniformly finite
by whole-letter contraction of \(F\) and bounded partial words.
Choose fixed \(R_{\rm aff}\) after \(C_2\), large enough for both
the line and finite intermediate half-discrepancy errors. Small
terminal residuals provide at least this old-cell capacity at
the macro boundary. The remote losses are subtracted **before**
imposing the boundedly many frozen concrete intermediate rows.
Their tests are \(H\subseteq V\) for every original label set \(V\),
intersected with lists of already fixed actual earlier row statuses;
the log number of tests remains \(O(m)+O_\tau(\log n)\) versus
\(\gg_K m q_i\) packets. The signed-gap restriction below supplies
the same earlier-cost ordering for every pair of rows needed by
one target. No new simultaneous estimate over adaptive terminal
cylinders is assumed.

## Terminal debt cap, gaps, and a single physical slab

Append one ordinary head after \(d_0\) interior heads and put
\(D=d_0+1,\ \xi=(1-\omega)^{2D}\). By contraction and the fixed
alphabet there are \(H_0,d_1>0\) with both preterminal end sums
bounded by \(H_0\) and full \(b\)-product \(O(e^{-d_1d_0})\);
the harmless bounded factors \(H_h/g_h,(2^{r_h}-1)/(t_hg_h)\)
in the ledger are included. Select \(\omega\) so small that both
\(2|\log(1-\omega)|<d_1/2\) and
\[
    2[1+2(1-c)]|\log(1-\omega)|<\eta_1/2
\]
using the surviving hybrid surplus. (Thus the appreciably larger
numerical haircut from the \(5/8\) example need not work.) Take
\(M_0\) large versus \(H_0+1\), common entering cap \(M_0/\xi\),
and terminal \(v\in[\beta,2\beta]\) with \(\beta=b_0\xi^2\)
for a fixed sufficiently small \(b_0\). The reset has \(g\ge g_0>0\)
uniformly, so \(T_D=O_{H_0}(\beta),\
S_D\le H_0+O(e^{-d_1d_0})\). Choose \(b_0\) small, then \(d_0\)
large, so \(K(M_0/\xi)T_D<\xi/4\) and
\((M_0/\xi)\prod b_h<M_0/8\). The actual ledger gives outgoing
\(z_0'<M_0/\xi\) and a common positive main factor at least
\(2^{-D}G_{1:D}\,3\xi/4\). The initial singleton state has \(z_0=2\).

The two atoms \(a,b\) of a pair **are not** superincreasing relative
to each other. To guarantee separated individual high-subset sums,
discard the following small event before choosing an outer shrink
slab (M1 `1005844`). For distinct subsets compare their first differing
head \(j\). Unless it is an \(a_j\) versus \(b_j\) swap, the head
difference has size at least \(t_j XR_{j-1}\) and the whole smaller
tail is at most \(u_j XR_{j-1}\). The compact gap dominates \(10A\),
where \(A=XR_{d_0}v\), by decreasing \(b_0\); the reset itself has
the same property. For a swap, condition on the sampled boxes,
all \(u\)'s, the other shapes, and \(v\). The difference
\(2a_j-(1-u_j)\) has bounded conditional density, independently
of those tail offsets. There are at most \(3^{\sum_{h>j}r_h}\)
signed offsets, counting the reset at constant cost. A union bound
for ties within \(10A\) costs at most
\[
       O_{\rm boxes}(\beta)\,u_j\prod_{j<h\le d_0}3^{r_h}u_h .
\]
Summing over \(j\) is \(O_{\rm boxes}(\beta)\) per **entire macro**
by the uniform \(J\) contraction; it is not \(O(3^B\beta)\).
The raw tilted integral dominates the independent box law on
every event with its established likelihood factor. Thus this
removal costs at most a fixed probability factor, not an
exponential loss. The terminal raw mass is \(\gg\beta^{1-c}\).

Now \(-\log R_{d_0}\) lies in an interval of length \(O(d_0)\)
because all letter digits range over a fixed compact alphabet.
Choose one fixed-width outer slab by pigeonhole. All high atoms
before the reset have log at least \(XR_{d_0}\), since they exceed
their own residuals; the reset pivot has log \((1-v)XR_{d_0}\).
Choose common \(\tau\asymp\inf_{\rm slab}R_{d_0}\) with these
logs \(>2\tau X\). The total low \(A\) can be made smaller than
\(\tau X/(10R_{\rm aff})\) by the fixed \(b_0\). The surviving
actually restartable tilted mass, from the independent law, is
\[
       \gg \frac{e^{\eta_1d_0}}{O(d_0)}
                 \xi^{\,1+2(1-c)} > 1
\]
for one sufficiently long *fixed* macro. Trim further to a finite
union of compact interior boxes retaining the strict inequality,
cutoff separation and signed gaps; floors, grid, density and
threshold boundaries have measure zero. In a pair head vary its
split to avoid a capacity equality; when the other atom is already
fixed in the row the positive unspent residual still makes the
ratio nonconstant. For a single vary \(u\). Conservative nominal
bin endpoints accordingly give the same prices in all required
boundedly shifted shells. None of \(D,\tau,\theta\) varies with \(n\).

Finally generate the heads in ascending order from entering log
sum \(A_{\rm in}\). With one head,
\(ds/s=|du|/[u(1-u)]\); with two,
\(s=A_{\rm in}a/u,\ t=A_{\rm in}b/u\) and
\(ds\,dt/(st)=du\,da/(uab)\) on the ordered interior. Multiplying
by \(u^{1-c}\) gives exactly \(d\mu_P,d\mu_D\) above. Distinct bins
and the intrinsic head decoder eliminate any factor two or duplicate
target representation. The strict finite mass \(>1\) persists for
tilt \(1-c+\epsilon\) for some \(\epsilon>0\). Use the same Mertens
lower sums, bounded-overshoot log-scale renewal, terminal-rank
pigeonhole and PNT top prime as `round-05-cutoff-sewing.md`. At most
two atoms occur per head, and \(u\le1/2\), so the total modeled rank is
\(\le (2/\log2)\log\log n+O_D(1)\); any fixed extra powers in the
shell error are absorbed by taking the fine-bin width
\((\log n)^{-K_0}\) with \(K_0\) sufficiently large. The number
of microtypes is still \(Y_{\min}^{o(1)}\); trimming tiny bins loses
\(o(1)\) reciprocal mass for fixed cutoffs. The outermost ordinary
top prime uses its separate prephase. The endpoint-to-either-starter
bridge costs only \((\log n)^{o(1)}\); decreasing \(\epsilon\)
absorbs it. This proves the claimed strict \(61/100\) crossing.
