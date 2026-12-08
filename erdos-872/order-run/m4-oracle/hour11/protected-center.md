# A two-alphabet stopped sandwich with uniformly forward-safe angular pruning

This is a **seam lemma**. Its input is a fixed, *nominally*
exponentially profitable compact enhanced center alphabet at the
ordinary critical \(c_*\), with the unthinned post/marked predictive
comparison and bounded local/soft rewards. It is not a proof that
the game pays the input reward. Its ordinary flanks need not have
this same rank cap. That distinction removes a fixed-cap accuracy
circle.

### 1. Choose the expensive center before the accurate ordinary flanks

Fix the enhanced compact cap \(K_c\), including the bridge and
marked patches. Let \(L\) be a first-scale target on which its
unthinned partition is \(\ge e^{\gamma L}\), for arbitrarily large
\(L\). A fixed-depth exponential lower on this compact alphabet
also gives a sequence of such targets for a horizon-independent
interior reward: pigeonhole one unit interval of total log-shrink,
then remove at most \(O(1)\) heads past its lower endpoint, costing
bounded raw mass and bounded crossing-window reward. Single-head
log shrink is bounded above and below.

On any center path the individual absolute prefix/end sums and
products for \(b,J\) are at most \(e^{C_c(L+1)}\); this deliberately
crude bound is enough. The pivot's coupon bill, not just one
first-omission bill, is bounded uniformly in length at fixed cap:
sum the bounded-rank elementary-symmetric tail bound
\(C_{K_c}2^{-\text{distance}}\) over possible first omissions.
At most \(d_*=1+L/\log2\) heads occur.

At criticality one can make an ordinary flank letter's per-head log
mass loss \(\eta>0\) **arbitrarily small**, while keeping good-word
bulk contractions \(\prod b,\prod J\le e^{-\kappa n}\) at a rate
\(\kappa>0\) independent of \(\eta\). Indeed approximate ordinary
critical pressure by finite head ranks, use a near-optimal ergodic
source, and apply the strict \(I_b,I_J<1\) entropy inequalities at
`.602` to it (or the stronger \(A^r u\) certificate). The error in
its surplus is only \(O(\eta)\). Also
\(\mathbb E[-\log u]\le C_0\) uniformly by entropy against the raw
moment at \(c_*+\lambda<1\); the coupon product is \(\le1\).
Consequently arbitrarily long fixed good blocks have mean log
shrink in \([\log2,2C_0]\), the stated drift margin and debited
mass \(\ge e^{-O(\eta)n}\). Extract positive-mass compact product
boxes as in H6, and debit the fixed **flank-cap** cut bill per
block. Choose the block length after its cap so the cut is
\(<\eta n\) and does not spoil the contraction. The two partial
blocks and their end sums cost constants depending on the final
flank library but not on \(L\). For an interval of full blocks,
old outside interactions cross its first boundary and are covered
by one more cap-dependent cut bill; internal joins cost one each.

Form left/right ordinary flanks by stopping these **whole** blocks
when their log shrink first reaches \(mL\). The common length
multiplier \(m\) is chosen below, **before choosing \(\eta\) or the
flank cap \(K_f\)**. Both flanks have log shrink in
\([mL,mL+C_f]\), variable head count at least \(mL/(2C_0)\), mass
\(\ge e^{-C\eta mL-O_f(1)}\), uniformly exponentially contracting
full \(b,J\) products, and bounded solitary/suffix end sums.
Here \(C\) depends on \(\log2\), not on \(K_f\). This mass bound
follows also by normalizing each debited block to probability at the
stop. A fixed tiny prime separator after the left flank may reset
its bounded soft state. Its cost and shrink are \(O_f(1)\).

### 2. Wordwise end contract

Write \(B_I=\prod_{h\in I}b_h\). Before the final reset, the
left-end sum of a three-sector word is at most a fixed cut factor
times
\[
 S_L+B_L S_C+B_LB_C S_R .
\]
Its right-end sum is bounded by the reversed expression for \(T\);
the forward and backward ternary sums satisfy the same affine
concatenation rule. An ideal submask touching a macro cut changes
the aggregated log-\(b\) by at most the fixed, joined finite-rank
cut constant, **once per cut**, not once per head. This constant
may depend on \(K_f\) but is independent of \(L\). Enhanced
positive coupons only improve the numerator-side \(b\) drift as
long as they are true factors \(\le1\).

Thus \(\kappa m/(2C_0)>2C_c\) makes both end sums uniformly
bounded and the whole \(b,J\) products exponentially small, on
**every** word of the untrimmed center. Appending one ordinary
reset gives \(T_D=O_f(v)\). The three phase overshoots all have
fixed width, so the entire body has a common high/low separator
by `scale-clock.md`; the total terminal reset constant may depend
on the two alphabets and their overshoots, but not on \(L\).
Choose the physical positive haircut after \(m\); its usual
exponential loss and the final-reset tilt can be below
\(\gamma L/10\).

### 3. Keep the original center post-prices, not only the total scalar

On each whole nominal high word let
\(\Delta=F_{\rm joined}-F_L-F_C-F_R\) for *ordinary* coupons.
This is nonnegative and bounded by a fixed \(C_f'\) at the two
seams. Apply the legal terminal coefficient
\(\exp(\Delta-C_f')\le1\) to **both** a tag's credits and prices.
The resulting full nominal density factors exactly into the three
sector densities times a fixed constant. This avoids putting
\(\exp(C_{K_f})\) into the required Hamming width. For a
post-weight at a center gate, the uncancelled cross correction
is \(\exp(F_{\rm pre,cross})\). Its old-only portion is common to
the whole completed prefix. Any remaining left-crossing mask
depends on a coordinate at or beyond the gate, and any right-crossing
pre-mask has a first omission no later than the gate. If the gate
is \(h\) heads from both ends, their **total** cost is
\(O(C_f'2^{-h})\), by the same marked-tail elementary-sum argument.
For left cuts sum over first omissions in the left flank, producing
a geometric sum; for right cuts sum over omissions up to the gate.
So a *fixed* buffer chosen **after \(K_f\)** gives at most a factor
two at interior gates. Buffers can be recognized by a public
log-shrink distance since the center has a finite one-step maximum.

Omit rewards in these two buffers. To avoid a spurious
\(\exp(\epsilon h)\) foreign/marked distortion, include the
would-be omitted rewards as a static terminal coefficient
\(\exp(\sum_{\rm omitted} b_i-C_{\rm buffer})\le1\), with
\(C_{\rm buffer}\) their fixed worst total. Full center density
is now the same as before; at an actual deep gate, previously
omitted rewards are past-only constants, and later ones are already
in its terminal weight. For a finite local recognition window
allow its bounded fringe at the observation point. An initial
soft-state mismatch has bounded full-future energy difference by
`soft-memory.md`, or start the center with the fixed reset.
These are terminal weights on *entire bin profiles*. They are
not post hoc refunds after a particular Hamming win.

### 4. The hard angular cut can have exponentially tiny *center* cost

The right flank + terminal reset may first be conditioned on its
own safe angular event with positive mass. This is independent of
the center in the factorized sampling law: a first difference
inside the right flank has zero coefficients before it. The fixed
compact boxes and right-end \(J\) bound give ordinary rejection
\(O_f(v)\). This conditioning costs a constant and does not worsen
the bound below by more than that factor. After it, only first
differences in the left or center can cause an unsafe word. The
usual first-differing angular bound for those terms **contains
the whole right-flank \(J\) product**. Summing their terms gives
\[
 \Pr(\mathrm{bad\ earlier\ angle})\le
 O_f(v)\exp\{ C_c(L+1)-\kappa mL/(2C_0)\}.
 \tag{*}
\]
Indeed the left contribution factors through the center product
and the bounded left end sum, and the center's worst end sum is
already included in \(C_c\). Compact dependence on \(K_f\) occurs
only in the fixed prefactor. The stopped center has bounded
conditional angular density given its rank/residual sequence and
other angles by `scale-clock.md`; the stop does not use this
angle. Left good block measures can be taken with bounded
conditional densities on fixed Cartesian subboxes. If the
normalization of a particular flank sampling law is realized by
a further bounded lower step density, include that per-block loss
in its \(O(\eta)\) allowance. The center sampling law must not be
an arbitrary slice-dependent thinning at this step.

A global \(o(1)\) exclusion need not leave any useful fiber at
every prefix. Use the following **backward pruning with local
renormalization** instead. Fix a predictive tolerance \(s>0\).
For each complete left+center path declare a bad center leaf if
its conditional probability of excluded right continuations is
greater than \(s\). Induct backwards at each center level: a
prefix is bad if the original conditional probability of bad
next children exceeds \(s\). Padding stopped centers by absorbing
steps is harmless. Markov and the tower rule show that the measure
of left prefixes with bad center root is at most
\(\Pr(\mathrm{bad\ earlier\ angle})s^{-(d_*+1)}\).
Drop only those left prefixes; there is no marked promise in the
left flank. At a remaining center prefix retain the good
children and normalize their transition by their survival
\(p(P)\ge1-s\). At the terminal center path condition the
right flank on the good angular event, again with probability
\(\ge1-s\). This is *implementable as thinning*, not an illicit
overweighting: multiply every retained terminal by
\((1-s)^{d_*+1}\prod_P p(P)^{-1}\le1\).
Every retained center prefix has its original **next-step** law
within \(s\) TV, and any fixed \(\ell\)-step prediction within
\(\ell s\). The last right normalization does not bias the
center's transition law.

Choose \(s\) first using the fixed center \(K_c\), its cylinder
constant/finite-lookahead proof in `forward-retention.md`, the
required local mark lower and the desired fraction of \(\gamma\).
The cross pre-factor in §3 is uniformly between 1 and 2 up to
past-only factors, so \(s\) need not depend on \(K_f\). Make
\(-d_*\log(1-s)<\gamma L/10\). Choose \(m\) so large that the
exponent in (*) dominates \( (d_*+1)\log(1/s)\) by a linear
margin. **Now** choose the ordinary flank pressure accuracy
\(\eta\ll\gamma/m\), hence its cap \(K_f\) and compact library.
Finally take \(L\) large enough to absorb all fixed prefactors,
seam/buffer costs and overshoots. All surviving words meet the
angular and end contracts; at every retained deep center prefix,
the center portion of the post-weighted E intensity retains its
unthinned finite-lookahead comparison (in \(L^1\), hence on the
usual positive common set of donor parameters). The full joined
payment loses less than the center's strict exponential margin.

The sharp distinction is that the potentially very inaccurate
ordinary continuation *outside the marked region* supplies
exponentially strong shielding, while its pressure accuracy can
be purchased at a different, arbitrarily large rank cap **after**
the shield's length is fixed. A single-cap uniform Gibbs estimate
or a mere inverse-polynomial tail probability would not justify
the backward pruning.

Remaining external inputs: a genuinely payable, uniformly funded
interior enhanced rule on the fresh center; genuine old prefix
coverage, physical same-clock guards and the signed book. An
arbitrary conditional future law, non-bin-stable terminal
coefficient, or an angular acceptance predicate whose first
difference inside the right flank nonetheless reads the center
would not meet the hypotheses. This lemma makes no claim of the
exact game exponent without those inputs.
