# A supercritical static single-pivot law, and the missing restart price

**Verdict.** No new true-game exponent here. A *fixed-arity* black-box
restart from live transverse targets and captured prefixes is false, even
on actual finite endpoint positions. A precise sufficient shadow condition
and weighted price are identified below; their unrestricted recursive
restoration is unproved. The [star note](round-03-star-shadow.md) gives
the finite `4` versus `3` counterexample and a fixed-arity reserve.

## The ideal law needs only one repeated pool

For increasing positive logs `s_1,…,s_h`, give a fresh block budget
`S_h=Σs_i` with the full transverse target feasible. For a nonempty
support `U`, `i=min U`, keep one label of every pool other than `i` and
clone the pivot `i` only. The capacity is
`k_{h,U} = 1+⌊Σ_{j∉U}s_j/s_i⌋` away from exact budget coincidences.
One may round equality strictly down for auxiliary types without affecting
the inequality below; the full target at the shell must still fit. Write
`w_h^static=∏_{U≠∅} k_{h,U}/(1+k_{h,U})` for the allocation product.
This is a conservative fresh-profile value under the hypotheses of M1's
fixed-profile theorem. It is not a rate already certified at an old child.

For `h∈U`, `U≠{h}`, append label `h` once: capacity is that of
`U\\{h}` at the previous budget. The pure `h` stage pays at least `1/2`.
For each `U` omitting `h`, `k_{h,U}≥s_h/s_i` and
`−log(k/(1+k))≤1/k≤s_i/s_h`. Exactly `2^{h−1−i}` such subsets have
minimum `i`. Hence, with `D_0=0`,

```
D_h = 2D_{h−1}+s_h,       t=D_{h−1}/s_h,
w_h^static ≥ w_{h−1}^static · (1/2)e^(−t).
```

The next log-state increment is `log(D_h/D_{h−1})=log(2+1/t)`, and
`ds_h/s_h=−dt/t`. Thus at target gain `b=1/3` the putative tilted
one-step mass is

```
  (1/2) ∫ e^(−t) [t/(1+2t)]^(1/3) dt/t .
```

It exceeds `1.0013` **already for `t≤T=(791/1000)^3<1/2`**,
while the minimum state growth `ω=2+1/T` exceeds four. This is
rigorous arithmetic. Write `u=t^(1/3)`; take right endpoints `j/10000`,
`j=2,…,7910`, omitting the small initial interval. The transformed
integrand is `(3/2)e^(−u³)(1+2u³)^(−1/3)`, monotone decreasing.
At each endpoint bound the exponential below by its alternating Taylor
polynomial through degree five in `t` and round the inverse cube root down
to millionths using integer cube comparisons. `check_star_restart.py`
gives the full rational. The scalar margin alone does **not** yield
an exponent below `2/3`.

## Which weights pay a mixed guard?

Let `a` be the number of lower ranks below a proposed high block, and
`w_i(t)` the *actual previously proved recursive lower weights*, not
the static allocation product. The established old book is

```
D_low(t) = Σ_{i≤a} w_{i−1}(t) s_i .
```

In particular the summands are **not** `w_{a−1}s_i`. Fix a frozen
snapshot `A` of surviving high tuples, a proper high projection `U`,
and its largest omitted high log `s_l` (high ranks here renumbered
`1,…,d`). For any low skinny assignment of minimum pivot `i`, the
rank-free price at the low side of the interface is a completion sum
of `2^{−(a−i+1)}w_{i−1}(t)`. There are `2^{a−i}` possible lower
supports at fixed minimum `i`. The exponent of the two changes by
one if pricing immediately before rather than after a half-draft.

**Conditional price lemma.** Assume each newly routed harmful guard
generates at most one charged skinny assignment, and the priority
queue pays at most its selected window maximum per turn (opening replies
separate). Suppose its window count per bin member is at most
`K s_i/s_l`. Swapping a maximizing pivot through the whole fine bin
preserves the high tuple and frozen bin-stable weights; as usual count
in the expanded shell. Summing over lower supports and fixed assignments
to `U` bounds the new mixed charge by

```
       (K/2) Σ_{t∈F_A⁺} D_low(t)/s_l .
```

Different assignments to `U` partition this same snapshot, not extra
copies of it. Thus a valid relative parameter is
`φ_U=(K/2)sup_{F_A⁺} D_low(t)/(s_l·w_low,net(t))`, together with
explicit shell/early/prephase errors. The comparison is to an achievable
**net** lower value. Do not replace net by gross while inherited bans can
exhaust the former. If `w_low,net` is only known as a row sum rather
than pointwise, use the ratio of the corresponding row sums, not a
fictional pointwise price.

If this bound holds on the *current* snapshot at each stage, discard
roots whose **new** stage debt exceeds `κ_U` times their comparison
weight. This discards at most `φ_U/κ_U` of that snapshot. Retained roots
have this-stage debt at most `κ_U` times that same comparison. If the
weights used in the per-root caps remain comparable up to the next restart,
`κ_U=√φ_U` bounds both losses by the sum of square roots. For an entry
separator with `D_low/w_low,net ≤ s_1/R`, group proper high projections
by largest omitted rank `l`; there are `2^{l−1}` of them. For paths
with all `t≤T`, `D_h/D_{h−1}≥ω=2+1/T` and, for `l≥2`,
`s_1/s_l ≤ Tω^{−(l−2)}`. Consequently

```
Σ_U sqrt(s_1/(R s_l))
 ≤ R^(−1/2)[1+2√T/(1−2/√ω)] .
```

The constant is large but independent of `d` because `T<1/2`. This
explains how an arbitrarily large **fixed** separator could be paid once
per increasingly large fixed block. It does not prove that the required
snapshot, net comparability and restart ratio are available. A later pure
stage can select the worst old-debt roots; Markov cannot be applied to an
earlier snapshot retrospectively. One half per entire block also does
not, by itself, discount inherited skinny debt once per constituent rank.

## Physical shadow and two-high local simplification

An inherited move can divide a repeated-pivot carrier without dividing
any terminal target. The single-pivot price counts nothing for such a
move unless an old guard held the pivots **jointly** or it already put
a paid forbidden skinny into some proposed corner. The [integer witnesses](round-03-star-shadow.md)
show the distinction. M1's aligned-cell remedy is to require all `k`
current pivots in one globally nested old dyadic cell subordinate to
every relevant completed ancestor window, and all corners to have viable
original completions. With this hypothesis an inherited harmful old
projection was either guarded as a whole or already charged. This
resolves that shadow condition, not the new pure-support scheduling.

There is a useful exact local simplification for **two separated high
logs** `s<r` over a lower tail `L<s` with `s+L<r`. At residual log
budget `r+s+L`, the only high transverse type allowing a repeated
minimum is `{s}`: the `{r}` and `{s,r}` capacities are one. During the
`{s}` singleton stage, a new S divisor of a future allowed pack either
hits one label, or contains at least two pivot labels in one old cell.
In the latter case it missed all singleton slots, so erase one of its
pivot labels from the unserved shadow slots instead, costing at most
one S slot. If it contains an already erased label it cannot divide a
future pack. If it contains a label already served by P, that label
will not be used in another singleton-stage pack either. Thus remaining
pivots may be arbitrarily grouped inside their jointly protected old
cell. Higher stages never need a pair of these labels. Before this
stage the usual early-hit control and old joint shadow are hypotheses.

The following quantile calculation is M1's. Choose the globally highest
remaining weighted slot and its cell's up to `k` heaviest each turn.
At threshold `λ` a turn claiming a positive number `<k` of those at
least `λ` exhausts that cell of such slots, charging it at most once.
As long as any `≥λ` remain every P turn takes at least one. Hence
`S_λ≤P_λ/k+#cells+1`, yielding an additive `O(1/B₀)` rather than
`O(k/B₀)` in normalized frozen weight for cells of size `B₀` and a
uniform completion-weight cap. With several rows include all row-cells
and the relevant cap, not just `1/B₀` without its normalization.
The two-high simplification says nothing about unseparated high logs,
the size of the mixed guard surcharge, or whether this restricted
two-dimensional renewal is supercritical after those costs.

## Scheduling nonimplications

A nominal log frontier with minimum modelled prime `Y` may look ahead by
factor `Y^{1/3}`: all proper faces of an active type are below the settled
frontier. Route a hit on an active type back to that type. An as-yet
inactive direct prehit of a slot of nominal size `z` then paid a distinct
free P turn at frontier `≤z/Y^{1/3}`. This bounds premature *counts*
when the slot-census overhead is `Y^{o(1)}`. It does not supply a common
value for independently frozen weights of overlapping active types.

For instance let terminal pairs be the disjoint diagonal rectangles
`A₀×B₀` and `A₁×B₁` of sizes `14×16` and `16×14`. Keep all 14 rows of
the first and six of the second; keep six columns of the first and all
14 of the second. Each separate marginal retains `308/448>2/3` of the
same initial terminal weight. Their intersection retains only
`168/448<4/9`. This is a counterexample to a product inference from
frozen marginal lower bounds, not to M2's distinct microbin continuum
construction or to the actual minimax value.

**Small-prehit pair tables.** In M2's single context with two established
`L`-cliques, mark `r₀` forbidden cross-entry proxies initially. Suppose
each subsequent routed S reply adds at most one proxy and any proxy-free
biclique can be requested. After the initial possible S reply, take
all untouched rows times all columns. At most `r₀+1` rows remain;
serve each once against all its as-yet compatible columns. Thus at most
`r₀+2` P proposals suffice to protect or explicitly account for the
whole table, with at most one new entry lost per reply. This is a
low-prehit improvement, not an answer for simultaneously conflicting
old contexts. The checker exercises 154 such tables.
