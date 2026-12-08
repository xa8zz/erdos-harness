# Directed rank ≥3 replacement at c=3/5

`highrows.json` holds absolute upper rows, not additive credits.
For the original six canonical-largest bins and 366 columns in the
1440/72 certificate, install `matrix[i][j] =
composite_rows[i][column_group[j]]` for `0 <= i < 6` and leave the prime
and dimer rows unchanged. Entries use fixed denominator `Q=10^12`.
This removes the entire old H4 composite baseline, rank-three excess,
and nested 2/3/4-prefix credits; do not add any of them back. Dimer and
prime child *columns* remain, but no dimer or prime *mass* is included in
the new rows. Group classes 0–5 are rank ≥3 child bins, 6–11 are dimer
child bins, and 12–19 are prime child residual intervals with boundaries
`[0,1,3,6,12,24,40,60,72]/144`. For different prime/dimer column divisions
with the six unchanged output bins, taking the max within each row is safe
for all child profiles and gives `[1,442,31052137,1790527588,6332564015,8154077036]`.

With the other 360 rows exactly as in `79e8dfb`'s published 1440/72 run,
exact integer witness verification gives
`966608702494974227933053149417/480263440318757711200000000000`
= **2.0126635120371064**, down from **2.0325961369260437**. Taking row
maxima instead gives **2.013320724578728**. Neither contracts alone.
Use a witness scale of at least `10^24` (`10^30` in this run), not the
matrix scale `10^12`: the first rows are so small that rounding the
witness coordinate to 1 significantly distorts its individual ratio.

## Rank 3 and 4: direct nonsingular chart, actual child classes

The last two root factors are `b=RB`, `d=RC` where R is the remaining
capacity before the pair. Let `u=Rs` be the final residual. Set

```
B=(1-(1-v)s)/2, C=(1-(1+v)s)/2, s=x/(3+v).
```

The previous crossing fails and the last crosses exactly for `v,x` in
the unit square (up to null endpoints). The weighted last pair measure
at scale 1 is `x^(1-c) (3+v)^(-(2-c)) /(2 B C) dx dv`.
Prepend a factor of normalized size `a` in `[L/(1+L),1/2]` where
L is the current normalized largest factor, multiplying the density by
`(1-a)^(-c)/a da` and the subsequent factor coordinates by `1-a`.
For rank 3 prepend once; for rank 4 prepend twice. On the outermost
coordinate intersect the interval with the output bin, and map the
actual interval linearly to [0,1]. If its width is zero its mass is zero.
No order/crossing overhang is included. Last-pair x moments use the
primitive `(5/7)x^(7/5)`; remaining elementary powers, ratios and sums
use exact directed integer arithmetic. `BC` is decreasing in x and
increasing in v; `(1-a)^(-c)/a` is decreasing for `a<=1/2`.

To price, start with all smooth exterior supports through degree 5,
**excluding** every subset containing all root factors. To retain full
log mass at a lower residual endpoint, scale the child part to that
endpoint and shift the released mass to the smallest root head. Moving
mass from a smaller child atom to a larger head only decreases the
smooth denominator product. Indeed for exactly one of the two atoms
in a subset and fixed other atoms, either both eligible alternatives
contribute `(1+kx)(1+ky)` or only the child alternative is exterior;
the latter decreases as the child atom shrinks. Subsets using both
also have denominator nonincreasing under concentration. The same
argument gives the ordinary separate Schur majorization inside the head
and child groups. Majorize the new head partial sums from interval
endpoints; majorize the child by its largest upper endpoint and packing
the remaining mass to its cap. For high-rank children the second atom
is also at most half the capacity after their first. `rankN.cpp` takes
the upper ratio `(1+smooth at upper endpoints)/(1+actual offer at
lower endpoints)` where it is below 1, for each known exterior subset
of the actual root heads plus largest child atom. Above degree 5 the
smooth numerator is 1. No synthetic atom receives integer upgrades.
This price upper was also compared against exact rational mixed-known
prices for 1,728 exact test shapes.

Integrate each signed deviation from a fixed, row-specific reference
price using upper measure for positive cells and lower measure for
negative cells. Pay the reference price on the exact rank's independent
mass upper (computed by the cap recursion below). This preserves signs
without forcing use of a high global baseline on a lower mass estimate.

## Rank ≥5: four disjoint count buckets and stronger compression

Let E_r(t) be the tilted mass of roots of exact rank r and largest <=t.
For r>=2, `E_r'(t) = (1-t)^(-c) E_{r-1}(t/(1-t))/t` on t<=1/2;
cap an argument above the support at its last endpoint. Start the
positive integration at `t=1/(r+1)` (or its grid floor) with mass zero.
The prime cumulative at t>=1/2 starts at zero and integrates exactly
the residual power cell primitive, bounding the remaining denominator.
The corresponding at-least-r cumulative for r>=3 obeys the identical
recursion with at-least-r−1 as source and is equal to the unrestricted
composite cumulative whenever `t<=1/r`. All cells use directed monotone
Darboux bounds. In particular rank ≥5 mass is not negligible (roughly .94
using the directed enclosure [.93742,.94498]).

Buckets are exact ranks 5, 6, 7 and rank ≥8. Every subset of degree
at most r−1 is exterior in bucket r. To obtain the initial row price,
majorize all factors by the recurrence `S_k=min(S_{k-1}+a_hi,
(1+S_{k-1})/2)` for k<r; once the non-crossing requirement can end,
use only the cap. `a_hi` is the output bin's largest-size upper bound.
Incremental prefix cells retain 2/3/4 genuinely known head factors for
integer upgrades. If j factors are retained and the completion is of
rank >=r−j, the same shape recurrence applies to the synthetic residual:
scale the actual tail proportionally to its lower residual mass z and
use `S_k=min(S_{k-1}+cap,ceil((z+S_{k-1})/2))` for k<r−j. This is stronger
than merely bounding its largest factor by z/2. Use smooth prices
through degree r−1 for mixed/unknown subsets and actual pair-lock
prices only on known subsets. Price savings are nonnegative, integrated
against the appropriate exact-rank or at-least-rank capped completion
mass, with aligned-cell lower prior prices just as in the previous
certificate. The resulting rank≥5 rows are
`[1,442,17496073,283391244,779355053,1649666398]/10^12`.
For synthetic terminal padding through fixed degree K, the per-level
log bill is bounded by `z * sum_{k<=K} k^k/(k-1)!`; summing remaining
terminal masses z along the block is bounded as before.

## Reproduce

```sh
python3 build.py --output /tmp/highrows.json
python3 verify_prices.py
```

The transfer driver in the parent directory accepts the output with
`--high-chart /tmp/highrows.json`. If a child bin straddles two chart
classes it takes the larger coefficient. It does not duplicate an
upper mass across refined output rows: all calculations retain the
six high-root output bins, while `--dimer-types` can refine the dimer
rows separately.
