# A uniform-weight local counter to the matched integer coupon

**Claim.** There are fixed, internally rationally independent,
same-cost target families in the actual divisor board, all of the same
rank and with uniform unit target weights, for which a prepared band
continuation has either-starter minimax strictly **above** the sum of
the separate optimal integer coupons, by a positive fraction of the
target count as \(N\to\infty\). This does not say that P can force the
prepared state from the empty board.

## Geometry and common exact integer capacity

Take \(r=300\), \(k=165\), and 600 bins whose costs before normalization
are
\[
a_i=1+\eta\sqrt{p_i},\qquad b_i=a_i+\tfrac12,\qquad i=1,\ldots,r,
\]
where \(p_i\) are distinct primes and \(\eta>0\) is rational and so small
that \(a_i<1+10^{-5}\) for all \(i\). The continuum budget is
\(C=750.25\); select all primes in a fixed-ratio interval starting at
\(N^{a_i/C}\) or \(N^{b_i/C}\) in the corresponding bin. All 600 intervals
are disjoint for sufficiently large \(N\), since their exponents are
fixed and distinct.

Every target type chooses one bin in each pair, exactly \(k\) of them
heavy. Write \(Q=\binom{300}{165}\) and
\(t=\sum_i a_i+k/2\) for the number of types and their common cost.
Costs within every type are linearly independent over \(\mathbb Q\).
Moreover, **these are all modeled types of cost exactly \(t\)**,
including general nonnegative integer multiplicities: comparison of
the \(\sqrt{p_i}\) coefficients forces one label from each pair, then
the rational coefficient forces exactly \(k\) heavy labels. Here
\(1,\sqrt{p_1},\ldots,\sqrt{p_r}\) are linearly independent, e.g. by
the independent sign automorphisms in the multiquadratic extension.
The finitely many types of bounded cost other than \(t\) are separated
from \(t\) by a fixed positive gap.

One joint donor using one label from every bin is legal with fixed
slack: its cost is at most \(750+600\cdot10^{-5}<C\). It captures one
target in every type. For a dedicated donor using only the bins of a
single target type, its feasible integer count vectors are identical
to the feasible vectors at base costs \(1,3/2\) and budget 750:
one direction follows from positive perturbation and the half-integral
base costs; the other from \(750\cdot 10^{-5}<0.25\). All feasible
vectors have fixed positive slack below \(C\), so microscopic bin
widths do not change this classification for large \(N\). Its maximal
corner count \(B\) is therefore common across all types.

For \(n\ge1\), \(\log_2 n\le(2/3)(n-1)+1/3\) on a light
coordinate: beyond its first increment the logarithmic increment is
at most \(\log_2(3/2)<2/3\). On a heavy coordinate use
\(\log_2 n\le n-1\). Summing over one support gives
\[
\log_2 B
\le \tfrac23(750-300-165/2)+\tfrac13(300-165)
=290.
\]
This upper bound is attained: use two copies at all 135 light
coordinates, two at 155 heavy coordinates, and one at the ten
other heavy coordinates. Thus \(B=2^{290}\). Independent exact
enumeration over total heavy multiplicity (with counts balanced
inside each of the two cost classes) recovers the same optimum,
and \(Q/B>10.54\), as checked in `check.py`.
Put \(\beta=B/(B+1)\). The purported matched-band upper value for
unit weights is \(\beta M_{\rm tot}\).

## Position, and what is and is not asserted from the empty board

The starting downset contains all modeled products of nominal cost
strictly less than \(t\); take the upset empty on modeled products
that divide any of our donors. Unmodeled primes are never needed for
the construction: an S generator containing one cannot divide a
modeled donor. Thus this is a legitimate finite divisor-poset
continuation, with all target slots live and all of their proper
subsets down. It is also reachable by a cooperative prefix in the
equivalent **one-sided** move formulation allowing a nonmaximal
P request: play the low-cost modeled faces, while S spends turns on
distinct isolated primes \(>N/2\) outside all bins. There are
\(O(N^{(t-\gamma)/C}\operatorname{polylog} N)\) such modeled low
faces for some fixed \(\gamma>0\), fewer than the isolated supply.
The end of that cooperation may leave either side to move, by
including or omitting one harmless S turn. We do not claim the
exact stated downset is forced from the empty board, or reachable
with the same assigned history after imposing maximality on P.
The following **continuation strategies** are valid with genuine
endpoints: a live proposed donor is taken via any live maximum
above it, which can only score additional targets.

Normalize \(s=t/C\). By the prime number theorem for fixed-ratio
intervals, each target type \(F\) has full rectangle cardinality
\(M_F\asymp N^s/(\log N)^r\), with constants depending only on the
fixed bins. Set \(M_{\min}=\min_F M_F\) and
\(M_{\rm tot}=\sum_F M_F\); in particular \(M_{\rm tot}/M_{\min}\)
is bounded independently of \(N\). An S move cannot eliminate
two target slots: its generator if modeled and not down has cost
at least \(t\), so it can only divide a target by equalling it.
An arbitrary P move can score at most \(J=2^K\) target slots, where
\(K\) is a fixed upper bound on the number of modeled prime factors
any \(x\le N\) can have. These observations apply in both phases.

## A jointly profitable initial burst

On each of \(T=\lfloor\varepsilon M_{\min}\rfloor\) P turns, choose
a joint donor with **all \(Q\)** of its targets still live. Here
\(\varepsilon>0\) is fixed, for example with
\((J+1)\varepsilon<1/8\). To show existence after \(j<T\) P turns,
sample a donor uniformly by selecting one label independently in
each bin. Every target type is a uniform marginal, whether or not
different types are correlated. The probability of hitting
any earlier P-down or S-up target is at most
\[
\sum_F \frac{\#\{\text{nonlive targets of type }F\}}{M_F}
\le \frac{Jj+j+1}{M_{\min}}.
\]
The extra 1 covers an S start. Any previous S generator that could
block the sample either is such a target, has nominal cost at least
\(t+\gamma\) for a fixed \(\gamma>0\), or is down and was never legal.
For a modeled generator of positive gap, a probability bound that
works for both phases is
\[
\Pr[y\mid\text{sampled donor}]
\le O_K(1)\prod_i m_i^{-v_i(y)}
\ll N^{-(t+\gamma)/C}(\log N)^K,
\]
with bound zero if the sample cannot include the named labels.
This follows from the hypergeometric incidence probability in a
uniform choice of boundedly many distinct labels within each bin.
There are \(O(M_{\rm tot})\) previous S moves over all relevant
play, so their union probability here is \(o(1)\). Any sampled
donor satisfying both tests is live: it is not in the upset, and
the presence of live target divisors prevents it from being down.
Thus \(P_{\rm burst}\ge QT\), while \(S_{\rm burst}\le T+1\).

## The separate coupon still holds on adversarial survivors

Once the burst ends, service each remaining type using only its
dedicated maximum integer box counts. On an S hit to an unfinished
type, service that type immediately; on a free turn, service any
unfinished type. When a type has fewer than \(\kappa M_F\) remaining
slots, retire it, where \(\kappa>0\) is fixed and chosen below.

No regularity or product structure of the survivor set is assumed.
In a type with surviving density at least \(\kappa\), a uniform
sample of a \(B\)-corner box with replacement has probability at
least \(\kappa^B\) of all corners surviving, by the multipartite
box inequality (successive Jensen in the coordinate groups).
The within-bin collision probability is
\(O_K(1/\min_i m_i)=o(1)\), so the same lower bound up to \(o(1)\)
holds for a uniform no-replacement box. A same-cost generator
dividing that box equals a corner: all same-cost types use exactly
one label per pair and the donor uses bins of a single such type.
Previously used higher-cost S generators exclude only \(o(1)\) of
all sampled boxes by the same incidence bound as above. The total
number of S turns before all types retire is \(O(M_{\rm tot})\),
since every chosen P move has at least one new target. As
\(\kappa^B\) is a fixed positive constant before \(N\to\infty\), a
live box exists on every needed turn. P scores at least \(B\) there.

For one type let \(p,s_0\) be additional P and S scores before its
retirement. The reply policy gives \(s_0\le p/B+1\), even if the
last hit retires it and receives no response. Additional P scores
from maximal extensions only help this inequality. Therefore
\(p\ge\beta\) times its post-burst live count, less
\(\beta(\kappa M_F+1)\). The burst and fallback together give
\[
\begin{aligned}
V_i
&\ge \beta M_{\rm tot}+(1-\beta)P_{\rm burst}
     -\beta S_{\rm burst}-\beta\kappa M_{\rm tot}-O(Q)\\
&\ge \beta M_{\rm tot}+
       \frac{Q-B}{1+B}\,T-\beta\kappa M_{\rm tot}-O(Q).
\end{aligned}
\]
Choose \(\kappa\) so small that the error term
\(\beta\kappa M_{\rm tot}\) is at most one quarter of
\((Q-B)\varepsilon M_{\min}/(1+B)\), uniformly for large \(N\).
Thus \(V_i\ge\beta M_{\rm tot}+c M_{\rm tot}\) with \(c>0\)
fixed, for both starters.

This is a minimax obstruction to a **cost-distortion-free matched
local upper coupon** on all prepared bands, even with uniform weights
and arbitrary adaptive S. It does not disprove a different local
upper offer, or a theorem whose strategy in earlier bands prevents
these eligible populations from occurring.
