# High-row second pass at c=3/5

Replace the same six rows, using `highrows-v2.json`. Its entries are
absolute upper matrix entries at scale 10^12. The original b=72,
memory=3, dimer-bin=12 column order uses the provided `column_group`.
For any other prime/dimer/memory resolution with six largest-factor bins,
`profile_grid.high_rows_for_grid(data,b,mm,db)` expands the table
conservatively: when a newer interval overlaps several bound classes,
take the maximum. Endpoints alone are null sets. The mapping reproduces
all 366 original columns exactly. The simpler 20-profile
`highrows-v2-provisional.json` yields almost exactly the same result.

Verification with the old 1440/72 low rows unchanged gives exact upper
`688980312647614653717133129041/342683026167744581500000000000`
= **2.0105469487431114**, versus **2.0126635120371064** from the first
high-row certificate. This is a further **.002116563294** reduction, not
the requested .003–.005. The largest gain is the high tail. The best
single rank-3/4-only refinement gave 2.012415221673425 with the old
.002729909211 tail, and combining all independently valid rank-3/4
majorants adds only about another .00006. Merely exposing a second child
factor was not a large gain despite an exact 56-profile calculation.

The uniform all-profile row maxima (to use if needed) are
`[1,227,22922913,1560978392,5662268798,6631391094]/10^12`.

## Sharper exact rank 3/4 prices

Keep the exact-rank charts and the signed deviation integration of the
first certificate. Separate actual known supports from mixed supports
in the price; bound the former directly using PairLock. For the mixed
smooth product (at least one unknown atom) a smaller unknown atom may
transfer mass to a larger known atom: when precisely one of the two
substitutions is eligible, it is the unknown atom; otherwise ordinary
pairwise Schur concentration applies. After shrinking an unknown child
tail to its lower total, move the released mass to its largest known
child atom. Shrink known child atoms again to the prescribed lower total
child residual, shifting the additional mass to the smallest head.
Every child atom is at most the actual residual, below every head.
Within each compartment (heads, known children, other children), use
upper partial sums of the resulting profile. This gives a directed
mixed smooth upper marginal independently of the exact known coupons;
take its product with the directed exact known price. A second variant
uses lower endpoints for known factors and **guaranteed compulsory
locks on genuinely known labels**: a label locked in the known
sub-support remains locked after any unknown labels are added. Remove
these labels and evaluate only the smooth residual coupon, preserving
Schur concentration of the unknowns. Take a per-box minimum.

The last pair and terminal residual are affine in x, and an affine
function of v divided by 3+v at fixed x. So each capped subset
complement using a fixed coefficient of the terminal residual has a
supremum at one of the four chart corners. When a head of size a is
prepended, composition acts as `(1-a)S` if left out, or `a+(1-a)S` if
included; each has a known monotonic direction. This computes upper
slack on actual known letter supports in their correlated geometry,
rather than independently lowering all selected sizes. A price can
strip a label if its lower cost exceeds this upper slack. Once only
one residual label remains, `floor(R/a) = 1+floor(slack/a)`; for a pair
lock the same denominator uses the cheapest residual label. Remaining
smooth residual prices use an upper residual capacity and individual
lower endpoints. All endpoint comparisons are integer-directed.

The 56-profile calculation separately tags a second child factor for
a dimer or for a prime with next root prime. It also knows that the
unknown remainder after a prime with next root composite, or after
the first factor of a high-rank child, has largest atom at most half
its total. The two-child calculations and the correlated slack prices
were checked in 432 exact rational shapes. Their independent majorant
is combined by taking an entrywise minimum, not by subtracting both
improvements. The largest one-child run used 112×112×56 at rank 3;
rank 4 used 32×32×16×16.

## Rank ≥5: from .002729909211 to .000916535376

Split exact ranks 5–10 and rank ≥11. Apply the first certificate's
2/3/4 nested prefix integration, now at meshes 1440/240/120. For
mixed smooth subsets a known atom may already be compulsory from
just the known subset, independent of all selected unknown atoms.
Strip it when its lower cost exceeds 1 minus the lower known subset's
sum, then use the weak smooth residual offer of whatever degree
remains. Compression is valid separately for each fixed subset of
known factors, because the remaining offer is a constant times the
product of the chosen unknown factors. Unknown labels never receive
speculative locks.

In an exact-rank-r bucket one can additionally use ordinary smooth
coupons of degree r on the compressed entire profile, then multiply
the survival by `1 + min(1,r^r * prod(known head upper endpoints) *
(z_hi/(r-j))^(r-j))`, where j genuine heads were retained and z is
remaining capacity after them. Exactly one degree-r support is not
exterior (the full root), so this factor safely cancels the extra
coupon. The bound follows from AM–GM on the other r−j true head
factors and from the universal g<=1. The extra r-degree price is
plain smooth: no guaranteed-lock upgrades at this extra degree.
Take the minimum with the through-r−1 price. Do not use this
correction to increase the degree in the at-least-11 bucket.

These changes give `[1,227,14299746,218429522,475640968,643762929]`.
Run the full Head chart separately on exact rank 5 and exact rank 6,
with all actual head coupons and a uniform child bound (all child
mass merged for smooth coupons only, no integer coupons on artificial
atoms). Replace each of those two disjoint rank components by the
entrywise minimum of the prefix and direct certificate. The final
rank≥5 amount is `[1,227,10648227,147110646,318944317,439831958]/10^12`.

A fine uniform rank-4 check at 56×56×28×28 gave absolute column
upper .001694484817, not competitive against the best profiled
rank-4 price, and is not used in the certificate.

## Reproduce additional work

Using the first certificate sources and layout, compile the updated
`rankN.cpp` as `rankN`, `rankN2`, and `rankN-check` and `tail.cpp` as
`tail` with `g++ -O3 -std=c++20`. The `highrows-original.json` file
is the first result preserved under a different name.

```
python highrows.py --mode 5 --steps3 64 32 12 --steps4 28 14 14 --output highrows-factorized.json
python highrows.py --mode 6 --steps3 112 56 12 --steps4 32 16 16 --output highrows-refined.json
python tail.py
python direct_tail.py --rank 5 --n 20 --outer 10 --middle 10
python direct_tail.py --rank 6 --n 14 --outer 8 --middle 7
python highrows2.py
python assemble-v2.py
python verify_new_prices.py
```

The finer 56-profile run took ~11.6 minutes wall time on the shared
single CPU during overlapping experiments; omitting it makes very
little difference to the final result. `assemble-v2.py` emits the
20-profile version using the earlier certificates if `highrows-two.json`
is absent. Neither particle simulation nor estimated child frequency is
an input to the enclosure.
