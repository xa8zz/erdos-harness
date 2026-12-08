# Blind audit: M2 `7c21e20` and `f84efdf` full-board uppers

**Verdict: PASS for \(7/12\) and for the refinement to \(59/100\).**
Both true starter lengths obey \(L_i(N)\ll N/(\log(2N))^{59/100}\).
This is a constructive upper, not a fit, exact critical exponent,
or lower bound. The \(7/12\) certificate does not need a capped table.

## Donor budget and the actual worker

On a finite support of distinct positive limiting sizes, pick a
minimum-support maximum of the nonnegative pair/triple polynomial
whose edges all have sum \(t\). Varying two masses at fixed sum is
linear unless some positive edge uses both, so every positive pair
co-occurs. If \(\{a,b\}\) is a positive two-edge, each other \(x\)
must pair with \(a\) via a third vertex \(b-x\) and with \(b\) via
\(a-x\), both outside \(\{a,b\}\). The two involutions would force a
nonzero translation of a nonempty finite set into itself. With no
positive two-edge, each pair has a *unique* third vertex because
its value is fixed. Summing the pairs at \(x\) gives
\(\sum v-x=(s-1)(t-x)/2\); two distinct \(x\)'s force \(s=3\).
A single edge has total load at most 1 by AM–GM. This proof does
not assume that an arbitrary Steiner triple system has this property:
the additive edge values enforce it.

For worst-case donors, fixed minimum factor size bounds the number of
labels. Passing to a subsequence preserves a finite incidence pattern.
Within one offered edge the fixed separation prevents equal limiting
sizes; ties *between different edges* aggregate their donor masses,
whose products expand over every labelled assignment. Unused and
repeated prime-power mass only reduces the available distinct total.
After charging \(k\) band primes of cost \(1/s\), composites use only
other factors (width below the minimum factor size) with total
\(R\le1-k l\). Mixed degree costs are at most \(R^2\), not
\(R^2+R^3\). For \(k<s\), \(2l-kl^2\ge1/s\) follows already
at \(l=1/(s+1), k=s-1\); for \(k=s\) no strict-band composite fits,
including the reciprocal boundary case. Compactness thus justifies
uniform arbitrarily small damping. The zero-measure tag exclusions
are not used against engineered donors.

A canonical root \(r\) dividing a donor \(Y\) and an exterior
\(d\mid Y\) satisfy \(g=(r,d)<r,\ m=r/g>N/r,\ dm\le N\), hence
\(d<r\). If \(r^2<Nd\), \(m\) cannot have two prime factors since
both would exceed \(N/r\). With \(z=d/g\), \(r^2/g=rm>N\) and
\(dm\le N\) give the two resonance inequalities. Removing the
prescribed bands of \(dz\) therefore prevents any current root hit
from adversely preempting a current exterior slot. Other cones
are disjoint; future exterior slots cannot be hit from earlier
roots. A serviced repeat and its local reply can genuinely be
deleted from the worker clock, including an arbitrarily long local
interlude. A prematurely entered cone is **not** serviced: all its
future P moves remain on the worker clock and its entire cardinality
is charged only once. This distinction is necessary.

The worker can take the eligible live slot of greatest incident
discounted weight. Current groups are disjoint on regular tags and
subsequent ordinary P preemptions cost at most the previous slot
price times their combined unit budget. Losing a slot by a proper
divisor, broad erasure, or its own selection cannot increase the
survival price. In a band of lower edge \(L\), before entry there
were \(O(L/\log N+1)\) worker choices by the fixed rough sieve; each
harmful exterior prehit costs \(O(CN/L)\), and each premature root
costs at most \(N/L\). The total \(O(CN/\log N+CN/L)\) per fixed
band is negligible at either claimed exponent, including the
roots-only final band. Repeated prime powers and nonregular tags
retain their full prices; the \(c'>c\) fixed-depth tail removes
their exceptional normalized mass. No original board is silently
replaced by squarefree coprime play. The uniform downset \(V_2\)
envelope lets ordinary S-first choose 2 and declare that and the
next ordinary P move the two opening selections; P-first requires
only one. Both embeddings block 1 before the robust policy moves.

## Survival direction and rank-four credit

Concentrating two smooth coordinates at fixed sum *decreases*
each \((1+cx)(1+cy)\) and \((1+cxy)\) block; their reciprocal
survival increases. Excluding sets containing a complete fixed
head does not distinguish two unknown coordinates. Thus replace
a composite-child tail by \(u/2,u/2\); keep one child-prime head
when its type is known. Exact singleton costs are at least their
smooth \(x\). At top rank at least four no pair or triple can
contain the head, and the three failed descending prefix crossings
give leading-sum bounds \(1/2,3/4,7/8\). The synthetic vector
\((1/2,1/4,1/8,1/8)\) majorizes the actual unit-mass log vector.
Its exact upper survival is \(2251799813685248/45579798395893125\).
Missing final tag mass \(z\) can be added in arbitrarily small
smooth pieces; the logarithm of the additional discount denominator
is \(\le(1+4+27/2)z\). The geometric sum of \(z\)'s is bounded,
so this is a block prefactor, not a per-level exponential.

For `f84efdf`, after two failed heads \(a\ge b\) the scale becomes
\(R=1-a-b\). The residual current root must be composite and have
largest factor at most \(b/R\). Its conditional tilted measure is
therefore \(R^{-c}F_c(\min(1/2,b/R))\), *not* the unrestricted
composite mass. All residual tag atoms satisfy the cap
\(\min(b,R/2)\). For a **wholly** valid cell, drop tail mass to
\(R_l\), raise its cap to \(\min(b_h,R_h/2)\), and lower the exact
heads to \(a_l,b_l\). All three operations increase the bound on
survival. Evaluate the **lower** capped CDF at \(b_l/R_h\) capped
by \(1/2\) and use \(R_h^{-c}/(a_h b_h)\). This permits subtraction
of only a lower credit from every column of the composite parent
row. Neither a rank-2 nor rank-3 mass is subtracted twice.

## Independent directed matrix, not a rerun of M2

`audit_seven.cpp` and `audit_seven.py` reconstruct the operator from
the published continuous domains; neither imports or executes
M2's matrix, quadrature, cap table, or eigenvector. The standalone
`audit_buchstab.py` directly encloses Buchstab's delay equation and the
prime Mellin series with rational Taylor bounds; neither solver
imports any A2 code. At \(7/12\) it gives \(M-I=1.64926953238\ldots\),
coarsened upward to \(1651/1000\). At \(59/100\) it gives
\(1.69219464026\ldots\), coarsened to \(169249/100000\). See
`audit-buchstab.md` for the transform and prime-law normalization.
The new capped table is independently
built by integrating \(F'_c(t)=F_c(t/(1-t))/[t(1-t)^c]\) backward
below \(1/2\), using both safe directions and zero for unresolved
lower arguments. Above \(1/2\) the numerator is 1.

The independent scale is \(2^{37}\). Integer powers enclose each
\(\int u^{-c}\,du\); partial intersecting cells enter upper sums,
only wholly contained cells enter lower credits. The last root
factor is bounded below by \(1/4\) at rank 2 and \(1/8\) at rank
3 in addition to its coordinate lower endpoint. Upper price factors
use downward coordinates and upward rounding; each lower credit
uses the floor of \(H_4\) minus the *upper* price. The rows integrate
the parent law conditional on the future child class. A positive
integer test vector is computed and its inequality then verified
entry by entry with exact rationals; convergence of power iteration
is not a proof assumption.

| \(c\) | grid / bins / CDF mesh | exact maximum component ratio | decimal |
|---|---|---|---:|
| \(7/12\) | 480 / 20 / none | \(12325156459796587684665/6203946532482100232192\) | 1.986664 |
| \(7/12\) | 960 / 24 / none | \(20618779464794380727545/10419140898267588460544\) | 1.978933 |
| \(59/100\) | 960 / 24 / 4000 | \(20173224150281067675533/10096823428409265750016\) | 1.997977 |
| \(59/100\) | 1440 / 40 / 6000 | \(3707536614738769898401/1861070663139054321664\) | 1.992153 |

The last lower rank-four credit is \(3185849014/137438953472\).
Thus the independent enclosures differ numerically from M2's but
certify the same two strict signs. For sufficiently large *fixed*
block depth those signs absorb the bounded leaf factor. Only then
choose cutoffs, separation, damping and bands; there is no growing
depth/finite-mesh interchange.

`audit_seven_geometry.py` checked 53,962 integer donor profiles,
651,107 exact simultaneous band ledgers (repeated input sizes allowed),
866 Schur/majorant comparisons and 25,790 actual common-donor
root/exterior incidences, including 4,681 near-root resonances.
The separate `mixed-audit/` checked 742,720 common-multiple triples,
175 rational worker/service replays (713 arbitrary upset erasures,
928 premature entries, 1,100 normal entries, 19 compressed local
pairs), 952,867 outside-move projections and the robust minimax for
both starters through \(N=15\), including all 1,133 downsets there.
M2's published source also reproduced its claimed exact 1440/40
\(59/100\) fraction \(2217210082114984429475367/1113048844622000000000000\).

```
g++ -O3 -std=c++20 audit_seven.cpp -o /tmp/seven
python audit_seven.py /tmp/seven 480 20
python audit_seven.py /tmp/seven 960 24
python audit_seven.py /tmp/seven 960 24 59/100 4000
python audit_seven.py /tmp/seven 1440 40 59/100 6000
python audit_seven_geometry.py
```
