# The fixed-cutoff triangular block on the actual board

**Game component of a new both-starter lower theorem.** A fixed but
arbitrarily long block of canonical majority highs can be restarted. Its
pure rectangular groups repeat only their smallest prime bin. At
`c=.65` its usable pressure is strictly supercritical; the uniform
sewing and prime mass argument are in `round-05-cutoff-sewing.md`.
Together they give, for some `ε>0`,
`L_i(n) ≫ n/(log n)^(13/20−ε)` for both starters. This is not an
exact critical exponent. This is submitted for independent blind audit.

## Statement of the block ledger

At entry, in ascending construction order, the inner prefix has log
sum `A>0`, guaranteed main per terminal `W>0`, and inherited skinny
prices `P_i`, depending on its bin labels as in `round-04-two-block.md`.
If there are `a` inner ranks and their increasing logs are `s_i`, set
`Q_i=2^(a−i+1)P_i`, `E=Σ_i Q_i s_i`, `z=E/(WA)`.
Append `D` highs, here indexed in **descending** order `h=1,…,D`
(outermost first). Write `X` for their log sum plus `A`,
`R₀=1`, `R_h=u_h R_{h−1}`, and `x_h=R_{h−1}(1−u_h)` so the
high logs are `X x_h` and `A=XR_D`. All digits are in a fixed positive
compact range `u_h≤T=.49`. Choose the actual block family so that
each high log exceeds `2τX`, and `A<τX/2` for a **common fixed**
`τ>0`. `D`, the compact range and `τ` are fixed before `n→∞`.

For pivot `h`, a non-prefix pure support is specified by a nonempty
set `M` of *omitted larger* ranks among `1,…,h−1`; all smaller
ranks are absent. If `M` is empty the support is the mandatory full
top prefix ending at `h`. With one label of every fixed larger
coordinate not omitted, let `k_M` be the single-pivot clone capacity
at budget `X`. Use an aligned dyadic group of length
`B_M=2^floor(log₂(1+k_M))`: one formal position may be omitted.
Set

```
e_h = Σ_{M≠∅} 1/B_M,      g_h = 1−e_h,       G_{p:q}=∏_{h=p}^q g_h,
G=G_{1:D}.
```

Empty products are one. Retain only profiles with positive `g_h`.
Nominal prices and caps are bin-stable as described below. The
following completely explicit conservative update suffices. For
some absolute constant `K` (e.g. `4`), write

```
κ = (K/2) z Σ_{h=1}^D
        [u_h/((1−u_h)g_h)] ∏_{v>h}(2u_v/g_v).
W' = 2^(−D) W G (1−κ).
E' = E + W Σ_{h=1}^D 2^(h−D) X x_h G_{h+1:D}.
```

Require `κ<1`; there is no clipping of a negative main. An inherited
low prohibition gets `2^(−D)P_i`; a high-only one whose smallest
present rank is `h` gets `2^(−D)W G_{h+1:D}` per full target
containing it. These imply the displayed `E'`. For example with no
admissible lower digits below a banned high row the empty product is
one. The distinction between the prospective lower main and raw
`W` is essential.

## Physical roles and ordering

Play on the exponent-equivalent endpoint `(D,U)` board; P requests
a live carrier by taking a maximal live multiple, or continues
virtually if already down. Extra down slots can be ignored; an
exact S-owned slot is not an extendible guard. We use only modeled
squarefree requests. In this section `D` for the integer block length
is distinct from the physical downset.

At the start of each block store the actual outer `X₀=log(n/product α)`.
Use modeled labels of log `≥τX₀` as high and the other labels as low.
The strict cutoff gap makes these roles correct simultaneously for
all supported profiles, since `X₀=X+O(1+k_totη)`. Inside the block
recurse on already chosen high prefixes `γ`. The next mandatory
high has log `>(1−T−o(1))` times the residual log at `γ`; **all**
projections omitting it, including all smaller highs and all lower
factors together, have total log at most `(T+o(1))` times that
residual. Thus a prefix half-draft never competes with another
possible interpretation of a prime as an unselected lower guard
in its own local prephase. A subset is a full top prefix
intrinsically: the descending label passes the majority test at
each subtraction; at the first omitted true majority, no smaller
remaining label can pass.

At `γ` first prepare every supported nonempty projection omitting
the next high; `γ` remains fixed. A projection with only smaller
**high** bin factors is called pure. If it has at least one **low**
bin factor it is mixed (including a wholly low residual). Then
draft the next high using the per-fiber rule below. A move naming
an opened high routes to that one unfinished child; a threat to a
virgin may delete it. A move naming two different next-high values
cannot divide a future single-high child carrier. A move omitting
the high was handled by the completed prephase or a paid skinny.
This is the ordinary local deferred-pass scheduler, including
immediate continuation through virtual claims. Once all `D` highs
are chosen, the full suffix is already down and the guaranteed
lower engine resumes. There is one mandatory half per actual high
and no extra half for starting a block.

### Inside one prephase

A skinny slot has one value per modeled bin, at most one repeated
bin in a proposed carrier, always its smallest. Index microtypes by
their bin set with nominal residual product `p₀` (product of the
lower endpoints); the fixed `γ` is not part of `p₀`. Within a
microtype fix all nonpivot labels as its row. All partitions start
at the same end of each globally enumerated fine bin.

* **Pure:** choose the globally aligned `B_M`-groups above. In each
  row/group create at most one **new formal hole**. If an active
  virgin group is hit, erase one attacking pivot and immediately
  request all other viable positions together. On a free opening,
  omit one voluntarily. If earlier paid holes/ineligible corners
  already eliminate the threat, no second hole is needed. One may
  conceptually designate exactly one hole even in a wholly ghost
  group. A label that was unavailable by prior exclusions is not
  another new formal hole. Actual selected pivots have a supporting
  original completion and no forbidden skinny contained in their
  required projection.
* **Mixed:** with fixed product `f` including the outer suffix
  and `γ`, take the largest globally aligned power-of-two width
  not exceeding the **full actual**
  `floor(log(n/f)/log(pivot_bin_upper))`. On an active hit debit
  one paid skinny containing one attacking pivot and respond by
  serving the rest of that very cell. A free opening serves all
  viable positions. The first debit closes that cell, so no global
  greatest-weight ordering among different active sizes is needed.
  Using the full available width, rather than truncating to a
  particular nominal omitted-high estimate, matters for heredity.

Activate microtypes by nominal product: if `P` is the smallest
unfinished product, all types up to `P Y^θ` may be active for fixed
`0<θ<1−2T`, with `Y` the overall smallest modeled prime. On a routed
active hit respond in precisely its row/group; otherwise advance
the frontier. Any strict proper support of an active support has
nominal product smaller by at least `Y` and is already settled.
Distinct residual subset products of any *one* full canonical
target differ by a factor at least `Y^(1−2T−o(1))`: use the first
differing (largest) prime and bound the *entire* smaller tail by
the minority residual. This also separates a necessary earlier
coatom or mixed debt from its next suffix deadline. Unrelated
microtypes can be contemporaneous; a damaging S slot of a given
bin support is assigned to only its own row and minimum-pivot cell.

An inactive direct hit to a future modeled microtype records one
skinny (one attacking minimum pivot suffices). Its next free
frontier item has nominal product `≤p₀/Y^θ`. Except for the first
and last local pairings, different such hits consume distinct
frontier items. Each productive pure group or mixed cell at a node
has an original skinny witness, and a skinny belongs to one such
cell; their count up to `P` is `O(P(1+η)^k_tot)`. Conceptual
all-ghost items need no real turn. It follows that at most
`O(p₀/Y^θ+1)` direct prehits per microtype need be bounded. Each
costs at most `x_local/p₀` raw completions; the possible nonempty
`p₀≥Y`. The number of bin-support microtypes is at most
`exp(O((log log n)^2))=Y^o(1)` because rank is `O(log log n)`
and the entire set of fine bins is polylogarithmic in `n`. Thus
these premature losses total `O(x_local Y^(−θ+o(1)))`.
Alternatively, direct prehits to next-high values in the prephase
cost `O(x_local^(2T+o(1)))`: the entire projection census and the
maximum raw loss per named high are each at most `x_local^(T+o(1))`.
If discarding an entire such high, use its own value to price the
loss, not the larger product of an attacking mixed assignment.

### Why an unrecorded divisor cannot escape

Follow an S divisor of a possible future request to the earliest
high it omits. If it has no residual labels its head is down.
Otherwise its fixed nonpivots and minimum bin identify the natural
old support. In a closed pure row, all its pivot labels that a
future request could still use must have been selected there.
A stricter pure support with the same minimum uses a dyadic group
refining the old one: fixing additional higher labels only decreases
`k`. A smaller new minimum only needs a singleton of the old pivot
bin. A mixed request has at most one high in every high bin. Thus
if an attack missing a proper high could divide a viable request,
its attacking pivots were jointly in the old pure guard, or it
contains a formal hole.

The same argument for mixed cells uses full physical dyadic widths.
An old fixed product divides the future fixed product if their
minimum is unchanged. In particular, on crossing to a future
**pure** group of length `≤k_new+1`, the old mixed context
omitted a high of log `≥2τX_old`, while every later pivot is in
the old tail of log `<τX_old/2`. The capacity drop pays the
extra one pivot with a uniform margin. Hence the entire new nominal
group fits one globally aligned old dyadic cell. If all its attacking
labels remain viable, each individually had an original completion
in that old assignment and was not excluded then. They consequently
occurred **together** in the old physical endpoint request. If not,
there is a paid skinny exclusion or formal high hole, which future
corners respect. In a later mixed cell with unchanged minimum no
extra unit is needed. An attack hitting a current full row with
several minimum-pivot labels in different groups cannot divide
one of its carriers; one in the same virgin group is the single
formal/paid-hole case above. This proves the one-hit routing used
in the prephase.

## Mandatory suffix selection and signed accounting

Fix all already chosen *larger* highs and a bin for the next pivot
`h`. The formal pure restrictions with this minimum depend only
on those larger identities. Each non-prefix support `M` contributes
at most one hole per `B_M` positions. Therefore at least `g_h m`
formal positions remain in this bin of size `m`, for **each**
such higher row, independently of all smaller labels and actual
adversary correlations. Trim to exactly `g_h m` formal positions,
rounding down by at most two to obtain even cardinality. Pair
adjacent positions after sorting their nonnegative signed *row*
values (zero ghosts for inherited high-only losses), as in the
two-block proof. This gets half of their signed total up to half
a largest label per bin and leaves a gross count cap `g_h m/2`.
Do not apply a `g_h` discount to an arbitrary inherited low debt.
The prospective main of a future row involves smaller pivot factors
`G_{h+1:D}`; it is bin-stable even though its actual low debt can
be highly nonuniform. High rows with negative lower bounds can be
dropped as whole rows.

The following backward calculation states precisely which factors
are being multiplied. In a fixed admitted prefix before high `j`,
the prospective main per raw target is
`2^(−(D−j+1)) W G_{j:D}`. A previously inherited low ban costs
`2^(−(D−j+1))P_i` on each extension containing it; a high-only
ban ending at smaller high `h≥j` costs
`2^(−(D−j+1))W G_{h+1:D}`. Indeed when `h` comes to be drafted
it deletes the whole row, whose prospective lower main (before that
draft) is `2^(−(D−h))W G_{h+1:D}`, not raw `W`. The ban fixes no
lower coordinate; removing that row neither changes another higher
row's lower proof nor invalidates its old joint guards. Nonnegative
lower debts or costs only decrease a lost row's upper price. Each
remaining ancestor weighted half discounts this price by another
half. Lower inherited prices instead simply split by actual chosen
labels and get all the halves, no `g` attenuation.

At the prephase omitting high `h`, fix the subset of smaller highs
that appears. For each low minimum `i`, there are `2^(a−i)`
lower supports with this minimum. Multiply the lower price `P_i`
by the per-bin-member mixed-window count `≤K s_i/(X x_h)`;
the latter follows from a supporting completion containing both
the missing high and its low pivot and the actual rounded dyadic
width, plus the `1/m` final cell term. As usual, exchange the
maximizing pivot through the entire fine bin in the expanded shell
before this multiplication. Per target this is at most
`(K/2)E/(X x_h)`. There are `2^(D−h)` possible smaller-high
subsets. All actually selected larger suffix rows have the relevant
bin-fiber caps.

Equivalently prebook, at the candidate before high `j`, the following
future charge inside the same factor `2^(−(D−j+1))`:

```
    (K/2)E Σ_{h=j}^D 2^(D−h) G_{j:h−1}/(X x_h).
```

For `h=j` the real completed prephase pays this bound on all raw
completions of the higher row. For `h>j`, its child has the same
prebooked bound starting at `j+1`. On summing prospective child
values over the formal `g_j m` positions, whole-bin exchange
multiplies both their bin-stable positive main and their nonnegative
future prebooked costs by `g_j` (use lower/upper shell bounds in
the appropriate directions). The signed weighted half supplies
the common next half. Existing actual debts are subtracted in
full on the formal positions instead. This proves the induction
without an independence assumption on arbitrary net weights.
Equivalently, summing actual mixed-queue bounds on selected larger
highs gives the gross cap `2^(−h+1)G_{1:h−1}` by successive
higher-label replacements in their conditional fibers. The remaining
suffix-weighted halves then give exactly the same global bill.
At `j=1` it is the stated `κ` after dividing by `WG`.

## Bin choices and error transfer

Use nominal high bin endpoints and block outer budget to determine
all pure dyadic capacities; lower-bound capacity using upper
endpoints of the fixed and pivot bins and a vanishing safety margin.
Restrict the fixed finite-dimensional path family to stay away from
the finitely many relevant capacity jumps; arbitrarily small such
neighborhoods can be removed from the continuous lower mass. Thus
the theoretical `B_M,g_h` agree uniformly with the chosen nominal
caps for large `n`, including after shell expansion. In particular
the prescribed hard cap is the same for all choices in the bin,
not a larger physical value silently used only when convenient.
Every pure `B_M` is bounded in terms of `τ`; trim bins to multiples
of one common power of two covering them all. Discard bins of size
below `(log n)^2` times this fixed constant. Lost reciprocal mass is
`o(1)`, by the standard inverse-endpoint sum. A pure or low ban is
not a reason to treat an arbitrary net as bin-stable.

At most `D+1` whole-bin substitutions are needed per mixed bill in
a block, the low pivot and the larger high coordinates. Use the
corresponding expanded and contracted shells. Their boundary errors
at each suffix depth are `O_D(η n+1)` times polynomial rank
factors and at worst `2^k_tot`; `k_tot≤log log n/log(1/T)+O_D(1)`.
`η=(log n)^−10` suffices. Each prefix's unmatched first reply and
the sorted-pair maximum per bin have raw cost negligible by the
next-high gap, `Y` floor and polylogarithmic bin count. Sum over
unique sorted suffix products with local budget at least `Y`, as
in the previous proof, to get `o(n/log n)` over the entire tree.
The outermost appended prime `q` uses the separate ordinary root
prephase (all small factors have total log `o(log n)`), not a union
of one microtype error per singleton `q`. All physically credited
upper-half terminal targets are down in the actual endpoint board.
