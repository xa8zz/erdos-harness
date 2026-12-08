# Beyond two highs: fixed cutoff, triangular masks, and a restart test

**Scope.** `round-04-two-block.md` proves the strict two-thirds result.
This note is the next proposed mechanism; it does **not** prove `.65`
or `5/8` for the game. In particular the finite-dimensional pressure
with coupons grouped by first omitted high and the one grouped by
smallest present pivot are different.

## Separate high from low once per block, not by guessing every rank

Fix small `τ` before `n→∞`. At a physical log budget `X`, allow a
variable-length prefix of canonical descending majority primes, each
of log at least `(1+δ)τX`, followed by total tail log `A≤(1−δ)τX`.
The number of highs is bounded in terms of `τ`. A prime cannot act as
a high for one extension and a low for another. Continuing a pure
path until it jumps over the cutoff may discard a transition near the
boundary; one must control its mass, not assume every path jumps far
enough. This is one boundary event for a block having order
`log(1/τ)` ranks on a typical fixed-ratio path.

**Named dependency charge (conditional scheduling lemma).** Suppose
an S attack prematurely spoils one named high tuple of support `U`
because a proper high context `I⊊U` is unfinished. If this hit can
be routed to *advance one distinct required work item in that exact
proper context*, charge the spoiled tuple to it. A fixed assignment
to `I` has at most `exp(A_max+o(X))` lower-projection work items,
apart from finitely many fixed-arity high group operations. Every
completion of the charged `U` fixes at least one additional named
high prime of log at least `h_min`. Thus its raw target count is at
most `x/(product(I) exp(h_min))`. Sum over named parents by the
harmonic bound and over bounded support choices: the total weighted
count loss is `x exp(A_max−h_min+o(X))`. The strict cutoff gap makes
this negligible. This does not require *all* unrelated single-high
rows to finish before *all* double-high rows; it does require an
actual forced local advancement for every premature charge.

## A fixed pure board with nested pivot groups

At each nonempty high support `U`, outside the still-smaller low
tail, clone only its smallest-log coordinate `i`. Keep every other
participating high label fixed. Use globally aligned groups in the
fine bin of `i` of length `B_U`, with `B_U−1` legal clones at the
current capacity. Choose cuts so the group for `U` refines every
earlier proper group of same minimum; a dyadic length

```
B_U=2^floor(log₂(1+k_U)),    k_U=floor((X−log fixed product)/s_i)
```

has this property up to appropriate strict floor/budget buffers.
On a fixed board, process proper supports before their supersets.
For each fixed row and group exclude one new formal label at most:
on a first S hit to a virgin group, omit one of its attacking labels
and immediately request the other *eligible* labels; on a free
opening make one omission voluntarily. A direct exact one-label hit
and a multi-pivot hit in the same row both count as one. Formal holes
from prehits are separate. Guard all selected viable pivot labels in
this group **together**. It is not enough to have obtained them as
separate singletons.

For a later request, a missing nonpivot high coordinate sends the
attack to an earlier proper support. When the minimum is unchanged,
all its attacking labels lie together in one old group; if every
current corner survived, they were all physically in the same old
guard. If the minimum is missing, there is a thin proper guard.
Thus proper-support moves cannot kill the new request except for a
previously recorded skinny exclusion. No choice across independently
drawn coatom matchings is needed. This is a finite local construction;
entry from a previous block and chronological settlement of these
boards are additional hypotheses.

For a fixed assignment of all *larger* coordinates, every non-suffix
mask with minimum `i` removes at most `1/B_U` of the whole fine bin
of `i`. The row depends on larger coordinates only. Write

```
e_i = Σ_{U: min U=i, U not the full larger suffix} 1/B_U .
```

A near-uniform packet cut uses number of groups/bin size in place
of `1/B_U`. Whatever prior play chose, at least `(1−e_i)m_i`
positions survive *all these formal holes* in that fiber. Count as
zero any profile not admitting positive factors. Different minima
can now be integrated in descending order. The full suffix support
at each `i` has physical capacity one by the canonical majority
condition; draft by sorted adjacent pairs on nonnegative signed row
values, allowing half raw count and half weighted payoff up to the
largest label error. Conditional on the appropriate earlier masks
being known at each such draft, the fresh lower main is

```
             2^(−d) W_low ∏_i (1−e_i).
```

This product is over **pivots**, not over arbitrary masks. With two
same-pivot supports and a group of four, S can omit two different
labels, leaving two rather than `4·(.75)^2`. Nor is this in general
the product obtained by first summing by largest omitted high.
At rank three with off-diagonal prices `a,b,c` arranged triangularly,
the two products are `(1−a)(1−b−c)` and `(1−a−b)(1−c)`; their
difference is `b(a−c)`, of either sign.

## Pressure and old debt: two separate checks

Number high digits from *largest down*. Set `R₀=1`,
`R_j=u_jR_{j−1}`, `x_j=(1−u_j)R_{j−1}`. For fixed pivot `j`, choose
a nonempty set `M` of *omitted larger* digits. The exact unconstrained
aperture in its formal row is

```
1+k_M = 1+floor((1+Σ_{h∈M} x_h/R_{j−1})/(1−u_j)).
```

In an actual proof use interior buffers at capacity jumps. For
`u_h≤T<1/2` one can keep the previous `L` inputs exactly, and bound
the *total* more distant dyadic debit pointwise by

```
   2(1−u_j)/(1−T) · (∏_{h=j−L}^{j−1} 2u_h) · T/(1−2T).
```

Indeed group omissions by the farthest omitted label; there are
`2^(l−1)` choices at distance `l`, and the dyadic debit is at most
twice `x_j/x_{j−l}`. A tighter sufficient scalar state satisfies
`S' = u/(1−u)+2uS` for the past bound. Exploratory midpoint transfer
for the actual per-pivot dyadic union at `c=.65` gives unhalved
pressure about `2.0234` at `T=.475,L=5,12` bins per digit and `2.0044`
at six past digits with eight bins. The above tail was included in
both. These are discretizations, **not** a rigorous sign, and no
cross-block implementation follows just from the pressure.

There is a distinct issue at the *next* restart. If one bounds all
high-only inherited holes by raw low main with none of its later
pure survival factors, `B_new=E_new/W_new` can contain the inverse
of the whole product `∏(1−e_i)`, exponentially large in the block
length. A possible better price is this: when a ban has minimum
high rank `j` (here numbered from smallest up), all coordinates it
fixes are `≥j`. Therefore the branch it can erase at the `j` suffix
draft should cost only the prospective lower main, including
`G_<j=∏_{i<j}(1−e_i)`, before later half-draft discounts. This is
not an attenuation claim for arbitrary low debt. One must show that
auxiliary rows needed by the other lower values can actually be
retained after discarding this branch.

If that selective price is available, at distance `l` below the top
the normalized restart debt is controlled by a bounded factor times
`∏_{h≤l}(2u_h)/g_h`, `g_h=1−e_h`, in descending orientation.
Against a tilted path weight proportional to `∏g_h`, these
denominators cancel: the integral over these first `l` digits now
costs at most `[∫ 2u·u^(−c)du/(1−u)]^l`. A bounded positive
transfer witness controlling the remaining `d−l` steps or a
corresponding stopped Gibbs estimate would therefore give geometric
decay relative to the total pressure, without requiring `2u<g`
pointwise. Both that conditional high-only price and the suitable
stopped, *upper as well as lower*, mass control need proof. A strict
lower eigenvalue sign alone is not a proof of a uniform restart tax.

A complementary proposed improvement handles newly incurred mixed
debts. At a mandatory suffix pivot `i`, voluntarily thin the formally
available labels to `floor((1−e_i)m_i)` positions **before** its sorted
weighted half. Binwise gross lower main then has the stipulated factor
and the post-draft gross count cap is now `g_i/2`, not just `1/2`.
The signed low debt is still subtracted in full before this half. `e_i`
is determined by the larger high assignments, `X` and this fine bin:
its aperture is computed from `X` minus the fixed larger logs, without
knowing the smaller labels. In fact the longest true high prefix inside
any high support is intrinsic: repeatedly remove a descending member
only when it exceeds half the residual. At the first omitted true
majority, no remaining smaller member can pass.

For a mixed support whose *largest omitted* high rank is `l` in
smallest-up indexing, all ranks `>l` are therefore already selected.
Their proposed gross cap includes `∏_{i>l}g_i`. Compared to the full
main this leaves only the **small-end** denominator `∏_{i≤l}g_i`.
There are `2^(l−1)` such supports, and one missing-high aperture price
is proportional to `E_low/s_l`. The resulting normalized bill relative
to `B_low/s₁` has terms bounded, up to a fixed factor, by
`2^l(s₁/s_l)/∏_{i≤l}g_i`. Their small-end survival denominators again
cancel against tilted path mass. A stopping estimate at the cutoff
and executable common stage ordering are still required; no positive
unrestricted `.65` assertion is made.
