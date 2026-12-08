# An optional two-high block crosses the one-third gain threshold

**New lower theorem, submitted for independent audit.** For some absolute
`ε>0` and both starters, the divisibility-game length is
`≫ n/(log n)^(2/3−ε)`. This is not an identification of the optimal
exponent. The numerical claim is the exact integer minorant
`1007679383749/10^12 > 1` at gain `b=1/3`, not an estimate of `ε`.
The proof uses a deliberately narrower optional block than a general
fixed-profile restart. It never asks a fixed small-label group to
capture `k/(k+1)` of arbitrary net weight.

## 1. Prefix prices and two admissible transitions

Use the original/expanded thin-bin target families, ascending small-prime
mass and descending suffix tree of [the rank-free proof](round-01-rank-free.md).
At a node `α` write `x=n/product(α)`, `X=log x`. A target has a sorted
prefix of `a` still-lower bin-log sizes, sum `A`. Its constructive main
value is `W`; an inherited skinny prohibition with minimum residual index
`i` has still-lower price `P_i` per target extension containing it. Write

```
Q_i = 2^(a−i+1) P_i,     E=Σ_i Q_i s_i,     B=E/W,      u=A/B.
```

These are targetwise coefficients, not a constant charge per prohibition.
Initialize a one-prime prefix of size `s₁` at `W=1/2,Q₁=1,u=1/2`.
Use `Θ=.199`, `K=2.01`, `J=1.35`. All admissibility constraints use
bin-log endpoints, with the thin-bin/shell errors specified below.

* **Ordinary:** append one high log `h`; set `t=B/h`, require
  `ut=A/h≤Θ`, and take

  ```
  v=1/2 − Kt/[4(1+ut)],     W'=vW,       E'=E+Wh,
  B'/B=(t+1)/(tv),          u'=v(1+ut)/(t+1).
  ```

  The old `P_i` halve; the new high-only prohibition price is `W/2`.
* **Macro:** append two distinct high logs `s<r`, in that order. Put
  `t=B/s, R=r/s`, and require

  ```
  ut=A/s≤Θ,    R≥1.005(1+2ut),       R+ut≤4.995.
  k=floor(1+R+ut−.01)≥2,             χ=k/(1+k).
  c₀=c_s=K/(1+R+ut),                 c_r=J/(1+ut).
  v=χ/4 − (t/8)[c₀+χ(c_s+c_r)],      W'=vW,
  E'=E+Ws+Wr/2,                       d=t+1+R/2,
  B'/B=d/(tv),                        u'=v(1+R+ut)/d.
  ```

  All old `P_i` are divided by **four**, not by `4/χ`; both new
  high-only prohibition prices are `W/4`. Equivalently old `Q_i` are
  unchanged and new `Q_s=W, Q_r=W/2`. No discount of inherited
  nonuniform losses by `χ` is used.

Use only steps with positive `v`, bounded away from zero, and `t` in a
fixed positive compact interval (the finite boxes in §7 suffice).
Then `0<u≤1/2`: for macro use `v≤1/4` and `ut≤t/2` in the displayed
formula; ordinary is immediate. The inter-block gap in bin logs exceeds
five, since `s` or `h≥A/.199`; the internal macro gap is strictly less
than five. Thus every sorted prime list has at most one decomposition.
For every small prime, `log log p` lies between `δ log log n` and
`(1−δ)log log n`; equivalently the primes lie between
`Y=exp((log n)^δ)` and `Z=exp((log n)^(1−δ))`.

## 2. Globally distinct roles at a physical node

For ordinary `X=A+h+O(1+k_tot η)`, for macro
`X=A+s+r+O(1+k_tot η)` where `k_tot=O(log log n)` is total prime
count and `1+η` is the fine bin ratio. Uniformly for large `n`:

* All *lower* products have log `<.1661X`. For ordinary use
  `.199/1.199`; the macro fraction is smaller.
* Macro `s` has log `>.1667X`; `s+A<.499X` since `r≥1.005(s+A)`.
* Macro `r>.501X`; `r+A<.83325X` by `R+ut≤4.995`.
* Ordinary `h>.8339X`. Full macro `s+r>.90X`.

Here `s,r,h` denote the logs themselves. These strict windows hold
across **all** target profiles sharing a node. An `s` label for one
extension cannot be a lower prime or `r` or `h` for another. There is
no global second-profile band restriction outside this optional scheme.

Work in the endpoint board `(D,U)` of M1's
`round-02-endpoint-bridge.md`. P requests any modeled live squarefree
carrier by actually taking a maximal live multiple. The downset thereby
contains the entire request. If the request is already down it is a
virtual move, with no real S turn. P makes no new upset. Additional
unplanned down slots can be ignored. The endpoint bridge, not an
assumption that bare low guards work in the raw game, transfers the
strict exponent back to length. An initial S move is one extra shared
opening reply. The empty root needs no head guard; later roots have
already been requested or are down.

## 3. The physical schedule

Use one shared low-window queue for **all** target patterns, with a
combined nonnegative priority. As in the rank-free proof, a lower
projection is a skinny choice (one prime per occupied bin); its minimum
bin is the only pivot that can be fattened.

1. **Shared prephase.** Cover all nonempty lower projections with
   neither of the macro highs, or without the ordinary high. Pay one
   skinny ban per damaging routed reply. Direct future high hits are
   early spoils.
2. **Small-high phase.** In a macro small bin use
   `k_phys=floor(X/a₊−.005)`, where `a₊=log((1+η)bin_start)`. Split
   its original ordered labels into contiguous groups of `k_phys+1`.
   For bins actually supporting the macro these sizes are `3,…,6`
   eventually (capacity is at most five). Retain at most `k_phys`
   shadow labels per group. On the first hit to a virgin group erase
   one attacking pivot and immediately request the remaining viable
   `k_phys` positions; on a free opening erase one voluntarily. A
   threat naming one `s` and any lower labels may be treated as a
   hit on that single `s` row. With multiple `s` pivots it can only
   affect a future in-group `s`-only carrier if they lie in one group;
   erasing one suffices. Such a move cannot divide a singleton-row
   guard. A cross-group multi-pivot never divides a proposal.

   Keep exactly `k_phys` **formal positions** per group, padding
   with ghosts of zero physical value as needed; never multiply a
   nonexistent, already pre-spoiled, or forbidden ghost into the
   requested carrier. Existing high-only bans/early prehits are
   accounted below even if the shadow happened to retain them.
   Every physically admitted `s` now runs a separate complete
   `{s}`-mixed lower-window queue. A hit to an opened `s` with lower
   pivots gets its own immediate local reply; hits on virgin groups
   give the direct group response above. Exhaust opened row guards
   before leaving this phase. These are independent local one-hit
   boards because a request in a row contains just its one `s`.
3. **Big-high phase.** Compute frozen **signed** values for each `r`
   by summing guaranteed low mains minus all accrued skinny prices
   over actually admitted `s` and original completions. Remove
   banned high pairs, set negative *row* totals to zero, and put
   zero-weight ghosts in ordinary missing positions. In each whole
   fine `r` bin sort the nonnegative weights, pair adjacent positions
   and open at least one side of each pair with positive selected
   value, at most one per pair (if both sides have been prehit,
   debit the earlier spoil). Against an attack to a virgin pair
   open its mate; otherwise open an intact pair when free. No two
   `r` labels must physically share a carrier: the one chosen is a
   singleton. For nonincreasing weights the sum of the lower elements
   of the adjacent pairs is at least half the total minus half the
   maximum, by telescoping. Thus simultaneously obtain a weighted
   half up to one maximum per fine bin and a **gross count cap** of
   half of every bin. A positive row's accrued obligations cannot
   change those of other virgin rows. Each opened `r` carries its
   own complete `{r}`-mixed lower-window queue; route as above.
4. **One final draft.** Jointly draft ordinary roots `h` and full
   macro roots `sr` on their actual nonnegative residual child
   guarantees. A virgin threat costs that one child; a threat on
   an open unfinished child receives its immediate local response.
   A harmful missing-high divisor is protected by the completed
   appropriate low window or contains a paid ban (§4). The role
   windows make ordinary and macro future carriers disjoint in
   their high ancestors. Therefore a remaining relevant S move
   names **one** ordinary high or **both** macro highs; it cannot
   threaten two children. The usual greedy deferred-pass half-draft
   returns at least half the admitted guarantee sum. Each real
   move is followed by at most one actual S reply; continue immediately
   through virtual moves. One multi-`s` opener may create several
   virtual singleton rows, not several actual S replies.

## 4. Joint hereditary shadow, including the extra unit

For a nonempty mixed projection fix all its participating primes except
its smallest-bin pivot. Write `f` for their product including `α` and
any fixed high in the row. Its width is `W_cell=floor(log(n/f)/a₊)`.
Use equally spaced, left-indexed windows truncated at the right bin end.
In the shared and `{s}` queues, take stride
`D=1+floor(X/(2.008 a₊))`, independent of `f` or `s`. In an `{r}` queue
take `D=1+floor((X−log p_r)/(1.34 a₊))`. Request the product of all
viable pivot labels of the window, with `f`. This fits by construction.
Windows are positive only for skinny assignments with an original
supporting completion and no existing prohibition contained in that
skinny. The endpoint convention removes P self-blocking even for
overlapping retained subsets.

The slope test is exactly [backward containment](round-02-overlap.md).
For larger fixed support in one queue, starts are identical and
widths decrease. Shared to `{s}` also has identical starts. Shared
to `{r}` adds `r>.501X>X/2.008`; its new interval therefore has
length at most `W_cell−D+1` and fits in some old interval regardless
of its start. The same reasoning covers any later ordinary or paired
descendant if the actual added high log exceeds the previous pitch.
An ordinary singleton opener or a later smaller pivot needs only
pointwise coverage.

**Future pure `s` groups need one extra unit.** A chosen subset of
`k'` pivots may span all `k'+1` contiguous positions when an interior
pivot is omitted. Let `M` be the previously missing high log sum,
and `A_old` the log budget after that earlier full high choice. Any
future pure *cloned* pivot log is `≤ A_old/2+o(A_old)` because its
other high strictly exceeds it, even after more intervening blocks.
For the earlier `{s}` row, writing `a=A_old/s`,

```
  r − X/2.008 − A_old/2
  ≥ s [1.005(1+2a) − (1+1.005(1+2a)+a)/2.008 − a/2]
  > .005 s .
```

For the earlier `{r}` row,
`s−(s+A_old)/1.34−A_old/2 ≥ s[1−1.199/1.34−.199/2]>.005s`.
In the shared macro case **both** highs were added; the ordinary
missing high also has large slack. Thus the old capacity drop pays
its real pitch **plus one whole future pivot**, with room for bin/shell
displacements. With `D=1+floor(pitch/a₊)` this gives
`W_cell−D+1≥k'+1`. The weaker condition `M≥pitch` gives only `k'`
and is insufficient. A fine-bin `r` pair can ignore spans because
only one of its labels is ever requested.

For clarity, given a potential S divisor with a repeated minimum pivot,
route it to the first high choice it omits. If it names one macro row,
use that row; if neither, use the shared queue. If no lower prime is
left, the corresponding opened head already protects it. Otherwise its
other lower primes, pivot bin and joint pivot values specify the old
windows containing them all. If any such positive window is still open,
record **one** prohibition choosing one attacking pivot and all its
other fixed primes. Subsequent proposals exclude that assignment from
each viable corner. If all such windows are closed, a later proposal
containing the whole attack would, by the interval tests above, have
had all its attacking pivots jointly in one old window. Each was a
viable skinny in that window (use its own future supporting completion;
bans only increase). It was thus requested together with the others.
The S divisor would already be down and illegal. This also excludes a
supposedly absent or empty old window. There is no per-overlap S tax.

## 5. Exact accounting and the Cartesian gross cap

For a lower skinny of minimum index `i` use `P_i` on each of its low
child completions. Keep actual inherited prices; no projection or set
of banned low tuples is assumed binwise uniform. At each active mixed
queue choose the unprocessed window with largest nonnegative priority,
the maximum over its pivot labels of their summed prices. A routed
reply's newly charged skinny belongs to an unprocessed window and costs
at most the just processed priority; charge one opening reply separately.
For the shared queue combine ordinary and macro targets in this price,
with their respective later guaranteed coefficients (`1/2` and `1/4`).

For each fixed assignment, replace the maximizing original pivot in
each completion by **every** member of its whole fine bin. This leaves
the bin profile and nonnegative price unchanged and bounds each window
priority by the expanded group sum divided by the bin size. For a
bin of size `m`, the window count per member is at most `1/D+1/m`.
With bins of size at least `(log n)^2` it is bounded by
`K s_i/X` (shared, `{s}`), or `J s_i/(X−r)` (`{r}`), on each
supporting expanded target; the constants in the strides leave strict
slack. At fixed minimum `i` exactly `2^(a−i)` lower supports occur,
so their `P_i` sum is `Q_i/2`. The total unscaled charge per target
in each of the three macro types is consequently
`E c_U/(2s)`.

The relative coefficients of those three charges are different:

* Shared debts and inherited low debts are paid in full across small
  grouping: only the **gross main** is entitled to a small coupon.
  The weighted `r` draft and final joint draft then halve those debts
  twice. The same upper `W/4` per target covers a high-only ban at
  entry by subtracting its raw main after small grouping. For an
  ordinary target the one final half gives its `P_i/2` or `W/2`.
* For `{s}`-mixed debt, the maximizer exchange was done within fixed
  high assignments on *actually selected* small rows. In each small
  fine bin at most `χ_phys=k_phys/(1+k_phys)` of its positions
  were selected. Swapping the small label through that whole bin bounds
  the sum of the preceding charge by **`χ_phys` times** its full raw
  expanded completion sum. Then the weighted `r` and final drafts each
  halve the signed balance.
* `{r}`-mixed debt occurs after the big draft; only the final half
  remains. But its raw charge is evaluated on at most the Cartesian
  product of the selected small labels and the selected big labels,
  of density `≤χ_phys/2` in each fixed bin pair. Adaptivity of choosing
  the two sets creates no difficulty for this count: the actual big
  set is one row set, not a different set for each small label. Swap
  each of the two high labels through its full bin, **after** the
  lower-pivot swap. Any terminal inside the thrice-expanded shell has
  multiplicity at most `χ_phys m_s·m_r/2` at fixed bin pair, regardless
  of the distribution of the signed net. Ignore all lower bans in
  these upper sums. This is not a claimed ideal-density cylinder for
  an arbitrary adaptive payoff.

The main after small grouping is at least `χ_phys` times bin-stable
gross up to shell errors and the listed raw bans/early spoils. Indeed
there were exactly `k_phys` formal positions per `k_phys+1`, and
bounded-shell exchange in one bin compares either their complements
or their totals to that fraction; an unavailable actual ghost with
positive main has already been debited. This yields per-target

```
   (χ_phys/4)W − E/(8s) [c₀+χ_phys(c_s+c_r)] .
```

For the actual `X`, `k_phys≥k` of §1 on every original/expanded
supporting completion, since `.005s` slack dominates all microscopic
displacements. The last display increases with `χ_phys` wherever the
corresponding prescribed `v>0`. Hence it implies the stated `W'=vW`.
There is no need for the physical and theoretical floors to agree
exactly on a discontinuity. The two-half bound on arbitrary inherited
debt proves the claimed update of `E`; taking positive row and final
child parts can only increase the lower bound. The ordinary calculation
is the usual single-stage ledger with `K s_i/X` windows per member.

## 6. Uniform integer errors

Use `η=(log n)^−10`, trim retained bins to multiples of 60 and discard
bins below `(log n)^2` members. Total lost reciprocal mass is
`O((log n)^2/(ηY))=o(1)` without a thin-bin PNT. Use shell expansion
by `(1+η)^3` in **each** direction for up to three substitutions in a
stage. Uniformly these boundary integers contribute `O(ηn+1)` per
depth times polynomial factors in `k_tot` and `2^k_tot`. Every
inter-block step grows logs by more than five (within one block at
most two ranks), so `k_tot≤2 log log n/log 5+O(1)` and these counts
are harmless at this `η`. Shell versions of all window and log-size
comparisons have uniform strict margins.

Each positive mixed window contains a distinct possible skinny up
to a constant overlap, with fixed factorization. Through shared,
small+mixed, and big+mixed preparation the total moves are at most
`O(x^.1661), O(x^.499), O(x^.83325)`, respectively, up to harmless
logarithmic factors. The next-prepared small, big and ordinary/full
roots have sizes at least `x^.1667,x^.501,x^.8339`, respectively.
One named spoiled root costs at most `x/root` original completions.
Multiplying count by largest class cost gives `O(x^(1−c))` for some
absolute `c>0`; if a very early attack has multiple future small labels
in one relevant group, charging one of them suffices. Before admission
a harmful future joint hit names its exact `rs`, or else only its
current row. An unmatched first reply in a row of prime label `p`
costs at most `O(x/(pY))` times a polynomial-log factor. Summing
over possible row labels is `O(x(1+log n)/Y)` with the same type of
factor. A highest `r` row in each fine bin costs `≤x^.499` and there
are `O(log n/η)` bins, also negligible. These counts concern productive
or directly routed moves: an opened row's forced replies do not
become extra free turns in its parent draft.

At each depth, sorted nonleaf suffix products are distinct and
`x=n/product(α)≥Y`; summing `x^(1−c)` over all such products gives
`O(nY^−c)` up to a constant. Summing opener errors uses the harmonic
bound on the products. Expanded target shells sum by their unique sorted
suffix at each depth. All error sums are `o(n/log n)`. Endpoint virtual
credits on a leaf guarantee actual down mass; all targets lie in
`(n/2,n]`, inside the endpoint bridge's top band.

## 7. Exact one-third tilted kernel and transfer

Use `y=log B`. The increment `log(B'/B)` and outgoing `u'` are given
in §1. The tilted kernels at `b=1/3`, with `z=t^(1/3)`, are

```
 ordinary: 3 v (v/(1+t))^(1/3) φ(u') dz,
 macro:    3 v (v/d)^(1/3) φ(u') dz dR/R .
```

Here `ds/s dr/r=dt/t dR/R` (absolute Jacobian), and ordinary has the
corresponding single factor. `check_two_block.cpp` proves a uniform
minorant of their sum by a rational piecewise linear `φ` at nine
knots on `[0,1/2]`. For each of 100 state intervals keep whole
`z`/`R` boxes satisfying all inequalities throughout. Round all bounds
outward in integer arithmetic. The test function increases then
decreases, so its minimum on a destination interval is at an endpoint;
its maximum is tested also at all contained knots. Each cube-root
lower bound is verified by a 128-bit integer cube comparison.
`z≥.0005`, with upper limits `1.06` and `1.14`; a finite list of
positive retained terms gives a positive lower cutoff for the
corresponding `v`. The minimum row ratio is **`1007679383749/10^12`**.

For mass transfer take the full admissible compact domain containing
the retained boxes and exclude steps below a sufficiently small fixed
`v` cutoff if necessary. By continuity of the tilt on this bounded
increment range the same strict inequality holds at `b'>1/3` sufficiently
near `1/3`. The threshold floor in `k` and the finitely many admissibility
thresholds only give piecewise smooth integrands: each is a finite
interval boundary in an integrated variable, or one boxes away from it
using the strict margin. Discrete reciprocal prime-bin sums converge to
these one- and two-dimensional sums uniformly in state by the uniform
Mertens quantile estimate used in the preceding renewals; one can use
fixed interior rectangles for each finite state row for this lower
bound. Physical starts and all subsequent admissibility rules depend
only on the bin profile.

Stop the positive renewal one maximum increment below the upper
log-log boundary, undo its tilt by backward induction, and absorb
bounded initial/terminal state factors as in `round-02-overlap.md`.
Choose `δ>0` sufficiently small that `(1−2δ)b'>1/3`; the initial
one-prime prefix can lie in a fixed-width entry interval above the
lower cutoff. Pigeonholing the total number of small primes (not the
number of macro steps) costs only `O(log log n)`. Append the final
large prime `q` by dyadic PNT for each `n^o(1)` small product; it is
an ordinary root, using weight `.49W` for large `n` since its
relative old debt vanishes uniformly. Thus the endpoint game secures
`n/(log n)^(2/3−ε₀)` for some `ε₀>0` up to polynomial-log-log
factors. The established endpoint comparison costs `(log n)^o(1)`,
leaving a strict `ε>0` for both starters. No exact critical exponent
or explicit best `ε` is asserted.
