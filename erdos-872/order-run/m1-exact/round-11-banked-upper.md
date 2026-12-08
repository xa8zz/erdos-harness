# A banked upper transfer at .601

The ordinary unrestricted before-half ideal pressure at `.601`
is at most `2000404710/10^9` on the large **relative** chart.
This is not the desired negative sign. Its shape rows have 177
types and 264 physical future profiles; the directed transfer has
30,144 fine, 3,767 intermediate and 646 coarse states, including
the high proxies. Same-path Hölder followed by weighted AM–GM
with H10's `.60065` endpoint gives
\(P^\star(.60071403)\le69999999812199/35000000000000<2\).
This is a floor on the *ideal* crossing, not an S strategy. Commands:

```
OMP_NUM_THREADS=48 python3 upper_shapes.py .601 relative
python3 make_refined_shapes.py relative /tmp/rebuilt-relative.gz
```

The rank-three/rank-four primitives use `128×128×192` and
`32×32×40×96` reverse cells, respectively. Each primitive carries
the enclosing relative shares \(s_j=a_j/(1-\sum_{k<j}a_k)\).
The exact available budget in next-axis units after buying \(n\)
copies is \((R-ns)/(1-s)\); its derivative has the sign of \(R-n\).
Upper-enclose this budget at the correctly signed interval end at
each axis. Do not drop a smaller multiplicity with a larger residual
until both bank count and bank residual are dominated. Using these
intrinsic banks for the local integer and one-free-coordinate prices
preserves the fixed physical-profile enclosure.

The low rows use Jensen chord upper masses for 8,192 primes and
2,048×64 dimers. The empty-H/empty-Y section on two known future
heads depends on \(H,Y\) only through \(u_Hu_Y\). Keep its
one-sided price lookup on 8,192 bins and sum positive low terms
by the pair (ordinary intermediate class, product bin). This avoids
enlarging the product to the full radius of its intermediate class.
The final Collatz inequality uses directed integers, not convergence
of the floating proposal. `M1_SHORT_UPPER_CELLS` has factor scale
50,000 rounded upward. All other high constraints, including the
largest-bin knapsack, remain as in `round-10-shape-upper.md`.
SHA-256 of `highshapes-relative.json.gz`:
`47b587e5849d05c8ad85b7939a2ef55a1215486af560f8f5a729c2ae40e10c1d`.

## Finer banked successor

Under a fixed physical future interval, repeat the signed bank update
on its first one or two relative axes. At the last axis the retained
product-times-free-budget for a fixed multiplicity \(m\) is monotone
in its relative share, on the feasible portion, and for a fixed share
its integer maximum is at the feasible floor or ceiling of
\(R/(2s)\), or at \(1\). Thus both ends suffice; a variable feasibility
boundary gives zero residual, and needs no separate positive maximum.
Intersect with the existing absolute/frozen-future capacities.
For critical sections with a single future atom, the combined inverse
charges add at least the full future mass divided by the unchanged
old free bank; only their **unpaid positive difference** is used,
not another copy of charges already included.

The 1,598 finer physical receiver types use 16 residual by 4 by 4
relative cells, and a further binary split at rank four, intersected
with the source's largest-absolute-axis bin. Four disjoint 66-profile
tables were combined after checking that their type dictionaries
matched and their row keys partitioned the exact 264 required profiles.
SHA-256 of `highshapes-banked.json.gz`:
`f989d1f33216e6fa21373744f4b92c718d70cddc05bc444c72893088bd73caef`.

For each rank 5, 6 and 7, all six directed masses below use its raw
reverse canonical density at `.601`, its integer intrinsic coupon
for every proper old mask, and a uniform price on the singleton
extensions over *all* future atoms. An absolute bank \((b,R)\),
after the entire old head and with room in the new residual units,
supports multiplicity at most \(bR/x\) for any future atom of
normalized mass \(x\); \(\sum x=1\) on the infinite path. Thus its
product of survivals is at most \(1/(1+1/\max bR)\). Finite pressure
ends have the usual one-time terminal-tail correction. The disjoint
rank rows have denominator \(10^{12}\):

```
5: 0  1  1040786  21536718  52928690  69127653
6: 0 10   122348   2611385   6722350   8276785
7: 0  9    33698    530748   1261506   1372503
```

For each rank and bin intersect this bound with the independently
Hölder-inflated original M2 rank bound. Add the rank-at-least-eight
bound **once**; intersect with the old combined tail. The whole
high aggregate can also use inflated rank-3/4-plus-this-tail or
the inflated original joint aggregate, whichever is smaller. The
type-specific rows supply individual upper constraints, not prescribed
masses that could be reassigned to larger witness coefficients.

`python3 make_refined_shapes.py banked OUT.gz` makes the full
successor table from source, including the three tail rows. The
primary rank 5/6/7 cell grids are `28,28,28,32,80`,
`14,14,14,14,24,48`, `8,8,8,8,8,16,32`. A rank-5/6 pilot used
the earlier relative shape chart, the new disjoint cap, and full
high-neighbor conservation: its small test transfer returned
`2002681183/10^9` at `.601`. A sharper number is not asserted by
the successor table alone.
