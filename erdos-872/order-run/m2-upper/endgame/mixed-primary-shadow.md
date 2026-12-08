# Mixed scored/shadow preparation and the foreign-stake threshold fork

These results address the gap between M3's unscored Hamming Maker
preparation and a preparation which also pays the original ideal primary
coupons. They do **not** yet prove a strict saving exponent beyond the
full individual-clone crossing. The local theorem below uses explicit
physical pack and signed-collateral hypotheses; the final section says
which parts of these hypotheses still need to be established in the
rolling full-game ledger.

## 1. An anchored scored-and-shadow theorem

Consider a finite phase board \(V\), partitioned into primary cells
\(V_i\). A P move may declare a legal full \(b_i\)-corner box in one cell,
where \(b_i\le b_{\max}\) is fixed. At most one live regular slot is removed
by S on a move. There may also be off-corner physical blockers of boxes.
The primary weight vectors \(w_j(v)\), \(1\le j\le d\), are frozen
throughout this phase, and there are finitely many \(j\).
They can vary arbitrarily between slots.

Use *effective* scores
\[
  p_j(v)=\beta_i w_j(v),\qquad \beta_i=\frac{b_i}{b_i+1},\quad v\in V_i.
\]
If a slot is assigned to P or S, its contribution to the excess above
its individual matched baseline is respectively \(p_j(v)/b_i\) or
\(-p_j(v)\). This formula applies also to signed \(w_j\).

Quantize the finitely many effective score coordinates with mesh
\(\eta\), after scaling each coordinate to its own bounded range.
Partition each cell into the joint level strata of these rounded
coordinates. Within a stratum all rounded scores \(p_j\) are constant.
Quantization changes a phase's primary debt by at most
\(2\eta |V|\) in the corresponding normalized units.

In addition let shadow test \(t\) be any finite family of indexed
edges \(\mathcal E_t\subseteq 2^V\) of bounded size \(h_t\), with
multiplicity permitted. Let \(d_t(v)\) upper-bound the initial degree,
and suppose the pair codegree satisfies
\[
  \Delta_t(u,v)\le\gamma_t(d_t(u)+d_t(v)),\qquad u\ne v.
\]
For a partial ownership \(P,S,U\) set
\[
  \Phi_t=\sum_{e\in\mathcal E_t,\ e\cap S=\varnothing}
                   2^{-|e\cap U|}.
\]
Tests may carry arbitrary positive priors and may be pruned when their
deterministic prerequisite fails, as in M3's stopped shadow theorem.

### The necessary pack hypothesis

For each stratum \(R\subseteq V_i\), suppose that any subset
\(F\subseteq R\) of size at least \(H_i\) contains a full \(b_i\)-box
whose required physical lower guards are valid at phase start, and
which avoids every **off-corner** S blocker throughout this phase.
This statement concerns the fixed history of S blockers of the
phase; it does not ask that the corners stay live after any of them
has been drafted. The proof will use a box at the first draft/retirement
of one of its corners.

This hypothesis holds for ordinary product boxes when a robust
positive-density family of statically guarded boxes exists in every
such set and all later non-corner blockers have a strictly larger
cost with a uniform hypergeometric incidence bound. For example
if \(|F|\ge\kappa |V_i|\), raw independent boxes have probability at
least \(\kappa^{b_i}\), collisions cost \(o(1)\), and
\(O(N^c\operatorname{polylog}N)\) higher-cost S attacks of fixed
positive gap cost \(o(1)\). The lower guards must include repeated-bin
projections, not merely ordinary proper divisors of skinny slots.

An instantaneous statement that every sufficiently large *currently
live* set has some box is not automatically this hypothesis: later
off-corner attacks can block that box before any of its failed anchors
is attempted. A physical application must establish the permanent
clean-family property above or separately account for these new
blockers. We do not silently use the stopped affine test theorem to
assert such a property for retrospectively pruned sets.

### Greedy anchored rule and the retirement bound

For every test \(a\) use a positive exponential price \(W_a\).
For primary test \(j\) the one-anchor marginal is \(p_j(v)\).
For shadow \(t\) use the true current marginal
\[
  a_t(v)=\sum_{e\ni v,\ e\cap S=\varnothing}2^{-|e\cap U|}.
\]
At a P turn maximize
\(\sum_j W_j\lambda_jp_j(v)+\sum_t W_t\lambda_t a_t(v)\)
over currently unassigned anchors. If the maximizing anchor cannot
extend to a full clean box within its own static stratum, retire it
as an exceptional virtual S deletion, update prices, and try again
without consuming a physical turn. Otherwise take such a box.

In each stratum fewer than \(H_i\) anchors can ever retire as failures.
If the failed set contained a globally clean box, take the earliest
retired corner of that particular box. All its other corners were
still live and unretired then: each remains available until its own
later retirement. The box avoids all off-corner blockers, so the
anchor was extendible, contradiction. The pack hypothesis applies
to the failed set even though its future value was not known online.
Thus there is no need to freeze changing shadow marginals in epochs.
In particular one avoids the incompatible scale requirement that an
epoch be longer than a dense-set threshold yet shorter than the
inverse relative codegree.

For signed primary scores the following is the same optional-ghost
interface already required by M3: if S passes and the maximal
combined anchor marginal is negative, we may assign one still
unassigned vertex as a virtual S ghost. Otherwise the pass has
marginal zero. A virtual ghost is never used as a declared primary
P capture. Extra physical captures must be harmless (nonnegative,
optional to declare, or paid separately). Arbitrary compulsory
negative collateral is **not** justified by this rule. The theorem
with nonnegative scores does not need this extra ghost hypothesis.

### Multiplicative proof

For primary test \(j\), rounded debt is
\[
 D_j=\sum_{v\in S}p_j(v)-\sum_i\frac1{b_i}
                            \sum_{v\in P\cap V_i}p_j(v).
\]
For shadow \(t\), debt is \(\Phi_t(0)-\Phi_t\).
Choose positive priors \(\pi_a\) with sum at most one. For all tests
take \(W_a=\pi_a\exp(\lambda_a D_a-\text{reserves})\). Choose
\(\lambda_j\max|p_j|\le1/4\) and
\(\lambda_t\max d_t\le1/4\).

In a paired step P selects a full box \(X\) with anchor \(u\);
then S selects a regular unowned \(v\), or passes. Freeze all
prices and anchor marginals before P's choice. The true primary gain
of a full box is exactly its anchor's rounded score, because all
the corners have the same vector \(p_j\).
The true shadow gain is at least \(a_t(u)\).
The following S loss in test \(t\) is at most
\[
  a_t(v)+\sum_{x\in X}\Delta_t(x,v).
\]
Indeed only edges through a selected corner can increase weight,
and each such edge's increase is at most one. Let
\[
 s_j=\lambda_j(p_j(v)-p_j(u)),\qquad
 s_t=\lambda_t(a_t(v)-a_t(u)).
\]
Use zero marginals for a pass, or its allowed ghost comparator.
The maximal anchor rule gives \(\sum_a W_a s_a\le0\).
All \(|s_a|\le1/2\).

Reserve for every regularly touched vertex \(v\) the following:
\[
\begin{array}{ll}
 j: & 2\lambda_j^2|p_j(v)|^2,\\[2pt]
 t: & \lambda_t b_{\max}\gamma_t d_t(v)
                           +2\lambda_t^2 d_t(v)^2.
\end{array}
\]
For shadow \(t\) the linear reserve of the \(X\cup\{v\}\)
touches pays the displayed codegree term, since
\(\sum_{x\in X}\Delta_t(x,v)\le
\gamma_t(\sum_{x\in X}d_t(x)+b_{\max}d_t(v))\).
The quadratic reserves on the anchor and comparator alone pay
\(s_a^2\). Thus \(W_a'\le W_a e^{s_a-s_a^2}\le W_a(1+s_a)\).
Summing proves the total price cannot increase. If a test is pruned
between paired moves its ending price is zero and its old bound
\(W_a(1+s_a)\) is nonnegative. Extra harmless captures can be
credited after the paired comparison. For shadow potential this
is valid even when the captures were physical before S's move:
edges killed by the S comparator contribute zero either way,
while every surviving edge's weight only increases. For primary
debt positive extra scores only help.

An exceptional deletion (including failed retirement or a starter
boundary) costs at most \(d_t(v)\) in shadow potential and at most
\(|p_j(v)|\) in primary debt. Add these reserves at the actual
exception. They also never increase total price. One unmatched
ending P move or final ghost boundary costs at most the largest
primary score if needed and has nonnegative shadow gain.

At closure every unretired vertex is assigned, so \(\Phi_t\)
counts fully P-owned edges. For a surviving test,
\[
\begin{split}
D_j &\le \frac{\log(1/\pi_j)}{\lambda_j}
       +2\lambda_j\sum_v|p_j(v)|^2
       +\sum_{v\in E_{\rm exc}}|p_j(v)|,\\
\Phi_t &\ge \Phi_t(0)
       -\frac{\log(1/\pi_t)}{\lambda_t}
       -b_{\max}\gamma_t\sum_v d_t(v)
       -2\lambda_t\sum_v d_t(v)^2
       -\sum_{v\in E_{\rm exc}}d_t(v).
\end{split}
\]
Add quantization error in the original primary units.
This proves both the original ideal weighted lower and Maker's
positive-density conclusion in the same turns, rather than
paying a separate unscored preparation sweep.

For product Hamming tests in a nominal band, each type has order
\(M_c\) comparable slots, \(d_t^{\max}=O(|\mathcal E_t|/M_c)\),
\(\sum d_t\le O(h_t|\mathcal E_t|)\), and
\(\gamma_t=O(1/\min m_\ell)\). Choose the finite quantization
mesh and \(H_i/|V_i|\) small, then \(\lambda_t d_t^{\max}\)
small, then \(N\) large. If all thresholds shrink with \(N\)
slowly the errors are \(o(|\mathcal E_t|)\); fixed tiny thresholds
also allow an arbitrarily small fixed fraction error. A polynomial
dictionary of test names is harmless if its local free-slot scale
dominates its logarithmic size and exceptional degree sums are
small. This is not a guarantee for arbitrary future-history chosen
test families.

## 2. A high-cutoff fork which pays arbitrary positive excess weights

Suppose we have one nominal Hamming band and a positive-density
reservoir \(G\) of actual joint donors. Every required lower
generator of a donor in \(G\) is already physically down. Each donor
projects to one slot in each of \(q\) distinguished marked types,
all of individual capacity \(B\). Their effective *original* stakes
obey
\[
   0<p_0\le p(v)\le p_1,\qquad p_1<q p_0/B .
\]
The reservoir has uniform ambient product marginals at each
same-cost projection, of largest degree \(O(|\Omega|/M)\);
\(G\) itself can be an arbitrary correlated subset of raw product
stock \(\Omega\), of fixed positive density. Several other same-cost
types may divide a joint donor; include **every** such projection
as a possible blocker, not just the marked signatures. The number
per joint donor is at most a fixed \(D\). All other dangerous
generators have fixed positive nominal cost gap, and their union
incidence on \(O(M\operatorname{polylog}N)\) turns is \(o(1)\).
Assume the primary pack hypothesis of section 1, at this band and
for its arbitrary survivor sets, with errors small compared with
marked \(p_0 M\). This includes the exact signed-collateral interface
if using signed weights (or the simpler nonnegative case).

**No upper cap is imposed on the original stakes of the other
slots.** In particular high-stake foreign blockers may be present.
We do not drop their ideal baseline.

Choose numbers \(p_1<A_-<A_+<q p_0/B\).
For a uniformly random cutoff \(A\in[A_-,A_+]\) and a fixed
donor, the probability that any of its at most \(D\) same-cost
blocker stakes lies in \((A-\delta,A]\) is at most
\(D\delta/(A_+-A_-)\). Choose \(\delta>0\) so small that this
is less than \(1/2\) and \(\delta<A_--p_1\).
By averaging, choose a deterministic \(A\) and retain at least
half of \(G\) for which every blocker projection has either
stake \(>A\) or stake \(\le A-\delta\).

### High phase

Process all stakes \(p>A\) first by full dedicated boxes,
with primary test \(p-A\) and an additional shadow test:
for each retained joint donor the test edge is the set of
**its high same-cost blocker projections**. The distinguished
marked projections are not high, by hypothesis. The test edge
size is at most \(D\); empty edges are allowed. Ambient
degree/codegree bounds are the ordinary Hamming product bounds,
including for other same-cost compositions. Apply section 1.
It preserves a subfamily of density at least
\(2^{-D}|G|/(4|\Omega|)>0\) with all high blockers P-down,
while paying the primary excess \(p-A\) with arbitrarily small
error. We do not prune this shadow for low attacks; those are
accounted separately below. The existence of a bad low projection
does not prevent a distinct equal-cost high projection from being
physically downed.

Each real P high-box turn earns \(A\) plus its excess score,
in effective primary surplus units. Every S high hit costs
\(A\) plus its excess score. Each S nonhigh hit or filler turn
costs at most \(A\), and every such hit capable of spoiling
a retained donor costs at most \(A-\delta\) (or zero for a
pure unscored filler).
Since the number of S turns exceeds the P-turn count by at
most one, the total high-phase surplus above the baseline of
all resolved slots obeys
\[
 \operatorname{gain}_{\rm high}\ \ge\
       \delta\,n_{\rm low\,S\ spoiler}
       + (p_0/B)\,n_{\rm incidental\ marked\,P\ capture}
       -A-\operatorname{error}.
\]
Retired high slots are charged their full potential loss in
the error, and a high guard vertex which retires is a failed
shadow vertex. In the displayed inequality the two spoiler
counts refer only to actual distinct harmful equal-cost slots,
not the number of donor incidences. Other harmless P collateral
is favorable. If P physically downs a whole joint donor,
it has necessarily downed its marked divisors.

Consequently either this phase already earns a positive
constant multiple of \(p_0M\) (if the spoiler count is a
sufficiently small but fixed positive fraction of \(M\)),
or only a small raw fraction of donor stock is spoiled by
these attacks, by the uniform marginal bound. In the latter
case retain a fixed positive density of donors with all high
blockers P-down and the \(q\) marked slots still live. Strictly
higher-cost attacks exclude \(o(1)\) of raw stock. There is
no uncharged high-stake blocker left in the reservoir.

### Low burst and fallback

All unresolved declared primary stakes are now at most \(A\),
apart from charged high retirements. On each of a small
positive fraction of \(M\) P moves, an intact retained joint
donor is still available: one S hit/preemption removes only
\(O(|\Omega|/M)\) raw candidates, and the higher-cost union
error is \(o(1)\).
Such a P move earns effective marked surplus at least
\(q p_0/B\), while the following S hit costs at most \(A\).
Each pair has strictly positive excess. Dedicated weighted
fallback on every unresolved primary cell then pays the
individual baseline to any prescribed small error. If the high
phase already delivered the gain, just use fallback without
the burst. Either branch gives a strict positive surplus over
the **entire** original primary band baseline, not only the
marked or clipped portion of its stake.

This handles the case in which large foreign weights are
disjoint from good donor-ready marked supports: they can be
processed first, and attempts to use low blockers to spoil
the ready supports then either earn primary surplus or fail.
It also handles large foreign weights *on unmarked blocker
projections* via the mixed high shadow. Merely clipping and
not processing the high excess would be incorrect.

### Dyadic tranching removes the need for comparability of all marks

Suppose instead a ready donor family has \(Q\) marked
projections of cap \(B\) with original stakes in
\([p_*,p^*]\), \(p_*>0\), and arbitrary ratios or permutations
within this interval. Divide the interval into
\[
   L=1+\left\lceil\log_2(p^*/p_*)\right\rceil
\]
dyadic tranches. Each donor has at least \(Q/L\) marks in one
tranche. If \(Q/L>4B\), choose for each donor its tranche and a
subset of at least \(3B\) such signatures. These are finitely
many choices independent of \(N\); a fixed choice leaves a
positive-density subfamily. Its selected marks have ratio at
most two and \(q/B\ge3\), so the threshold fork applies. Treat
every other signature, including other marked signatures, as
an ordinary potential blocker. This needs only a bound on
**logarithmic** stake spread, not a ratio below \(Q/B\).

By contrast without a positive lower reference the conclusion
is false in general. Geometric stakes on the signatures
(hour-7 `weight-and-code-obstructions.md` and hour-8
`full-top-color.md`) make every mixed donor's score at most
\(B\) times the highest live stake. S takes that highest live
slot, giving the matched weighted value asymptotically even on
a clean joint stock. Clipping these stakes could create an
illusory comparable tranche without paying the discarded
excess. The exact small diagnostic below gives this failure
even with all donors initially clean.

## 3. A conditional way to force the positive marked reference

There is a way to avoid requiring a *large* Maker density or
uniform per-fibre survival if the earlier primary cash and
shadow preparation can be attached to one common chronology.

Pin the proposed below-half mark \(d\mid E\), with
\(\sum E=t<1/2\), majority filler \(d>1/2\), and tiny trailing
residual \(u\). There may be a tiny incoming reset \(v\) just
before this parent. For each concrete marked skinny \(x\),
assign a nonnegative **nominal marked-fibre** reference \(a_x\)
from the prescribed marked continuation completions with their
fixed nominal future weights. Assume \(a_{\min}\le a_x\le
a_{\max}\), with \(a_{\max}/a_{\min}\) a fixed bound, and let
\(W_{\rm mark}=\sum_x a_x\). The scores at the actual band
also include all foreign continuation terms; those are not
dropped.

Distinguish earlier predicates which affect just the pinned
skinny/eligibility from earlier predicates which involve
completion variables (the label of \(d\), or an unpinned
outgoing tail atom). The first kind is included in the
ordinary Hamming lower guards. An actual S hit there excludes
the skinny from the ready family, rather than creating a bad
conditional fibre on a retained skinny. For the second kind
introduce an auxiliary primary score at each earlier scored
stage: the frozen nominal marked-terminal weight affected by
its slots. Use the joint strata of the original primary
score and this auxiliary score in section 1, in addition
to the Hamming shadow. The new score is *not* a replacement of
the original signed ledger. It is a separate lower test.

If the actual physical partial losses route to those stages,
their total loss in nominal marked-fibre units is at most
\[
   \sum_{\text{marked tags }z}a(z)
          \sum_{\text{earlier partial predicates on }z}
                           (1-\beta_\mathrm{predicate})
   +\operatorname{errors}.
\]
Indeed each stage guarantees its auxiliary retained weight at
the prescribed individual coupon; count all auxiliary S losses
in frozen upper weights, which also bounds actual newly killed
tags even with overlap. Earlier predicates not affecting the
completion variables have no such auxiliary expense.

### Analytic upper bound for the partial ideal pre-bill

At fixed bounded head rank \(K\), compact menu and positive
minimum normalized head atom \(a\), every exterior support
of degree \(k\) omits an atom of size at least \(a\).
Allocate that much spare capacity among the selected atoms.
Its integer offer obeys
\[
  1/b_E\le (k/a)^k\prod_{i\in E}x_i.
\]
The absolute chronological atoms have geometric envelope
\(x_n\le 2q^n,\ q=2^{-1/K}\) at a normalized parent. Their
elementary symmetric sum of degree \(k\) is at most
\[
   A_{K,k}=\frac{2^k q^{k(k+1)/2}}
                    {\prod_{\ell=1}^k(1-q^\ell)} .
\]
The denominator stays bounded away from zero with fixed \(K\).
Marking any set of atoms of total mass \(m\), charge each
support that meets it to one marked factor. This yields a sum
of offers at most \(C_{K,a}m\), with finite
\[
   C_{K,a}=\sum_{k\ge1}(k/a)^k A_{K,k-1}.
\]
Use \(1-\beta\le1/b\). Within the current parent's before-\(t\)
stage, \(d>t\) cannot appear in an earlier exterior support.
Thus only the tiny outgoing tail \(u\) contributes partial
mask costs there. In an earlier ancestor the entire window
lies after the incoming reset \(v\), in normalized mass at
most \(v2^{-\mathrm{distance}}\). Summing over ancestors gives
the uniform partial ideal pre-bill bound
\[
                  C_{K,a}(u+2v).
\]
This bound does not use a uniform lower bound on \(u\) or \(v\).
It does require keeping the other compact head atoms bounded
below; an immediate pre-mark prime root permits arbitrarily
small \(v\) without violating that condition.

### Filtering the bad fibres out of the ready reservoir

Suppose the mixed Hamming preparation protects a donor density
\(\rho>0\) while paying the original primary baseline, and the
partial-loss bound, including its physical error, is
\(\epsilon W_{\rm mark}\).
At most \(2\epsilon W_{\rm mark}/a_{\min}\) marked slots
then lose more than half their nominal marked-fibre weight.
The probability a uniform ambient joint donor meets one
of them is at most
\[
  \frac{2\epsilon W_{\rm mark}}{a_{\min}M_*},
\]
where \(M_*\) is the minimum marked rectangle size.
As \(W_{\rm mark}=O(a_{\max} Q M_*)\) for fixed comparable
rectangles, choose \(\epsilon\) small enough after \(\rho\)
and \(Q\) to make this less than \(\rho/2\). Then by taking
the resets \(u,v\) sufficiently small and physical errors
smaller still, a positive-density ready family has a true
positive marked contribution at every one of its fibres.
This uses an aggregate marked test, not arbitrary adaptive
per-fibre clone-rate discrepancy.

This inference gives a lower reference for the **marked
positive component**. For the actual total effective signed
stake it also needs a bound on negative foreign cancellation.
For example, if the sum of the negative foreign magnitudes
over all marked slots is smaller than another
\(\epsilon W_{\rm mark}\), apply the same Markov filter and
obtain actual total reference at least \(a_{\min}/4\).
Arbitrary negative foreign contributions can otherwise cancel
the positive marked component, even without any actual loss
of that component. Optional ghost treatment of a negative
*total* stake does not prove this reference for nearly
cancelled positive totals.

## 4. Integrated upper stakes and output synchronization

M3 `round-09-foreign-future.md` gives a future log-coupon
lower comparison of the foreign list with the marked reference.
Its stated additive \(O(r^{2802})\) loss is already compatible
with dyadic tranching if it bounds the log of the **integrated**
stake ratio. An elementary sharpening of its polynomial-loss
branch is also possible. When the smallest forced foreign
atom \(b>.01r\), only marked subsets of size \(k\le2802\)
are omitted. For sufficiently large \(r\) and each such subset
with its costs at most 37,
\[
 b_S(28r)\ge
    \prod_{x\in S}\left\lfloor\frac{28r}{k x}\right\rfloor
 \ge \left(\frac{28r}{74k}\right)^k.
\]
Thus their total log-coupon bill is bounded by
\[
   \sum_{k=0}^{2802}\frac{(74k/28)^k}{k!},
\]
with the \(k=0\) term interpreted as 1; a constant independent
of \(r\). The other branches of that theorem already pay the
cut loss in their own comparison. Subject to that proof, this
replaces the polynomial additive log loss by an absolute
constant (extremely large, but fixed before \(r\)).
Neither estimate alone bounds a physical signed fibre.

One useful raw integration bound applies if the **same**
outer parent and final absolute residual slab are synchronized
for all contributing foreign completions, as might be possible
using the common macro cutoff. Pin \(E\), and let final
normalized residual \(U\in[u,Cu]\), with fixed \(C\), small
positive \(u\), and at most \(K_f\) foreign atoms in each
completion. Their total is \(1-t-U\). Some foreign atom has
size at least \((1-t-Cu)/K_f\); integrate out such a largest
atom using the mass constraint at each fixed U. In a canonical
word all other atoms are at least its final residual U.
The raw density of the remaining foreign factors is bounded
by at most \(K_f-1\) factors' \(\int_U^1 dx/x\).
Summing the ranks and choices of largest factor gives
\[
\text{raw foreign fibre} \le
 C_{K_f,t,C}\,(1+\log(1/u))^{K_f-1}
                       \int_u^{Cu} U^{-c}\,dU .
\]
The marked one-majority-filler fibre with same U slab has
raw mass comparable to the last integral. Thus the log of
this extra ratio is only
\(O(K_f\log(1+\log(1/u))+\log C_{K_f,t,C})\).
For example if \(\log(1/\rho)=\exp(O(r))\) and resets are a
fixed power of \(\rho\), the logarithmic cost of synchronization
is \(O(K_f r)\), not \(\exp(O(r))\). Combined with the future
energy comparison this is compatible with \(Q/B\) exponentially
large if total relevant foreign arity and other constants have
the corresponding growth control.

The raw marked lower bound also permits a genuinely interior
mark. Fix a compact positive-volume trailing normalized word
patch, of residual product \(R_{\rm tail}\) bounded above and
below by positive constants. Denote the outgoing residual of
the mark by \(s\). At pinned \(E\), its majority factor is
\(d=1-t-s\), and the final macro residual is \(U=s R_{\rm tail}\).
The triangular coordinate change in the tail leaves its
\(\prod d\widehat x_i/\widehat x_i\) density unchanged. For
fixed trailing shape, \(ds=dU/R_{\rm tail}\). Integrate
\[
    U^{-c}\frac{dU}{dR_{\rm tail}}
                          \prod_i d\widehat x_i/\widehat x_i
\]
on a fixed U slab and the fixed trailing patch. Allow the
mark's outgoing interval to contain those values of
\(U/R_{\rm tail}\) (a fixed multiplicative range). This yields
the same lower bound \(c_{\rm patch}\int U^{-c}dU\) uniformly
as \(s\to0\). Thus synchronizing the *macro* output does not
force the mark to be the terminal pair of heads; it also
does not by itself provide the analytic positive-surplus
macro or bounds on how its constants grow.

This bound does **not** apply to foreign completions with free,
unsynchronized output residuals. Integrating such fibres over
larger U could cost a power of \(1/u\) relative to a tiny fixed
marked slab. Nor does the canonical-coordinate integral itself
include the arbitrary inherited low inventory or signed
prebooks in the actual game.

## 5. What remains to establish for the full M3 fork

* Establish the global clean-box hypothesis of section 1 for
  primary strata and future failed-anchor families in the
  actual intertwined M3 rolling frontier. Early repeated-bin
  guards, higher-cost generators, and tests pruned by genuine
  attacks all need their physical accounting. Pointwise live
  top-set pack existence is not enough as a bare abstraction.
* Show the auxiliary partial marked test routes every actual
  completion-dependent loss through the old chronology at
  known frozen weights, including far filters and old-low
  charges. The analytic bound \(C(u+2v)\) covers ideal exterior
  masks, not unpriced physical collateral or a duplicated cash
  term. Resolve negative foreign cancellation or bound its
  aggregate mass before using the positive marked reference.
* Obtain a genuine integrated upper bound on the actual
  remaining prospective stakes of the same physical slots.
  Output synchronization, the number of foreign atoms, and
  inherited low inventory matter. The parameter ordering
  must let the dyadic count \(L\) satisfy \(Q/L>4B\) while also
  obtaining an analytic positive-surplus macro after the mark
  is inserted. One cannot choose a late-arising enormous
  menu or fibre spread and then cite the exponential Hamming
  ratio without checking that inequality.

These precisely separate the mixed primary-shadow improvement
and high-foreign threshold fork from the unresolved global
reachability and full signed-equilibrium step. No strategy
against fixed or adaptive S has been asserted from empty
without these additional physical hypotheses.

## Exact finite diagnostics

`check_mixed_fork.py` gives:

* exhaustive rational checks of the anchored full-box marginal
  comparisons and the extra box-vs-S codegree term, including two
  primary coordinates and two independent shadow tests;
* exhaustive retirement checks for all static pair-box families on
  five vertices;
* a small local product game with 18 marked unit stakes and six
  unmarked high-stake guard slots of weight 20; with B=2, a joint
  low donor becomes available once a high guard is P-owned, and S
  has persistent off-target blocker moves. The exact minimax is
  93 for either starter rather than the full weighted matched 92;
* a geometric-stake comparison on 18 slots of weights 4,2,1
  by color, all joint donors initially ready: S-first value is
  exactly its matched baseline 28, whereas clipping all weights to 1
  changes the game and creates the familiar strict 13 versus 12.

The small games are explicitly surrogates, not new arithmetic
realizations. The fully physical preparation in the prior
`ordered-hamming.md` provides the ready-product example and
illustrates the lower/higher blocker distinctions.
