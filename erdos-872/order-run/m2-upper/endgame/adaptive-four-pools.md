# An adaptive Shortener bound below every static supportwise price

Use the six edge types `(a,b,c,d,e,f) = (01,02,03,12,13,23)` of `K4`. Each has `M` slots, and their weights are `(10,17,4,11,9,8)`. Shortener deletes one slot per turn. Prolonger banks the weight of an action `c`: a subpattern of either a double in one type or one slot in each of the three types of a triangle. The four triangles are `abd`, `ace`, `bcf`, `def`.

With Shortener first the adaptive upper bound is `449M/11`, while the least supportwise-certified static price is `245M/6`. The saving is `M/66`.

## Static optimum

A static price satisfies `(w-p)·c ≤ max_{i:c_i>0} p_i` on every nonempty action. In play, Shortener first deletes a live slot of globally greatest price; it pays the excess from any subsequent Prolonger support. This uses the stocks before Shortener's deletion, not the availability of the picked slots afterward.

The doubles force `p_i ≥ 2w_i/3`. Write `(A,B,C,D,E,F)` for the nonnegative coordinate extras above this baseline, and `z` for their sum. The baseline sum is `118/3`. It suffices to rule out `z < 3/2`; assume `z ≤ 3/2`.

- On `abd`, `b` is uniquely highest priced, giving `A+2B+D ≥ 4/3`.
- On `def`, `f` cannot be highest: the baseline gap from `d` is `2`. If `e` is highest, `E ≥ 4/3+D`, leaving at most `1/6` total extra outside `E`. This contradicts `A+2B+D ≥ 4/3`. Thus `d` is highest and `2D+E+F ≥ 2`.
- On `ace`, `c` cannot be highest. If `a` is highest we get `2A+C+E ≥ 1`; adding `2D+E+F ≥ 2` yields `2z ≥ 3`. If `e` is highest we get `A+C+2E ≥ 5/3`. Add this to the `abd` and `def` inequalities: the sum has left side `2A+2B+C+3D+3E+F ≤ 3z` and right side `5`, so `z ≥ 5/3`.

The price `(85/12,34/3,8/3,33/4,37/6,16/3)` attains `245/6` per stock unit and satisfies all actions (see `check_adaptive_four_pools.py`).

## Adaptive policy

Delete a `b` slot on every Shortener turn until no `b` remains. Finish the current pair, if there is one. On the remaining types `(a,c,d,e,f)`, the two vectors

```
u = (20/3, 8/3, 95/12, 41/6, 16/3)
v = (43/6, 8/3, 25/3, 6,    16/3)
```

are each supportwise-certified. At the switch, use whichever has smaller dot product with the actual remaining stocks, and apply its global greatest-price deletion rule thereafter.

Account for phase one with the vector `q` whose `b` entry is `34/3` and whose other entries are `(2u+9v)/11`. In order `a` through `f`,

```
66 q     = (467, 748, 176, 545, 406, 352)
66 (w-q) = (193, 374,  88, 181, 188, 176).
```

The maximum double excess in units of `1/66` is `748`. The four full-triangle excesses are `748,469,638,545`; subpatterns are no larger since `w-q` is nonnegative. Each `b` deletion therefore pays the excess of its paired Prolonger action. Banked weight plus outstanding `q`-price never increases over a completed pair. When `b` is exhausted the switch costs at most the outstanding `q`-price, because the minimum of the two dot products is at most their convex combination. Initially the `q`-price is `449M/11`. If Prolonger opens, charge the unmatched action at most `38`; afterwards the same accounting applies.

## Cartesian realization and scope

Fix `1/4 < α < 1/3` and take four disjoint prime pools, each of size `m`, from disjoint fixed-ratio intervals of size comparable to `N^α`. The six cell sets are all pair products of primes across the corresponding pools; their stocks are exactly `M=m²`. In a prepared Erdős #872 antichain history, make each designated prime unavailable by selecting a product of that prime with its own distinct auxiliary prime outside the four pools. The other player can interleave selections of distinct unused dummy primes outside all pools and auxiliary primes. These moves are legal, all products are at most `N` for large `N` (take auxiliaries also of scale `N^α`), and every designated pair product remains live. The preparation is a legal history, not a claim Shortener can force it.

Every live pair product is selectable by Shortener in the sweep. Its only proper divisors other than `1` are the unavailable pool primes. A Prolonger turn affects a live slot by taking it or by selecting a multiple of it; any favorable target deaths can only reduce the conditional continuation bill. A legal number at most `N` has at most three distinct designated prime factors, since `4α>1`. With three labels, their pool multiplicities give at most two cells of one type (`2+1`) or one per triangle edge (`1+1+1`). Fewer labels give only subsets of these patterns. These capacity inequalities are strict: `3α<1` also makes every product of three designated labels at most `N` for large `N`. Thus each full double or triangle is an actual legal possibility in the prepared initial history for `m≥2`; no claim is made that Prolonger can sustain arbitrary abstract pickups or force the static amount.

The gap persists with nearby positive stocks and weights. For stocks in `[M(1−ε),M(1+ε)]`, the original static lower and adaptive upper are bounded respectively by `(1−ε)245M/6` from below and `(1+ε)449M/11` from above, which are separated for `ε<1/5389`. If every weight changes by at most `δ`, adding `δ` to each price coordinate preserves every supportwise certificate, in either direction between weight vectors; adding it also to `q` preserves the phase-one inequalities and the phase switch. The strict gap therefore persists for sufficiently small simultaneous perturbations. By the prime number theorem the four pool sizes are comparable throughout an open family of disjoint fixed-ratio intervals of comparable widths at the common scale. This is a local common-scale construction, not a positive four-dimensional measure assertion in independent normalized log coordinates or a global upper bound for the integer game. For independently varying exponents near `α`, the capacity statement remains true and thinning still gives equal stocks, though thinning can lose a power of `N` relative to the larger pools.

At generic normalized rank-two shapes the [regular-price theorem](regular-rank-two-prices.md) explains why this mechanism disappears instead of producing a positive whole-frontier surplus under a bounded reciprocal stake law. The [rank-eight lift](adaptive-rank-eight.md) has distinct costs within each charged type and a strict phase advantage, but still obeys internal equal-sum constraints.
