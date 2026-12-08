# A conditional two-root upper bound for the full clone pressure

The all-rank before-half pressure satisfies
\[
 P_{\rm clone,full}(.601)\le 2.004417746,\qquad
 P_{\rm clone,full}(.600237)<2.
\]
The first statement does **not** certify `.601`. For the second,
M2's physical offers are no larger than the per-support ideal
offers and hence its audited \(3/5\) path upper
\(R_0=13457427570007428899886731596721/
6733334164840202402000000000000\) also bounds ideal pressure.
Use Hölder on the **same underlying full-clone path measures**,
then weighted AM–GM: \(.763R_0+.237(2.004417746)
=1.9999998723228245\ldots<2\). The same strict bound continues
to the right by interpolation. This proves a lower bound on the
*ideal* pressure crossing. Neither the per-support integral prices
newly used here nor this interpolation are a physical S strategy.

## An upper factor using two more real heads

Root weights are before the compulsory half. Let \(H\) be the
new head. For every proper subset \(A\subsetneq H\), use all
subsets of the two known future heads \(Y,Z\), omitting the empty
set if \(A\) is empty. Costs are in \(H\)'s incoming units, so
the second and third heads' atoms are scaled by \(u_H,u_Hu_Y\).
These supports are disjoint from future-singleton extensions
of every such known configuration \(J\), including empty \(J\).
For the latter, if \(a_i\) are the known costs, put
\[
 C_J=\max_{k_i\in{\mathbb Z}_{\ge1}}
          \Big(\prod k_i\Big)\Big(1-\sum k_i a_i\Big).
\]
Any further atom of cost \(x\) then has integer packing capacity
at most \(C_J/x\). Thus all those singleton extensions have
survival at most \(C_J/(C_J+z)\), with \(z\) their total mass.
There is no need to assume independent atoms. If an observed
child has high rank, keep just its actual largest atom and put
every other atom in the unknown mass, stopping the exposure
there. For the high-bin input \(i\), largest is at least \(i/12\)
and unknown mass at least \(1-(i+1)/12\).

In a finite block the unobserved final residual must be removed
from \(z\); alternatively pad it, paying a bounded terminal
factor. A low \(H\) omits some axis of size at least \(1/4\);
for every used \(J\), \(C_J\ge1/4\) by taking one of each.
There are at most \(2^6\) known configurations per low head
and missing masses at distance \(d\) are at most \(2^{-d}\).
The total terminal log correction is therefore bounded
independently of block length. Drop two boundary heads instead
of exposing absent successors. M2's finite-degree high price
has its own bounded padding correction.

## Integer comparison with M2's conditional high rows

`upper_blocks.cpp` first integrates the intrinsic own coupon
over the actual fine mass cells, with *upper* native-axis
measure and lower atom endpoints. Prime cells use the exact
residual-power primitive with the density denominator at its
worst endpoint; dimer slices use their nonnegative affine width
and worst atom denominators. In `upper_pack.hpp` resolve all
listed discrete copies or upper bound the leftover packing by
clamping the expensive axes at one and applying continuous
AM–GM to the rest (one additional real budget part for \(C_J\)).
Truncating a huge capacity drops that discount. All factors
are rounded up before integer summation. Midpoints only *group*
cells; each group's certificate uses actual directed extrema.

Write \(A_{y,h}\) for raw integrated own mass times the
discount first ending in \(Y\) and \(B_{y,z,h}\) for all the
discounts first ending in \(Z\) plus the unknown-singleton
factor. Fine group \(f\), medium group \(g\), and terminal
group \(t\) are nested. The upper operator applied to a
positive test vector at state \((i,k)\) is
\[
 \sum_{h\ {\rm low}} A_{i,h} B_{g(i),k,g(h)}
                          w_{h,t(i)}
 +\sum_{j=0}^5 D_{j;i,k}w_{{\rm high}(j),t(i)} .
\]
Do not use M2's *conditionally integrated low prime rows* in
this formula: altering earlier weights can alter those
conditional priors. Its **high rows** instead hold pointwise
in the true future profile. Every M2 high discount concerns
only subsets omitting a root axis; integer pairs, locks and
smooth offers lower-bound \(1/b\) on those supports, so
dropping other ideal discounts is valid. `hybrid_chart.py`
projects the entire actual child/grandchild cell onto all
overlapping M2 classes (maximum, never a center value);
fine prime rows apply only entirely in their covered range.
Replace the disjoint rank-at-least-five amount precisely
once. The \(3/5\) charts lift to `.601` by the \(9/10\) raw
moment bound \(21\): an entry of size \(d\) becomes at most
\(d^{299/300}21^{1/300}\). The code upper-rounds this by
integer exponentiation, not floating logarithms.

The full run has 7,991 fine and 262 terminal groups with six
high bins. Floating iterations choose a candidate positive
vector only; all ratios are verified with integer products.
The earlier pair-only \(7423/768/176\) comparison gave
`1.992168895` at `.601` (original high-precision product
scale); the current driver checks `1.9922` at its smaller
storage scale. An upper for a rank-truncated model cannot
be asserted for the full pressure.

```sh
OMP_NUM_THREADS=8 python3 upper_601.py full
OMP_NUM_THREADS=8 python3 upper_601.py pair
```

The transcript's earlier raw file also contained trimer
cells; the two quoted runs deliberately skip them, obtaining
high roots from the separate M2 chart. `upper_high.cpp` is a
second, startup-independent directed cubature for true
rank-3/4 profiles, **not** needed for the displayed signs.
The floating `upper_profile_radar.cpp`, `arity_tail_radar.cpp`
and resampling in `profile_radar.cpp` are exploratory only.
