# One nominal unit pin: intrinsic-energy comparison and max-clock cancellation

**Nominal theorem, p=1.** Let E be the ternary 4,15,37 inventory with
multiplicities r(1,3,7)/11 and total t=28r. Add one distinct marked pin
of cost 1, making E' of cost T=t+1. Use capacity C=2T+Δ with fixed
Δ>8 (if keeping an old C, first allow two more units of fixed excess).
For every finite list F through its intrinsic canonical exit after
the last marked atom, write v for that exit. Thus `0<v<1`,
`sum F=C-T-v`, and every F atom exceeds v. The full integer clone
charge on masks of cost strictly greater than T is at least

```
L_0 - O_Δ(1),    L_j := sum_{S⊆E'} log(1+1/b_S(T+j)).
```

This covers all nominal intrinsic exits, not just v<=.1. At the
marked majority reference the remaining capacity is T+v', and for
any 0<v'<1 all marked-subset prices are exactly at T, since every
marked cost is integral, **including the pin**. The reference word
is **three heads** `(d) | E | (pin)`, not `(d) | (E+pin)`: the last old
light of size 4 already crosses when its residual is `1+v'<2`.
The pin then crosses separately. All three root-only halves are
included in the usual post-T mask inventory. Earlier E tests fail
as in the old nominal chart, and d=C-T-v' is a majority.

## 1. Translation invariance of the leading integer energy

Use the notation of M3 `b6be094`: λ=log(2)/37,
`m(s)=min_n exp(ns)/n`, and the leading dual mass for the pinned
list

```
D = exp(-λ T) (1+m(λ)) product_{e∈E}(1+m(λ e)).
```

For every fixed bounded integer j, **one common coefficient** R
in [1,1.02] satisfies

```
L_j = (R+o(1)) D exp(-λ j).                         (A)
```

This is stronger than an upper bound by the worst residue repair.
It is the reason optional dust close to the next tick cannot cause
an exponential positive overage.

First, λ is still the unique leading dual breakpoint. The old
log partition is convex between its breakpoints and strictly
maximized at λ, by M3's directed check (and its small-λ cutoff).
The pin multiplies it by `(1+m(λ')) exp(-λ')`, between 1 and 2.
Above the small-λ cutoff only finitely many extra pin breakpoints
occur, and none equals λ because `2^(1/37)` is irrational whereas
`exp(log(1+1/k))` is rational. Each distinct inserted breakpoint
is strictly below the old maximum. Above the largest breakpoint
for all four costs, the whole dual decreases. The resulting
exponential separation may be weaker than M3's old ζ, but is
positive and is sufficient for this translation calculation.
The uniform factor-2 LP-to-integer bound from M3 therefore discards
all nonleading breakpoint mass and all λ-atypical subsets with o(D)
error. For the latter, use their λ Bernoulli probability and the
finite sum of nonleading duals. An O(1) change of capacity does not
change this estimate.

For a typical subset under λ, the light/middle/heavy selected
counts n_4,n_15,n_37 are linear. The independently optimal integer
counts at λ are 13,4, and either 1 or 2; if the pin is present fix
its independently minimizing count k_p. Start from the all-single
heavy baseline of cost `B0=52 n_4+60 n_15+37 n_37+k_p I_pin`.
The available range from doubling heavies brackets T+j with
linear margins, as in M3. Its old light/middle residue repair reaches
any imposed residue mod 37 at relative cost less than 1.02, keeping
the pin at k_p. Thus every typical S has a feasible repair within
1.02 of the λ dual.

Conversely the normalized loss of any feasible allocation is exactly

```
exp(λ unused_slack) ∏ [ exp(λ x n_x)/(n_x m(λ x)) ].
```

All factors are >=1. Every non-minimizing count among the four
fixed costs has a fixed positive gap from 1 (and the ratios go to
infinity with the count). Any optimal repair thus has bounded
unused slack, a bounded number of non-minimizing coordinates,
and all their counts are bounded. Heavies left at 1 or 2 supply
zero-loss moves of 37. Conversely every fixed repair pattern
of the required residue is realizable on a typical subset: each
selected cost class has many more labels than its bounded repairs,
and the linearly large heavy slack permits adjusting its number
of doubled heavies to meet the budget. For each pin-presence
status the optimal relative loss is therefore a fixed function
of `(T+j-B0) mod 37` and nothing else. It lies in [1,1.02].

The λ Bernoulli residue is asymptotically uniform, even conditional
on the pin status: n_4 is an independent binomial with parameter
bounded away from 0 and 1 and linear trial count, and 52 is coprime
to 37; the exact finite Fourier formula gives exponential mixing.
Discarding atypical counts changes this by o(1). Thus the expected
normalized loss is the same common R for every fixed shift j.
On this typical set b_S is exponentially large, so replacing 1/b
by log(1+1/b) costs only a 1+o(1) relative factor. This proves (A).

## 2. The one-tick change is paid by optional masks

Use M3's split into forced foreign atoms A of size >110 and
optional atoms, of total optional mass ε. The positive surplus
argument when optional mass ≥2 goes through with the extra pin
and v<1: the old low-foreign-mean entropy surplus changes by
only O(1). In the high-foreign-mean case, use the concave lower
`g(x)=log(1+e λ x)-λx` through x=37. Its value at x=2 exceeds .052
(use the lower `log(1+z)>=2z/(2+z)`, e>2.7 and .018<λ<.02),
and at 37 it is much larger. Thus for x≤2, `G_x>.026 x`, and
for `2<=x<=37` it exceeds .052. Over `[37,110]`, use
`G_x=log(1+exp(-λ x))>.052` instead. If ε>=2, either one atom
already gives .052 or their small-atom sum does. Hence
`G-λv>.032>log(1.02)`, exceeding L_0. This does not mistakenly
use the small-atom linear estimate at a large optional atom.
No new foreign arity bound is used.

For ε<=2, put y=v+ε<3. The forced mass is T+Δ−y>T, so all masks
containing it are future. For typical marked subsets (indeed whenever
`|S| >= (T+3)/min A`) the exact macro clamp makes the capacity after
A equal to T+y. If y<1, this is the same marked capacity as T.
When min A>.01r the omitted small-cardinality marked price is
O(1), by the weighted bound in `3c51c19` (the cost-1 pin only lowers
the average cost). When min A<=.01r the omitted whole price is
exponentially smaller than the leading mass and can be paid by
omitting that one atom of A, exactly as in M3. **Use the original
ζ here**, not the possibly smaller new pin separation: each pinned
marked price, with or without its pin, is at most the corresponding
unpinned price at t (give the pin one copy). Hence the old
small-cardinality cut bound applies twice. With one forced atom
omitted the retained masks still exceed T by a linear margin and
have linear one-copy slack; their dual pays more than the cut
because λ·.01 is below the original ζ. This proves the O(1) debt
in the exact-clamp region.

Now let y>=1 and j=floor(y)∈{1,2}. The disjoint masks with **all A,
no optional atom** give `(R+o(1)) D exp(-λ j)` by clamping and
(A). Masks with all A and **at least one optional atom** give at
least

```
(1-o(1)) D exp(-λ y) [ ∏_{x optional}(1+m(λ x)) - 1 ]
 >= (1-o(1)) D exp(-λ y) e λ ε.
```

They are future already by A. The λ lower sum concentrates on
linearly many marked labels with linear unspent one-copy slack;
the optional total is bounded by 2, so this concentration and
`log(1+1/b)=(1-o(1))/b` are uniform in the optional arity. The
last inequality is `m(s)>=es` and positivity of the product.
Crucially each optional atom exceeds the intrinsic v, so
`ε>=v` here and hence `ε>=y/2>=j/2`. The additional lower term
pays for the translated loss, because

```
e^(-3λ) e λ j/2  >  1.02 λ j  >=  R (1-e^(-λ j)).
```

The strict margin follows already from e>2.7 and λ<.02. Thus the
sum exceeds L_0 by a fixed positive multiple of D even when
v+ε is just beyond the next tick. Applying only the crude worst
residue repair to a pure dual for all terms would miss this step.

Small perturbations for fixed r work on an interior v-strip.
Choose their maximum budget effect much smaller than the strip
width and the marked V' margin. In the exact clamp region require
`y+error<1`; otherwise use `j=floor(y+error)`, still ≤2 away from
the top v strip, and the preceding margin absorbs the o(1) shifts.
The residue computation is for the nominal costs; actual optima
are bounded by using the appropriate upper nominal budgets. Taking
a compact interior strip before choosing the perturbation also
controls the marked lower at V'. No continuity across an integer
price discontinuity is asserted.

## 3. Max-clock cancellation (unrestricted suffix partition)

Use normalized unit-capacity coordinates here, so a=p/C=1/C.
Through the intrinsic head containing the pin, the number of
complete heads j satisfies `j<=1+log_2(1/a)`: after each earlier
complete head the remaining budget still contains the pin, and each
crossing at least halves that budget. M3's rank-free intrinsic
prefix density is `O(a^-2) dV`, and the tilted factor is `V^(-c)`.
For actual future masks use the energy bound above. For each
foreign prefix at V, keeping only the full-prefix suffix masks
leaves the unrestricted normalized suffix partition `Z_{D-j}`
under a maximum total clock D≥3 (use `Z_<=D-j` for a genuinely
at-most convention). Full prefix atoms are compulsory in these
masks as they all exceed V. Other mixed suffix masks only reduce
the foreign value. Prefix-only future masks have already paid
their energy; do not count the empty suffix mask again.

For the marked lower, use a small interval V'~`a 2^(-K r)` inside
(0,a), with a fixed K>1 and valid clearance, and the canonical
three-head prefix `(d)|E|(pin)`. Its raw tagged measure is
`dV'/d` after fixing marked labels. Its post-cut price is the
same `exp(-L_0)` at every V' in the interval. The full-prefix part
of its following suffix has the exact normalized partition
`Z_{D-3}`. The total extra log bill from masks missing a prefix
atom is bounded by

```
2^(r+2) sum_{k>=1} (k^k/k!) (V'/a)^k = O(1),
```

using budget slack at least a and equal extra-cost assignments to
those k suffix atoms, as in the earlier common-reset argument.
The marked raw tilt integral on this interval costs only O(r)
in negative logarithm. No lower bound on a fine endpoint-slab
partition is used.

For the full unrestricted partitions there are constants
`0<c_*<=1` and finite `M(c)` with

```
c_* Z_n <= Z_{n+1} <= M(c) Z_n.
```

The upper drops new coupons after prepending one unrestricted root.
For the lower prepend a prime whose residual lies in a fixed small
interval such as [.01,.02]; all extra exterior log costs are
uniformly bounded via the same power series and the raw tilted
mass of that interval is positive. This works with a per-head
half inside Z as well (change the two constants); use the same
convention on both sides. These inequalities and `j=O(log r)` give
`Z_{D-j}/Z_{D-3} <= C_*^{O(log r)}` independent of D, whenever the
corresponding depth is nonnegative. For an at-most clock, sum the
partitions; adjacent sums differ by at most a factor `1+M(c)`
and are increasing, so the conclusion is at least as easy.

Integrating the unweighted density bound times `V^(-c)` over
(0,a), and dividing by the marked V' interval, proves log
foreign/marked ratio `O_Δ(r)` in this synchronized **unrestricted
suffix-partition** comparison. In particular it is o(Q/B) for the
repeated ternary inventory: the common pin multiplies the dedicated
capacity bound by at most C/p (remove its copies and forget the
spent budget), and a fixed increase of C changes the old optimum
by at most a fixed multiplicative factor (delete a bounded number
of copies). Neither stops exponential Q/B. The joint donor needs
one common pin, not a pin for each signature.

For a truly perturbed integral, remove thin strips near V=0 and
V=a before transferring the floor argument. Their raw tilted
masses are O(a^-2 τ^(1-c)) and O(a^(-2-c) τ) for normalized strip
width τ. The same max-clock ratio is available even if dropping
all prefix prices on these strips. Choose τ after r,V', small
enough to pay the fixed `exp(L_0)` and the marked raw interval loss;
then choose endpoint perturbations still smaller than τ and V'.
The two orders of keeping strips small and then perturbing matter.

**Limits.** This is a partition comparison at a common maximum
clock, not a theorem about arbitrary inherited physical or signed
child inventories. The repetition ratios require that the menu
really admits the prepended interval and unrestricted roots, or
has its own verified uniform repetition inequalities. They say
nothing about common **absolute final U** slabs: different intrinsic
V and V' produce different normalized endpoint slabs, and neither
inequality is for such a restricted partition. In particular the
renewal obstruction from the previous note is not evaded by
applying these ratios to a narrow slab. The construction solves
that particular overage only when it is lawful to compare the
whole suffix partitions with the same budget/depth interface.

The O(r) raw marked bill explicitly uses `log(1/V')=O(r+log r)`.
If some separate preparation argument forces V' much smaller, its
actual `log(1/V')` cost must be restored; the max-clock cancellation
alone does not erase it. The tests in `check_pin.py` check the true
1,44,1 marked head lengths, 384 exact nominal budget-floor cases
(including masks using the pin), and the strict optional-surplus
constants. The arity-uniform estimates are the proofs above.
