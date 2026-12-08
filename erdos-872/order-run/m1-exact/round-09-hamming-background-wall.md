# Separated signature weights remove the Hamming bonus even on a prepared band

The three-option Hamming construction does **not** have a pointwise
local improvement over the independent optimum for every arbitrary
nonnegative background price added to a uniform marked stake. This
is a finite, physical counter to that proposed universal lemma, not
a statement that the actual opening-game cash has these prices.

Consider the prepared \(r=242\) band with light/middle/heavy
nominal costs \(4,15,37\), budget \(56r+1\), and exactly 22 light
coordinates in each scored signature \(F\). Assume its tiny positive
cost perturbations and fine intervals are small enough that the
bounded integer count vectors are feasible precisely up to nominal
sum \(56r\) (a fixed unit of slack). Let \(B_F\) be the true
single-signature maximum product; only finitely many signatures
and bounded count vectors occur. Fixed baseline integer costs
make \(B_F\) common here, but this is not needed below.

**Saturation.** A physical donor that claims \(B_F\) distinct
targets of \(F\) cannot claim a target of a different Hamming
signature. The latter would require at least one modeled label
outside \(F\). Delete that label, of nominal cost at least 4, and
put one more distinct light label into any of \(F\)'s 22 light
bins. This feasible integer alteration strictly increases the
product on \(F\), contradicting maximality. Any additional
unmodeled labels are dispensable. The count of claimed \(F\)
corners is their label-count product, or no greater in partially
settled positions; if \(B_F\) live corners were taken the
underlying product is necessarily exactly \(B_F\). Each
growing prime bin has spare distinct labels for this comparison.

Fix a finite upper bound \(J\) on the total number of scored
corners one physical donor can claim (for instance \(2^K\) if
its modeled support has at most \(K\) atoms). Order the signatures
arbitrarily and choose exposures \(v_1>\cdots>v_m>0\) with
\(v_j>Jv_{j+1}\). Give each target of \(F\) weight
\(w_F=(1+B_F)v_F\). S chooses a still-live target of highest
\(v_F\). On the next P turn, if at most \(B_F-1\) new maximal-class
targets are won, P's total new **exposure** is at most
\((B_F-1)v_F+Jv_{F+1}\le B_Fv_F\). If all \(B_F\) are won,
saturation gives the same bound with no lower-class contribution.
Higher classes have no live targets by the choice of the S move.
The argument still works if S's just-played target was the final
one in its class; an unmatched P opener costs \(O(J\max v_F)\).
Hence
\[
 \sum_{\rm P\ won}v_F
 \le\sum_{\rm S\ won} B_F v_F+O(J\max v_F),\qquad
 W_{\rm P}\le\sum_{\text{all targets }x}
            \frac{B_{F(x)}}{1+B_{F(x)}}w_{F(x)}
             +O(J\max v_F).
\]
A retired or indirectly lost target is favorable to the upper
bound. The error is microscopic against the band target count
as the board grows. Subtracting any fixed positive amount
\(w_0\le\min_F w_F\) from every weight leaves a nonnegative
background, proving the stated no-go for an arbitrary background
plus a uniform profitable mark. A proof in the opening game must
use actual weight structure or charge the cost of creating such
skew; the scalar fact that every marked signature has positive
weight is not enough.
