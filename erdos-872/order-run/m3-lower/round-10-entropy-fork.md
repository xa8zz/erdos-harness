# Compounding local gains by charging a bad continuation to relative entropy

This is a transfer lemma and a specification of the remaining
physical primitive, not a strict minimax exponent. A linear sum
of one-pass bonuses against the *ordinary* portfolio cannot
by itself repair an exponential pressure deficit at a fixed
rank cutoff.

## A finite lookahead transfer lemma

Let \(\mu\) be the unnormalized positive ordinary finite-word
measure (raw letters, ordinary coupon products, compact/endpoint
restrictions and a common low gross). Fix disjoint windows of
at most \(H\) successive normalized canonical heads. On each
window \(j\) a proposed factor \(s_j(x,y)>0\) is measurable in
the past \(x\) and the letters \(y\) of this window. Past windows
are fully determined before the next one. For a probability
trial law \(q\ll\mu\) let
\({\cal F}_\mu(q)=\int\log(d\mu/dq)\,dq\), with the density on
the support of \(q\). Suppose the following backward construction
is possible.

When treating a prefix \(x\), all **later** window factors are
already fixed as functions of their canonical data. Disintegrate
\(\mu\prod_{k>j}s_k\) at \(x\) and normalize its continuation,
with current multiplier still one. This is the provisional law
\(p_x\); it need not resemble the original Gibbs law everywhere.
Take either an inactive \(s_j=1\) or an active nonconstant
factor that the physical signed portfolio can afford with
these same future stakes. Which case can be chosen must be
decided from the nominal price book; it cannot quietly depend
on an unrecoverable future physical S history.

Assume a measurable set of trial-good prefixes with positive
mean density among the windows. On such an active prefix require
\(\mathbb E_q[\log s_j\mid x]\ge d_1>0\); on such an inactive
prefix require
\[
      D\!\left(q(dy\mid x)\,\|\,p_x(dy)\right)\ge d_2>0.
\]
Here \(dy\) is **only the finite lookahead**, not the unrevealed
rest of the word. On other prefixes one may leave \(s_j=1\)
or require nonnegative conditional mean log factor. Then
\[
 \log\!\int \prod_j s_j\,d\mu
 \ \ge\ {\cal F}_\mu(q)
       +\min(d_1,d_2)\sum_jq(\text{trial-good at }j).
\]
Indeed let \(\Pi=\mu\prod_j s_j/Z\). The identity
\(\log Z={\cal F}_\mu(q)+\mathbb E_q\sum_j\log s_j+
D(q\|\Pi)\) is exact. At an inactive prefix the conditional
window marginal of \(\Pi\) is precisely that of \(p_x\):
all previous factors are fixed by the past, and the current
factor is one. Finite chain rule and data processing charge
all those disjoint window divergences to \(D(q\|\Pi)\) only
once. This proves exponential, not merely additive-in-depth,
gain. No assumption that arbitrary future wagers remain in a
cone of pleasant weight vectors is used.

## Releasing the old pre-band prices without an arity-dependent KL cost

Here is a useful way to check the inactive-prefix alternative.
Use natural logs and \({\cal H}^2(q,p)=\int(\sqrt q-\sqrt p)^2\).
It is at most \(D(q\|p)\). Consequently for a fixed observable
\(0\le f\le L\) of the window,
\[
       |\sqrt{\mathbb E_q f}-\sqrt{\mathbb E_p f}|
                      \le\sqrt{L D(q\|p)} .                       \tag{1}
\]
If ordinary Gibbs tags release a pre-\(t\) factor \(X\) when
their earlier physical coupons are no longer prospective, a
small total-variation error alone does **not** compare the
uncapped \(\mathbb E[X]\). For instance put an arbitrarily
small added probability on one tag with arbitrarily large \(X\).

At an aggressive try, omit dangerous positive tags \(B=\{X>L\}\)
from the *entire local alternative*, including its ordinary
forecast. This loses at most \(p(B)\) of the ordinary normalized
total; it need not pay the much larger **released** stakes of
those tags. This observation requires the right to select a
nonnegative subportfolio **before** that try, not arbitrary
clipping of already-incurred signed liabilities. There is a
second, ordinary policy on the original full tags. The maximum
of these two certified scalar lower values dominates their
half-sum. Thus a paid favorable improvement on clean marked
tags can use a multiplier \(1+\theta\) there and a multiplier
at least \(1/2\), not zero, on the omitted dangerous tags.
The latter cost the trial only \(q(B)\log 2\) in the active
prefix's expected log factor.

Quantitatively suppose ideal released foreign incidence for a
whole normalized core region has trial mean at most \(C_r\),
independent of the eventual rank bound. Then
\(q(B)\le C_r/L\) on this region (include a bounded multiplicity
of tested footprints in the observable if needed). On its safe
part use (1) for \(X\mathbf1_{\rm safe}\), or for that quantity
restricted to any particular measurable set of shapes. If
\(D(q\|p)<b_r/L\), the safe expected released incidence is at
most \((\sqrt{C_r}+\sqrt{b_r})^2\), and
\[
  p(B)\le(\sqrt{q(B)}+\sqrt{b_r/L})^2.
\]
Marked *lower* shape densities can be tested by pushforward
in \(L^1\) when their own required release factors are bounded.
These bounds are on aggregates; obtaining a common parameter
set for all finitely many signatures uses the explicit marginals
of the coupled template, not equality of different conditionings.
Choose \(L\) **after** a fixed marked-mass and physical bonus
margin so \(q(B)\log2\) is smaller than the active expected
log gain and \(p(B)\) is smaller than the available physical
surplus. If the capped comparison instead fails, (1) or
Pinsker gives a strictly positive finite-window \(d_2\). The
small constants may depend on \(r,L,H\); they must not depend
on the subsequent \(R\) if they are to beat the unrestricted
crossing by rank approximation. Extra intrinsically high-rank
prefixes can be put in \(B\) if their trial probability is
also small. For instance small probability under \(q\), not
just a claim of a small omitted raw alphabet, is what matters.

## Why this is an interface, not the physical conclusion

An eligible physical band would need a fixed per-mark surcharge
bankable **against the future surcharges being proposed**, plus
a cap on its total requested marked gross. The priced tranche
and fixed-fiber proofs give tools for that calculation but do
not themselves identify the received signed book with the
canonical continuation marginal. An S-dependent old predicate
can inspect labels of a future mark; predicting canonical
letters in KL does not erase it. The actual pure/mixed router
must also afford the alternative subportfolio and carry real
inherited expenses. Finally the release test detecting failure
must be approximable on a bounded lookahead uniformly in the
*subsequent* rank cutoff. A useful permission is that at bounded
first-three ranks, the ancestor bound on first-incomplete-parent
coupons reaching \(H\) heads later is \(O(2^{r_1+r_2+r_3}2^{-H})\)
independently of all later ranks. This does not estimate arbitrary
realized prices on a filtered history. Without these conditions
the entropy identity remains valid, but has no established
strict physical surcharge to compound.
