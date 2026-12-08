# One P policy on an overlapping continuum window at growing depth

M2 `5fa9ccd`, `continuum-transverse.md`, proved a simultaneous weighted
lower on fixed positive-cutoff windows. The same local service rule
works at depth \(d\le \eta\log\log N\) with a **total clone rank cap**,
without separating the costs of unrelated target families. This is
one-sided, unlike the globally separated special case. The point is
to quantify *every* previous fixed-rank or fixed-density error. The
claim is about one actual game with all the indicated targets present.

Write \(L=\log N,\ H=\log L,\ K=\lceil Cd\rceil\), \(C\ge2\) fixed.
Take fixed multiplicative bin width \(1+\varepsilon\) on primes
in \([N^\alpha,N]\), normalized log stages of width at most
\(\Delta<\alpha/4\), and lower-edge margin \(0<\tau<\Delta/4\).
The cutoff and both widths may shrink: assume
\(\alpha,\Delta,\tau\ge e^{-Ad}\) with \(A\) fixed, \(d\to\infty\),
\(A\eta<1/8,\ (C+2)\eta\log2<1/8\). We can drop incomplete boundary
prime bins, so every registered bin has the full width. A scored
family \(F\) uses at most \(d\) distinct bins. Among **all** types
supported there with at most \(K\) labels and lower-end cost
\(s(j)\le1\), require separation \(>2\Delta\) for distinct costs
(no two different such types may tie) and margin at least \(\tau\)
from the lower edge of each type's stage. M2's top stage may include
the exact budget 1: no gap *to 1* is needed. These conditions are
**local to each weighted family**, not to the joint type system.

Let its \(M_F\) tuples of actual prime labels receive nonnegative
weights \(w(z)\), zero outside budget. Define
\(A_*=\sum_F M_F\max_{z\in F}w(z)\), \(W=\sum_{F,z} w(z)>0\).
For each \(S\subseteq F\) define \(b_{S,K}\) using **upper bin
endpoints** and total multiplicity at most \(K\). If the unit
shape straddles \(N\), take \(b_{S,K}=1\) and service a single
actually feasible live slot. Then, for either starter, P ensures
\[
 (1-o(1))\sum_F\sum_{z\in F}w(z)
    \prod_{\varnothing\ne S\subseteq F}\frac{b_{S,K}}{1+b_{S,K}},
 \qquad \log(1+A_*/W)\le L^{1/4}.                          \tag{1}
\]
For complete equally weighted families \(A_*=W\). Extremely thin
cuts with no such envelope are not promised relative error. This
is not an observation that one can sum the results of separate
games; a single strategy prices a specific whole objective.

**Global time versus local shape count.** There are \(O_\varepsilon(L)\)
bins and \(\exp(O_{C,\varepsilon}(dH))\) global working types of
rank at most \(K\), not just \(2^d\). This need not be a tractable
algorithm, but \(\exp(O(dH))\) is negligible relative to \(N^\tau\)
or \(N^\Delta\). Each pool has size \(\exp(a_i L+O_\varepsilon(H))\),
uniformly by PNT since \(a_iL\ge L^{7/8}\). Thus
\(M_j=\exp(s(j)L+O(KH+K\log(2K)))\). Register every working type
and process stages in increasing cost; every P turn resolves at
least one current feasible slot. Through a stage of upper edge
\(h\), at most \(N^h\exp(O(dH))\) actions have occurred altogether.
Before a required type whose stage has lower edge \(l\), the count
is at most \(N^l\exp(O(dH))\); \(s(j)-l\ge\tau\) pays for the
whole global list. Even counting \(2^K\) premature downs per P
action, normalized prehits are \(O(\epsilon_N)\) where
\(\epsilon_N=e^{-L^{3/4}}\). Proper subfaces are at least \(\alpha\)
cheaper and already assigned. S can hit at most **one** currently
eligible slot *globally* per turn, since its proper divisors are
down. A rank-\(>K\) S generator cannot divide a working carrier.

**Service and actual carrier guards.** After any S hit on a still
unfinished type, P services that type; otherwise P may work on
any unfinished one. Hence separate hits on a given type have a
local P service between them unless the type is settled. The
repeated-type multiplying-weight argument has the same normalized
\(O(\epsilon_N)\) uniform cylinder error as `growing-profile.md`;
extra own turns only decrease the test prices. A box for a required
type \(S\) uses only its own bins. In *any* scored family containing
\(S\), local regularity says no distinct type supported there is a
same-stage face of this box. Thus the only same-stage faces are
the live \(S\)-corners. Unrelated same-stage preemptions do not
silently enter: their labels cannot all lie in that carrier.
A nonrequired type uses single-slot service. Every required
earlier repeated guard face of a legal rank-\(K\) box has **all**
its labelled tuples feasible, even near the final budget: it omits
at least one factor of cost \(\ge\alpha\).

The earlier guards are peeled as in the separated proof. If a
direct S generator in this donor has a later type \(j'\), local
separation gives \(s(j')>h+\Delta\). Through the current stage
its excluded absolute box probability is at most
\(N^h\exp(O(dH))2^K/M_{j'}=O(\epsilon_N)\), even allowing all
compatible types in the box. Collisions and ordered cylinder
conditioning have the same bound. For a live density \(\kappa\),
there are at most \(2^K\) corners/guards, so a carrier exists
whenever \(2^{-2^K}\kappa^{2^K}\gg2^K\epsilon_N\). Take
\(\kappa=2^{-2^{d+2}}/(1+A_*/W)\); its negative log after raising
to \(2^K\) is \(O(2^{K+d}+2^K L^{1/4})\ll L^{1/2}\). This proves
actual-box existence **uniformly**, not for each fixed density in
some different limiting game.

**Aggregate price.** Use M2's one common price: at a stage each
retained target is weighted by all *later* discounts; by its
family's local separation it has at most one projection in the
current stage. A type-\(S\) slot's frozen weight is at most
\(W_S/M_S,\ W_S=\sum_{F\supseteq S}M_F\max_F w\). Separate
local service permits the usual quantile lower with error
\(O(\kappa+\epsilon_N)W_S\), including integer rounding since
\(2^K/M_S\ll\epsilon_N\). Sum over all microtypes and stages:
\(\sum_S W_S\le2^d A_*\), *not* the global number of microtypes
times \(A_*\). With the above \(\kappa\), the total error is
\(o(2^{-2^d})W\), hence relative to the product in (1). This also
shows exactly why a delta mass on one particular labelled tuple
is not covered without a concentration check.

**Boundaries.** There is no matched upper for arbitrary overlapping
families here. A P donor may hit slots of several unrelated
same-stage types: M2's generic joint-load question is real.
Clipping a pure path to \(u_i\in[\epsilon,1/2]\) yields locally
regular windows with high probability under its absolutely
continuous law (choose the stage offset to avoid lower-edge
strips). It does not give enough central targets without a
nontrivial suffix. The lower is one-window, not a hereditary
guarantee on every ancestor-conditioned downset.
