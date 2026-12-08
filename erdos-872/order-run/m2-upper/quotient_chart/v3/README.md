# Final rank-three and rank-four chart tests

The usable refinement is `highrows-v3-prime-fine.json` plus the standalone
`profile_refine.apply_prime_refinement(rows,data,b,memory,dimer_bins)`.
Start with six already-expanded v2 rows. If a separate refinement has
replaced the rank≥5 tail, pass its six integer row bounds as `tail`.
No other low or high rows change. The exact upper on unchanged 1440/72
low rows is `37673151397422790490218551451/18739117369284019316406250000`
= **2.0104015922956036**, a further **.000145356447508** reduction,
not .001–.002. There are 137 improved entries with the original types.

## Measured rank-three integration width

For each of the eight one-known-child prime profiles, define the scalar
point-geometry survival envelope as follows. On genuine known supports
use the actual PairLock offer with the profile's lower leading child
fraction. On all other supports use the smaller of two directed
mixed-product bounds: ordinary smooth with the mass-preserving
leading-child upper partial-sum profile; or genuine-known compulsory
locks with the lower known child and the residual unknown mass packed
at its cap. At a fixed parent point both are valid upper envelopes;
their minimum is a precisely defined surrogate, not the true price.
For a box, all known sub-support and mixed smooth coefficients used by
this surrogate are coordinatewise nondecreasing, including a switch
to more compulsory known locks by the smooth AM–GM comparison. Lower
atom endpoints therefore give an upper survival and upper atom
endpoints a lower survival for the same surrogate. Start from a
fixed normalized synthetic child packing so each synthetic atom is
linear in u. All directed products, rank masses, and signed cubature
weights are as before; use floor reciprocal products for the lower.

On 144×144×64, taking the eight brackets with exact weights from the
right integer witness's prime columns gives the surrogate mean
**[.0104326497220724, .0110149189701767]**, width **.0005822692481043**.
The exact rational endpoints and weights are in
`width-prime-weighted.json`. This diagnoses width for this explicit
surrogate and prime-weighted average only; it is not a lower bound on
the true pressure or a limitation on other price envelopes.
Representative 160×160×72 brackets are:

| child profile | lower | upper |
|---|---:|---:|
| prime with residual [0,1/144] | .010634740774 | .011130629420 |
| prime with residual [1/24,1/12] | .010540214196 | .011060088244 |
| high-rank composite with largest [1/3,5/12] | .008223789287 | .008742413669 |

The aligned chart adds cuts at solutions of affine price thresholds
`sum(selected head costs) + repeats of each head cost = 1`, including
pair-lock thresholds, at representative points of the x/v cell.
Integrate the clipped original a intervals using directed widths.
At x/v grid 160 with 36 uniform a cuts plus the price cuts it gave
upper .011181045458, .011113155031, and .008791519624 above (slightly
worse than using 72 uniform cuts). Thus this simple outer splitting
is not a path to a large gain; it does not resolve x/v variation.

## Price diagnostics

For an unknown additional child atom x and a fixed genuine known subset,
conditional activation of a new compulsory lock or a pair lock for x
can give a stronger smooth coefficient above a positive threshold.
Bounding the summed log loss by x times the minimum rate on the two
pieces is rigorous but did almost nothing in the three test profiles:
rank-three signed integrals improved by 0, .000000217278, and
.000002863899, and rank-four by 0, .000000204302, and .000002620340.
This experimental branch is not used in the refinement.

Resolving finer prime profiles has more visible effect. With next-prime
residual in [0,1/6], the rank-three upper for child residual
[1/6,5/18] was .011974298610; the upper for the included narrow profile
[13/60,107/480] was .010310271630. Resolving the next residual to
[0,1/24] in that block gave .009828942627. Most of that gross difference
is recovered by the existing v2 one-child minimum; the net exact
transfer improvement is the number at the top. The new file pays only
on the finer types that it covers (prime with recorded next-prime
residual interval entirely inside [0,1/6]); it uses 24 v intervals and
two next-prime residual intervals. Applying it to a state whose ranges
straddle a cut takes the maximum of every overlapping profile bound.

Explicitly distinguishing rank≥5 children from rank 3/4 children permits
stronger non-crossing partial-sum bounds on their unknown child-tail
atoms. Repeating the fixed low-matrix comparison with six additional
states brought **2.0105469487431114 to 2.0105467247670368**. This is only
.000000223976; no need to complicate the parent's state space for it.

The refinement uses the same exact 3/4 chart and signed integration as
v2. No sampled pressure enters any of the bounds. Run
`python3 generate.py` to regenerate the prime-profile entries.
