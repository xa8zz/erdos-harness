# Critical first-crossing token clock: scalar audit

Write \(T=-\log q\). A token is the first complete canonical
prefix with total log shrink \(>T\); each of its actual heads
has shrink \(y=-\log u>\log 2\). Thus lengths are between 1
and \(H=1+\lceil T/\log2\rceil\). All weights below are the
ordinary critical **after-half** weights: a token of length h
has \(2^{-h}\), not \(1/2\). No additional half occurs on a
token, letter, seam, or opportunity boundary.

## 1. A uniform critical stopping bound

Let \(Z_n\) be ordinary head-clock partitions and \(Z_k^{(q)}\)
the exactly k-token partitions with full cross prices. Dropping
cross prices is submultiplicative at either clock. Parsing
ordinary words into complete tokens and a fragment of <H heads
proves critical token growth 1: the upper follows from
\(Z_k^{(q)}\le\sum_{j=k}^{Hk}Z_j=e^{o(k)}\) for fixed q, and a
strictly subcritical token rate would bound \(Z_n\) by an
exponentially small sum over \(k\ge n/H-1\) times the bounded
fragment mass. In particular \(Z_k^{(q)}\ge1\).
These estimates alone do **not** give uniform pre-rank constants.

Here is a uniform bridge argument. First
\[
                         1\le Z_n\le C_Z                     \tag{1}
\]
on the ordinary head clock. At an ordinary exponential record,
the standard past rank envelope of M4/M3 has arbitrarily high
fixed mass. Any such end-good word can be followed by two
cheap prime heads in a fixed normalized interval and then
an arbitrary ordinary suffix, with a constant lower weight
factor relative to the separate weights. M4's ancestor bound
gives the prefix cross cost; the two prime heads themselves
have bounded future costs by equal-slack assignment. Concatenate
K end-good copies with those bridges. Critical ordinary growth
implies \(Z_n\) at the record was bounded by the inverse seam
factor times the fixed good mass inverse. A nonrecord is bounded
by its preceding record. This uses only the preliminary ordinary
\(Z_n\le C_\epsilon e^{\epsilon n}\) to obtain ordinary good
ranks, so has no circular stopping assumption.

Let
\[
     D(t)=\sum_{j\ge0}\int_{\{S_j\in[t,t+1]\}}dZ_j,\qquad
     S_j=\sum_{h\le j}y_h .
\]
Then \(\sup_{t\in\mathbb R}D(t)<\infty\). For the contribution
from end-good j-words extend each to a single deterministic
ordinary horizon \(N>\max j+2\) using the two cheap heads
and a suffix of mass at least 1. Any extended path has at
most two prefixes in this unit interval, since digits exceed
\(\log2\). Thus the total good contribution is bounded by (1)
times the fixed extension/overlap constants. For failure of
the end envelope at the \(k\)-th preceding head (rank
\(>K+\eta k\)), split off this head and its k-head suffix
and drop cross coupons. For their fixed total log shrink x,
the remaining prefix is in the translated unit interval
\([t-x,t+1-x]\), with \(x\ge\log2\). Integrating the last
k heads costs at most \(C_Z\); the high-rank root costs
\(Ce^{-\alpha(K+\eta k)}\) by the exponential raw rank
moment. Summing gives \(D(t)\le C+\varepsilon\sup_{s\le
t-\log2}D(s)\) with \(\varepsilon<1/2\) for fixed K.
Induct over intervals of length \(\log2\) (for t<0 only
the empty word and at most one-head words can contribute,
giving a uniform base case). This proves the claim.

In particular, for a first-crossing token, fixing its last
head of log shrink y leaves the preceding prefix in an interval
of length y. Its summed mass is at most \(C(1+y)\). Integrate
the last head against the finite raw log moment to obtain
\[
                  1\le Z_1^{(q)}\le C_1                    \tag{2}
\]
uniformly in q. This also holds when the remaining threshold
inside a token is any real \(t>0\).

## 2. Token records and a genuinely uniform seam constant

An exponential record at the token clock has lower-density
at least \(\delta/(\delta+\log C_1)\), by (2), submultiplicativity,
and \(Z_k^{(q)}\ge1\). At such a record there is a uniform
high-mass end-good partition. To see this:

* For a single token, the unnormalized probability that the
  k-th head from its ending boundary has rank \(>x\) is
  \(O(e^{-\alpha' x})\) uniformly in k and q. Split off the
  tagged head and the following k heads; the stopping
  condition bounds the preceding prefix by occupation in an
  interval of length \(y_{\rm last}\). The suffix integral
  with this log moment is bounded by (1) and one raw log
  moment. At k=0 combine large rank and log moment by
  Cauchy–Schwarz with the raw exponential moments.
* The same bound from a token's beginning follows by
  integrating its prefix using (1) and its continuation
  using the uniform residual-threshold bound (2).

Index tokens backward by \(j=0,1,\ldots\) from the whole end.
In token j require, for each head, its rank be at most
\(K+\eta\min(k_{\rm start},k_{\rm end})+\zeta(j-2)_+T\).
The preceding complete tokens have partition ratio at most
\(e^{\delta(j+1)}\); the following j complete tokens cost at
most \(C_1^j\). Sum the one-token bounds over distances from
either of its sides. The bad total is at most
\[
  C e^{-\alpha'K}
       \sum_{j\ge0} e^{\delta(j+1)} C_1^j
                      e^{-\alpha'\zeta(j-2)_+T}
\]
uniformly for all sufficiently large T. Also impose that the
first two actual ranks of the whole word are \(\le K\), using
the first two tokens and the same bound with j=0 distance
from the beginning. This is a high-mass record event for a
K, T threshold independent of the Hamming rank.

Each such pair of end-good letters can be joined at its
token boundary with a constant ideal seam bill. The refined
M4 ancestor estimate for an earlier head h of a token j,
with k later heads in its own token, is the original
three-rank factor times \(O(2^{-k}q^j)\) where the cut is
at least three heads away. The refinement is just retaining
the marked tail's actual total scale in the elementary
symmetric-sum estimate in place of bounding it by powers
of 1/2. For the finitely many adjacent heads use the
whole-parent bound instead: their j is ≤2, hence there is
no \(\zeta jT\) rank allowance there. Lookahead into the next
token has small rank by the beginning envelope, and into
the next letter by its first-two-rank test. Summing
\(O_K(2^{3\eta(k+2)} 2^{3\zeta jT}2^{-k}q^j)\)
gives a fixed seam constant if \(3\eta<1\) and
\(3\zeta\log2<1\). It bounds the interaction to **all**
subsequent continuation, not just to the next letter.

Repeat good copies of any token record letter, using that
seam, and apply critical token growth. This proves
\[
                         1\le Z_k^{(q)}\le C_2              \tag{3}
\]
at every token record, then every k using preceding records.
The constant is independent of all sufficiently small q.
In particular all token horizons are uniform quasi-records:
\(Z_{k-j}^{(q)}/Z_k^{(q)}\le C_2\). The end rank estimates
now hold uniformly at every horizon (use (3) instead of its
record ratio). Alternatively use the original density of
records and convolution for many record pairs. The bridges
for \(Z_{l+d+m}^{(q)}\gg Z_l^{(q)} Z_m^{(q)}\), for fixed d,
can be chosen as **ordinary end-good tokens**. Do not insert
one-head cheap primes as standalone tokens when \(u>q\).

## 3. Angular and end-product tails on the token clock

Let \(J=3^r u\) and \(b^*=2^r u/g^\star\) be the audited
head products. For either, the own-head fractional integrals
after dropping the positive cross powers are \(I<1\).
Choose a small \(\beta>0\) for which the same bound at
\(c+\beta\) is still below 1 (the crossing lies strictly
below .61). On a full token whose log shrink exceeds T,
exponential tilting of that shrink gives
\[
       \int\prod_{h\in{\rm token}} (\text{product}_h)^\lambda
                        dZ_{\rm token}
              \le C e^{-\beta T}.                          \tag{4}
\]
Indeed sum the head-count bounds \(I(c+\beta)^j\).
For a suffix fragment of k heads there is the bound \(I^k\),
or \(C I^{k-1}\) with \(1+y_{\rm last}\) inserted. Take
\(\beta\) with room for that extra raw moment where a
marked head or the last head is treated separately.

There is no factor H for scanning a **partial** token at
an old angular head. Fix its log shrink y and the following
k heads of its own token, and integrate the earlier
within-token prefix by the occupation estimate: the crossing
condition confines that earlier prefix to an interval of
length \(y_{\rm last}\) if k>0 and y otherwise. Therefore
the estimate at a fixed leading-head shape applies exactly as
on the ordinary head clock. Normalize after that shape;
all earlier angle coefficients vanish, so the angle event
does not depend on the earlier fragment. If j full tokens
follow, use (3) for the complementary complete prefixes.
M3's small-\(u\) exclusion at this head can use
\(u<e^{-H_0-e(k+jT)}\). Its raw exponential tail absorbs the
factor \(1+y\) and is summable in k,j using (1),(3).
On the other shapes the same two-atom angular proof as
`59db708` bounds strip mass by the minimum of the raw
one-head mass and the \(O(\gamma)\) angle-width bound
times \(e^{4(H_0+e(k+jT))}\) and the suffix sign-count times
its residual. Fractional interpolation followed by (4)
and the fragment \(I^k\) bounds yields a convergent
geometric sum in k,j, uniformly in q by taking e small.
When k=0 the extra \(1+y\) is absorbed in the original
exponent room \(3+c<4\).
This proves the ordinary token-end angle quantile at
the **same fixed** \(\gamma\) chosen before the mark.

The sibling virtual-mask estimate extends as in the
separate angle note. Sparse eligible token positions have
at most \(1+j/L\) opportunities in j complete following
tokens. Thus \(\Lambda^{1+j/L}\) extra sign choices are
absorbed by (4). If the first signed contribution is
virtual-leading, its bounded pinned-swap strip estimate
is integrated over the whole token and needs no scanned
partial prefix; if it is actual-leading the same fragment
occupation step applies. Choosing L after the chart makes
the extra failures arbitrarily small before selecting the
letter length. As before reject terminal failures but merely
skip failed intermediate opportunities.

The two-ended directed head sums have the same bounds:
start from either end, with j whole tokens and k heads
in the partial token. For forward sums, integrate the
unfinished part by the remaining-threshold version of
(2), leaving (4) for complete measured tokens and \(I^k\)
for measured heads. For backward sums, use the occupation
interval \(1+y_{\rm last}\) as for angular scanning.
Remove \(u_h<e^{-H_0-e(k+jT)}\) by its raw tail before
bounding either \(u_h^{-1}\) or \(t_h^{-1}\) (\(t_h>u_h\)).
This gives constant high-mass envelopes for both ordinary
end sums and whole-letter contraction, independent of
q. For a replacement-robust \(J\)-product, use whole
token envelope \(\max(J({\rm token}),b_{\rm std})\) at
each opportunity; its fractional integral is at most
\(Ce^{-\beta T}+b_{\rm std}^\lambda C_1\). The standardized
chart must have \(b_{\rm std}\ll1\). Between decoded
nonoverlapping opportunities the power-decay cut tests
from the angular proof then hold. If a signed b-product
changes by a fixed mark-dependent log cost per substituted
token, sparseness pays that logarithmic **drift** cost
by enlarging the spacing. This is not a proof about an
arbitrary unpaid physical old-low ledger.

## 4. Common marked letters, and how to join K of them

One way to implement the angular seam at no q-dependent
price is to require the **first head inside the next letter**
to be a cheap prime in a fixed normalized interval below
\(\gamma/4\), of residual v above q. Complete its first
q-token by an ordinary \((q/v)\)-token, not by treating
that prime as a whole token. The remaining-threshold
partition has mass at least one and end-good fraction
uniform by the preceding proof. Its internal prefix coupling
from the cheap root is bounded; then attach remaining
q-tokens using §2. Thus the initial shield event has a
uniform positive Gibbs fraction. The \(\gamma\)-angle
test on each letter's end plus the next letter's first shield
gives the strong signed gap across a seam, inductively,
including all sibling virtual modes. The first-head shield
also has its actual mandatory half. This leaves a fixed
angular and coupon seam factor, independent of r and q.

There is an ordering trap in the shield conditioning. Do
**not** divide the unconditional angular error by the raw
probability of the shield, since its interval shrinks with
\(\gamma\). Instead fix its v, normalize after it, and use
the whole proof with one initial threshold \(q/v\) and the
remaining thresholds q. The same bounds hold uniformly:
the initial-factor proofs use (1),(2) for any sufficiently
small threshold, and joining that first token to the later
tokens uses §2; both \(T\) and \(T+\log v\) can be made
large after \(\gamma\) is chosen. The shield's own cross
price is bounded uniformly for \(v\le.02\), so its raw
mass cancels on conditioning. Its own nonzero sign
dominates all later atoms, so angular failure is entirely
in the normalized remainder. This proves the conditional
angular and prefix-marginal estimates with constants
independent of the raw shield probability.

Choose a sparse list of disjoint candidate **pairs** of tokens
in the long letter. At each pair the first token can be the
rare one-head incoming reset with \(u_{\rm in}\ll q\), and
the second is the marked same-output token. Its tiny raw
mass belongs to the marked-event probability, not the fixed
seam factor. The current marked fibre conditions on the same
incoming reset on both sides. The q-token prefix/suffix
bank extraction is now the ordinary common-fibre argument
with (3), uniform two-ended reserves, and the same-absolute-
output marked comparison. In a fixed raw-positive patch of
template/exit parameters, the marked lower on good prefixes
and suffix bank is \(a_r Z_l^{(q)}Z_m^{(q)}\), \(a_r>0\);
the upper on the whole relevant fibre uses its own bounded
same-output ratio. For an additional finite-letter deletion
of at most \(\eta Z_n^{(q)}\), the total size of prefix/
parameter contexts losing half their individual reference
is \(O_r(\eta)\) by Fubini/Markov and (3), summing the fixed
siblings. The active patch must be a function of the already
observed prefix and current raw template/window, not the
realized future. An arbitrary later clipping that is not
covered by that argument is not justified.

The prefix marginal of the full length-n Gibbs law is
bounded by a fixed multiple of its standalone prefix law,
uniformly in the position, by (3), and in the shielded
bank by the mixed-threshold comparison just given. Hence
at most a small expected fraction of
candidate prefixes fail their reserves/common patch;
Markov controls their number. On each remaining prefix
the nominal two-token mark has conditional probability at
least a fixed \(a'_r>0\), using the good suffix lower and
the full suffix partition upper. The indicators are
adapted at the ends of the disjoint pairs, even though the
head counts are variable. Azuma gives linearly many marks,
with probability at least a fixed absolute constant when n
is large enough depending on \(a'_r\) and the fixed spacing.
Take rank cut and compact approximation after this n.
The terminal angle, end reserve and drift deletions can be
made smaller than that fixed probability. For rare
context-specific strip deletions take the bound relative
to \(a_r\) using spacing/tolerance, not an extra terminal
reset cost. This separates the choices: fixed seam bounds
and \(\gamma\), then \(G_0\) below, then r and q/mark
parameters, then spacing and n, then the finite menu.

For the scalar additive boost assign to one letter
\[
        B(w)=1+\min(G_0,\epsilon\, \#\text{marks}(w)).
\]
Choose fixed \(G_0\) to beat the uniform good-letter fraction
and ideal seam constants above. Then choose the mark rank,
and only after the eligible mark rate is known take n large
and \(\epsilon=G_0/(c_r n)\) below its local request limit.
The scalar joint weight for K concatenated letters has
\(\prod_{i=1}^K B(w_i)\) and the actual ordinary cross
price; lower-bound that price by a fixed seam factor per
letter. At a current same-output edit the other letters'
nominal geometries and internal additive books are unchanged.
Their factors **cancel** in the aperture. Only the current
letter has multiplicative spread at most \(1+G_0\), not
\((1+G_0)^K\) and not a factor involving \(1/a_r\). Any
remaining earlier cross-price has to be compared by the
local guard bound; a whole-K seam lower is for the total
mass and cannot be inserted into a current conditional
ratio. If a boost or a physical debt on some other letter
is instead defined by the changed current history, this
cancellation must be reproved; it does not follow from
scalar likelihood. Likewise the above is not a replacement
for the separately required signed realization of the
additive vouchers.
