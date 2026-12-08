# Blind audit: a strict composite/pure separation in static clone pressure

**PASS on M2 `f726f6b0185c`.** For the specified static law,
\[
 .59<c_{\rm clone,full}<.61<c_{\rm clone,pure}<.625.
\]
This is a ceiling on label-symmetric, all-subset, unit-donor-budget
product certificates. It is **not** a minimax lower or upper bound,
nor does it certify the realizability of its ideal joint offers.
The current true minimax interval is separately recorded in
`audit-m3-triangular-restart.md`.

**Necessity.** With an earlier complete canonical prefix fixed, a
strict clone box for support \(E\) with chosen counts \(k_i\) realizes
\(\prod_{i\in E}k_i\) different assignments of that *same* support
inside one donor. Equal offers and a universal unit budget force
\(\gamma_E\le1/b_E\), so survival is **at least** \(b_E/(1+b_E)\).
Giving every support its individually best price simultaneously is an
optimistic relaxation, not an assumption they jointly fit. This argument
does not apply to sparsely offered label tuples or offers conditioned
on the actual surviving joint neighborhood. Every prime in a complete
Schinzel root exceeds its entire residual, so all its counts are
forced to one, after which the full-prefix knapsack peels *exactly*
to its child. A prefix alone costs one half; a *proper* dimer
subset is an exterior coupon, not another half.

**Tail and signs.** In the ordered dimer chart \(a\ge b>u,\ a\le1/2\)
there is no factorial; \(a+b=1-u\) gives \(u^{-c}du\,da/(ab)\).
After \(2j\) unknown atoms of a rank-one/two word the tail mass is
at most \(z/2^j\). Pad finite lists by a decreasing geometric
remainder; this raises every elementary sum. The even partial sums
and their odd-interpolated averages imply majorization of the paired
halving list \(z(1/4,1/4,1/8,1/8,\ldots)\), hence an **upper** bound
on all \(e_k\). Its generating function \(F(t)=(1+t/4)^2 F(t/2)\)
gives the published recurrence. For each known part \(J\) and
nonempty remainder, the feasible integer counts on any \(k\)-tuple
give the stated negative-log upper bound \(k^k A_k(z/h)^k/\prod n_i\).
No simultaneous optimization of different \(J,k\) is used. Above
rank 13, the coefficient recurrence has sum \(<1/4\) and decreasing,
so successive pairs give the displayed geometric tail on \(z/h\le1\).
Poor margins can be discarded. Strict donor boundaries are null for
the continuous law; the integral bounds do not depend on a favorable
interpretation of a saturated discrete profile.

**Finite transfer.** Rows integrate the *parent* over inscribed
regions and columns bound *every* admissible next child. Minimize
over the outer child-dimer shape interval, not the parent's inscribed
one. A path of \(d\) roots dominates
\(\mathbf1^\top M^{d-1}m/4\), where the terminal-root cell mass
\(m\) is positive on each witness state (the last dimer has at most
two remaining singleton coupon factors). Thus \(Mf\ge\rho f\) is
the correct test with zero coordinates allowed. Pasting words only adds
coupons to previous parents, so the full partition is submultiplicative.
The strict finite lower sign persists just below .61. The lower end at
.59 uses M2's previously verified *static moment* certificate, not an
inference from the true-game upper: individual ideal offers dominate
its singleton, pair and triple offers. The full pressure is finite
near the crossing by the raw root moment, is positive by restriction
to primes, and its normalized log moments give log-convexity and
continuity. The pure opposite sign follows by *dropping* all but
two singleton and one pair coupons; smaller costs and row endpoints
increase that pure majorant.

* Reconstructed M2's two original signs: \(2.00413214814661801647\)
  (223 of 224 states positive) and exactly
  \(40148297854739415057/20000000000000000000\) at row 159
  (318 of 320). The three-entry inner array is sufficient despite
  an optimizer warning: the four-atom mask containing both parent
  dimer atoms is skipped, so at most three are ever written.
* Independent `dimer-check/`: a quadratic mesh, extra dimer-shape
  state, different feasible packings, and independent arbitrary-integer
  checks of the directed dots give **2.008074619820861224** on all
  1,008 states; the 560-state mesh gives **2.006658779195507131**.
* Rebuilt M1's `773194e` pure majorant on 256×16 states:
  \(\rho=1993880186/10^9<2\), witness range
  97,183,489–103,036,023. `dimer_audit.py` separately checks
  32,683 exact global-to-peeled capacities and 1,443 tail moments
  on 1,545 sampled canonical words, 1,385 containing dimers.

## The separating paths need a positive density of dimers

This is a statement about all rank-one/two paths of the formal model.
In a pure run of length \(s\), integrate the final two roots at raw
mass \(I_P=\int_0^{1/2}u^{-.61}du/(1-u)<4\) apiece. On the earlier
steps use M1's two-tail majorant, uniformly in these two fixed last
digits, and its positive witness. This gives \(Z_s^P\le5\rho^s\)
also for \(s=0,1\), since \(I_P^2(\max f/\min f)/\rho^2<5\).
The singleton dimer-root raw mass is \(I_D<1\): \(a\ge1/3,\ b\ge1/4\)
throughout and the \(a\)-interval has width at most \(u/2\), so
\(I_D\le6(1/3)^{1.39}/1.39<1\).

A word with \(r\) dimers splits into these dimers and \(r+1\) pure
runs. Dropping every coupon spanning a cut only *increases* its
mass. Summing the choices of dimer positions gives a uniform upper
exponential rate at most
\[
  \rho\,(5e\cdot4000)^{1/4000}
      < \rho\, 2^{1/250}<2
\]
when \(r\le d/4000\); use
\(\binom dr\le(ed/r)^r\) and absorb \(O(d)\) choices of \(r\).
Thus sublinear dimer defects cannot account for the separation.

Conversely, the **same original minorant** with a finite spacing
counter already gives \(2.0003004117>2\) with at least **four**
prime roots between consecutive dimers. A finite return test gives
at least \(2.00001\) with **4–178** intervening primes; the
restriction to **2–3%** dimers can be imposed simultaneously.
The exponential bounds on excluded paths are *upper bounds on the
same finite minorant* whose good-path growth is lower-bounded, not
subtractions of an arbitrary minorant from true total mass. See
`dimer-spacing/` for the tilted integer tests and the narrower
2.62–2.65% band without an upper gap cap. A failed lower test at
larger minimum gaps is not an upper bound for the true static law.
