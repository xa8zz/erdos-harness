# Signed recent-pivot service gives a strict five-eighths lower exponent

**Both starters.** For some absolute `ε>0` the integer divisibility game
satisfies

```
                  min(L(n),L_S(n)) ≫ n/(log n)^(5/8−ε).
```

This uses the actual τ-cutoff engine from
[`a5b45a1`](round-05-cutoff-game.md) and the physical scale/packet
lemmas, rational sign and iid sewing in M1 commit
[`cde4e2a`](https://github.com/xa8zz/erdos-harness/tree/cde4e2a/erdos-872/order-run/m1-exact):
`round-05-physical-socket.md`, `round-05-affine-packets.md`,
`round-05-gibbs-sewing.md` and `hybrid_pivot_sign.py`.
The new step here is the signed ledger joining those two results;
neither a bare fixed-profile score nor its pressure alone implies
the assertion. This is submitted for independent audit.

## 1. What the physical primitive gives

Index a block of `D` high logs from largest down, with fixed majority
cutoff `U=.495`, fixed but large `C=2^2030` and later a fixed high/low
separator. At a given omission prephase let `Y₀` denote the **log**
of the budget remaining after the already selected mandatory prefix;
this is not the global minimum prime `Y` in the frontier estimates.
For a pure non-prefix row with smallest bin of log `s`, call the
skinny group near if `Y₀/s≤C`, otherwise far. The classification is
common to the physical row, not a guess about its completion. Far
skinny rows use the previous nested dyadic one-hole rule. Near skinny
rows with clone capacity `k≤K=ceil C` have weighted coupon
`χ=k/(k+1)`.

We recall the precise physical input. Under the common ancestry
buffer, a pivot bin at macro entry is tiled by aligned `q²` cells
with `q≈sqrt(R_sep X/s)`, a power of two. The same affine template
in these cells is used throughout the block. Slopes partition into
channels for `2≤k≤K`; linewise permuted disjoint `k`-packets form
`≫_K mq` slots per channel in a bin of `m` labels. Every subset of
`δm` pivots contains a positive fraction of its `k`-packets for
large enough `q`. Any pair of actual labels lies in at most one
line and channel. After the scored skinny stage, earlier physical
rows either store aligned unions of packets along a line if their
node scale exceeds `C₂s`, or run single-packet discrepancy below
that threshold. The remote packet bills `O_K(1/k_f+1/q)` per
fixed row are removed before the finitely many intermediate
eligibility halvings. In each intermediate fixed labelled row,
test every pivot-label subset and intersections of previously
frozen concrete packet statuses. At fixed cutoff their log class
count is `O(m)+O_τ(log n)`, not `O(mq)`. In a later near row every
`δm` individually viable skinny choices then contain an actual legal
common packet; proper larger-coordinate divisors were guarded,
full-row nonsingleton direct hits spoil at most one packet each.
Before activation a harmful hit pays an early skinny; after activation
a hit to its own pending packet work advances that labelled row,
not an unrelated context. See the cited proof for the rowwise
quantifiers, truncations, admissible scale tail and parameter order.

Consequently for **fixed signed slot stakes** in one near row,
P can retain a shadow subset of its skinnies with total at least
`χ` times the signed row total minus
`(δm+O_K(1)) max_x [w_x]_+`: use positive slot parts, choose a
packet in the top `ceil(δm)` live slots, and integrate thresholds.
Skip negative rows/slots as formal losses. Deserving slots are
those carrying at least one tracked original extension and whose
required skinny projections are admissible; zero and negative
slots do not increase the required bound. Every chosen collection
of still viable corners is requested jointly on the actual endpoint
board. The same estimate for a mandatory half uses sorted positive
weights and one maximum per bin, without a `δm` term. We do **not**
claim `χ` of every adaptive subfamily, or an ideal raw intersection
in each later fixed higher fiber.

## 2. Put the far sieve before the first dependent weighted decision

For a completed high profile and pivot rank `j`, let `e_j` be the
sum of the far dyadic hole fractions over all supports with that
minimum. Set `a_j=1−e_j`. Let `p_j` be the product of the near
`χ` coupons with that same minimum (not the mandatory half), and
write `g_j=a_j p_j`. By the uniform remote tail and bounded number
of near masks, `a_j,g_j≥c_C>0` for the signs used here.

For **each pivot bin**, introduce its far filter upon entering the
first prefix for which `Y₀≤C s`; at the root introduce all bins
already satisfying this, and do several newly reached bins in
decreasing-log order. For each possible larger **labelled**
assignment in a target at this node, all far masks for this pivot
were finished at ancestors. Their union deletes at most `e_j m`
formal positions in that larger fiber. Keep a binwise chosen
`a_j m` of those avoiding the union, up to bounded rounding. This
is a target-selection predicate, not an assertion that all these
skinnies have already won their near games. It can depend on the
not-yet-drafted intervening larger identities; no smaller identity
is used.

Before this introduction, every *scored* prior selection predicate
is independent of the actual identity in this pivot bin. Indeed
a prior near predicate involving it would have a minimum **at
most** this log and a node already below `C` times that minimum.
A prior mandatory prefix cannot include it before its own near
activation. A preceding far **filter**, as opposed to an unscored
far guard, has a larger pivot and depends only on that and larger
identities. Unscored physical statuses may of course have changed
which positions the new sieve admits. Consequently exchanging this
pivot through its entire fine bin multiplies current bin-stable
positive gross main by `a_j`, even conditional on the previous
scored predicates. A bin-stable, nonnegative prospective expense
has the same **upper** count cap. An already incurred arbitrary
debt need not receive this discount.

The time order for a single target is well defined: node entry
for its new filters, its omission prephases, and its next mandatory
draft, with its distinct supported skinnies separated on the rolling
frontier by the first-differing-majority gap. A fixed physical row
served for multiple profiles has one microtype; the following
stakes are summed over all contributing targets. The same nominal
profile determines each contributing target's chronological discounts.

## 3. Reserve the top-set errors before they can concentrate

Use all later weighted coupons and mandatory halves as factors on
a remaining signed term. For positive main, use `(1−ω)a_j` at
each still-unintroduced far filter, for a small fixed `ω>0` to be
chosen from the strict surplus. Implement the actual introduction
with `a_j m` positions, **not** the smaller haircut as a purported
raw cap. This releases `ω a_j` of positive gross at the introduction.

Here is an explicit way to use the release. Snapshot the tracked
inventory **immediately before** this pivot's formal far filtering
or the removal of any inherited high-only ban ending at this pivot.
Apply the formal far filter, issue the following budgets from the
saved snapshot including old-ban ghosts, and **only then** clear
the completing high bans. For every possible subsequent scored
near row of this pivot assign an outstanding error budget at its
introduction prefix. Its upper amount is
`O_K(δ)` times the sum of `W(t)` times the positive-main discounts
**after that scored event**, including every later positive
`(1−ω)` haircut, over the saved original terminal inventory
projecting to that proposed row and pivot bin (use a
boundedly expanded shell). It is an irrevocable liability on
that old inventory: it need not shrink or be recaptured when
later slots are abandoned. Release it once when that row's estimate
can be charged, or leave it unused. A row's kinematic prefix and
pivot bin specify a unique introduction prefix. Rows never reached
produce no additional cost.

To verify the bound, a positive slot's signed after-stake is no
greater than its surviving positive gross `Σ W(t) D_after(t)`;
all expenses are negative. For a maximizing slot replace its
pivot by all `m` members of the bin in the pre-filter snapshot.
The introduction-old scored
predicates survive the swap, because none involves that variable.
One can discard **all** subsequent predicates in this upper sum.
The fixed larger part of the charged row is unchanged, and
`D_after` depends on bin profiles, not on the precise pivot
identity. This proves the assigned upper bound on
`(δm+O_K(1))max[w]_+` for that row. Take `n` large so `O_K(1)/m≤δ`.
Even when an individual peak is entirely due to prior adaptive
near winners, there is no swap back through the entire block.

There is a `J_C<∞` independent of total block length `D` with
both following properties for one full target: at most `J_C`
of its near events share one pivot, and between that pivot's
introduction and any one such event at most `J_C` of its scored
events and filters intervene. To see this, the residual starts
at most `C s` and is still at least `s`; the number of intervening
canonical digits is bounded by `O_U(1+log C)`. Any other pivot
newly near while this one is still possible has log at least a
fixed multiple (depending on `C,U`) of `s`; there are only
`O_U(1+log C)` such digits too. All free support subsets of this
bounded list give another fixed bound; larger prefix labels are
fixed, not independent choices. Replacements that do not correspond
to an original supporting terminal are the standard shell error.

Thus `D_after` in an error budget exceeds the positive post-intro
factor of that same target by at most
`[2/((1−ω)c_C)]^J_C`. Sum over all row assignments: every
supporting terminal is charged at most `J_C` times at its pivot
introduction. Choose `δ>0` so small, after `C,ω`, that the whole
assigned budget fits inside the released `ω a_j` times its
original discounted positive gross; `a_j≥c_C` covers the
pre-filter versus post-filter units. This is a per-pivot haircut,
not an assumption that a future arbitrary signed row is flat. The
same argument covers a missing viable set of size below `δm`.

Equivalently the pathwise potential is the discounted signed
tracked stake **minus** outstanding unreleased error budgets.
At an introduction, the bin exchange pays the new liabilities.
At a scored event, the `χ` guarantee on signed slot sums pays
all terms subject to that event after positive-part clipping;
removing its already funded budget covers the allowed additive
loss. Other contexts keep their liabilities. All future weights
are calculable: bin-dependent prospective fees are deterministic,
and actual past bans and physical filters have already occurred.
This construction does not require two-sided discrepancy for
arbitrary skinny cylinders.

## 4. Low book and high-only prices

Carry the nominal prebook for every future mixed queue, as in
`round-05-cutoff-game.md`. Within a fixed mixed row the actual
maximum-price swap changes **only a low pivot**. Thus it preserves
*all* previously tracked high predicates, including choices from
weight-selected near games and far sieves involving unchosen high
labels. On replacing known estimates by actual newly incurred
debts, the familiar per-target upper expense is `(K₀/2)E/s_h`
for each high sub-support whose first omitted high is `h`, for
an absolute mixed-dyadic constant `K₀`. There are `2^(D−h)`
such supports in descending order. Price the row with the
appropriate remaining discounts; no independent selection of
high labels is presumed.

In more detail, both before and after this replacement **all
genuine weighted** `χ` and half events multiply a signed term
by their coupons. Before the mixed fee is incurred its upper
estimate is bin-stable, so earlier far filters multiply it by
their raw `a_j` upper caps. After actual incidence is known one
may conservatively give it no later `a_j` discounts. At the
omission node `h` at least all larger pivots `<h` have already
had their far filters. This proves the upper cost per full
profile, after aggregation,

```
  2^(−D)(K₀/2) E Σ_h 2^(D−h) G_{1:h−1}/s_h,
  G_{l:r}=∏_{j=l}^r g_j .
```

Indeed the product of all near `χ` factors times all previous
raw `a_j` is at most `G_{1:h−1}`. Extra factors below one may be
discarded in this upper price. For labels/masks excluded by an
already known low ban, keep its signed liability; do not filter
the entire future pure target main by an arbitrary low-identity
test. Only proposed skinnies containing a paid projection become
ineligible.

An inherited **high-only** prohibition with smallest residual
high `h` can be removed from the scored terminal set when its
pivot is first filtered. Before that event every earlier scored
slot has minimum larger than this pivot or belongs to a different
row not containing it; it cannot physically require this inhibited
corner. Earlier far structural groups treat it as a paid ghost.
Its removal costs at most the prospective positive main on its
original incidence, not any future negative expense. All later
pivots `>h` have their far introductions at or after that event
(descending order for simultaneous arrivals), and contribute their
positive-main discounts to its price. Use the genuine `χ`/halves
on both sides of the removal and no earlier nonuniform far-sieve
discounts. The conservative block price is therefore at most
`2^(−D) W G_{h+1:D}`. Inherited *low* prices may simply be
retained at `2^(−D)P_i`; ignoring any further discount only
increases this upper charge. These are exactly the two-end
prices of the audited triangular recursion, with the **undiminished**
hybrid `G`. Bounded shell exchanges and early raw errors use the
same estimates as in that recursion. Inside a fixed macro
`q=O_{D,τ,R_sep}(1)`, so the extra packet jobs do not defeat
the frontier census. The fine-bin census still dominates all
fixed local constants as `n→∞`.

## 5. Sew with the real haircut, not a fictitious gross cap

The terminal positive main before mixed expenses is
`2^(−D)W ξG_{1:D}` with `ξ=(1−ω)^D`. The actual upper debt
estimates above use undiminished `G`, not `ξG` on every branch.
For old `z=E/(WA)`, `b_h=2u_h/g_h`, the two-end equations of
`round-05-cutoff-sewing.md` therefore give

```
κ ≤ (K₀/2)z T_D,
z' ≤ [z∏ b_h + S_D]/(ξ−κ),
T_D=Σ_h [u_h/((1−u_h)g_h)]∏_{v>h}b_v,
S_D=Σ_h [2(1−u_h)/g_h]∏_{v<h}b_v.
```

Work under M1's two-sided iid tilted witness at `c=5/8, U=.495`.
The physical scale hybrid has unhalved log surplus strictly over
`log 2`: its verified lower pressure is `2008920526025/10^12>2`;
the proof gives a **strict iid mean log surplus** `η>0`.
`E log b_h<−2`, the stationary `g` is uniformly positive in the
fixed parameters, and `2 E√u<.604`. M1 proves that for all
sufficiently large deterministic interior lengths `d`, a fixed
positive probability event has gross tilted likelihood `≥exp(η₁d)`,
full product `≤exp(−c₁d)`, both `S_d,T_d≤H`, and
`Σ_{j≤d+1}2^j√R_{j−1}≤H` for fixed `η₁,c₁,H>0`. It also puts
the total shrink `R_d` in a range admitting a factor-two slab
at cost `O(d)`. The affine condition allows one fixed external
square constant `R_aff` to make the remote `2^j/q_j` losses tiny
at **all** pivots simultaneously. Choose it after `C₂`; smaller
actual boundary residuals only help. All rank and cell caps are
fixed constants at the eventual fixed `d`.

Set `D=d+1`. Choose `ω` before `δ,C₂,R_aff`, so small that
`−log(1−ω)<min(c₁/2, η₁/[2(1+2(1−c))])`.
Use `Z_D=M₀/ξ` as the incoming *and* outgoing debt cap, with
`M₀` sufficiently large compared with `H+1`. Append the last
digit in `[b ξ²,2b ξ²]` for a fixed sufficiently small `b>0`.
Its finite `g` is uniformly bounded below by `g₀>0` even at
zero. Hence the terminal multiplier is `O(bξ²)`; uniformly
`T_D≤O_H(bξ²)`, `S_D≤H+O(exp(−c₁d))`. For all incoming
`z≤Z_D`, choose `b` so `κ≤ξ/4`, then `d` so
`z∏b_h≤M₀/8`; this gives `z'≤Z_D` from the displayed formula.
The terminal residual also guarantees the boundary separator
`R_aff` by further decreasing the fixed `b`. This step permits
the **honest** mismatch in the discounted main versus upper
cost, rather than silently claiming a `(1−ω)` cap on both.

The iid terminal mass costs a fixed constant times
`ξ^[2(1−c)]`; its likelihood factor is uniformly positive.
The actual restartable tilted mass is consequently at least
`const·exp(η₁d) ξ^[1+2(1−c)]/O(d)>1` for one fixed large `d`.
Choose the cutoff `τ` from the factor-two slab, with a common
high/low separation, as in M1's sewing. Remove tiny neighborhoods
of the finitely many classification/capacity equalities and
retain finite compact interior boxes with strict surplus.
All masks, hard cap counts, and future voucher discounts then
remain bin-stable under shell replacements. Trimming to a common
dyadic square multiple and `(log n)^2` lower bin count still
discards `o(1)` reciprocal mass for these fixed parameters.

Finally the bounded macro increment lets the gain increase
strictly beyond `1−c=3/8`. The usual Mertens renewal over
fixed log-profile boxes, one small-prime-count pigeonhole and
dyadic top prime give the claimed lower exponent in the endpoint
game; its both-starter bridge preserves a strict margin. The
construction does not identify the exact exponent, or assert
ideal simultaneous density in arbitrary conditioned high fibers.
