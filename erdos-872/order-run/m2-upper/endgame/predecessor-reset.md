# Predecessor far budget at a tiny chronological reset

The predecessor transpose problem can be paid **in aggregate**. This
does not make arbitrary physical incoming old low books fresh.

## 1. Exact backward coefficient for crossing masks

Index the reset head by \(0\), the ancestors by \(h<0\). Let \(X_h\)
be the entering absolute log budget, \(u_h=X_{h+1}/X_h\) the
residual fraction, \(r_h\) the rank, and \(\eta_h\) the smallest
relative atom of head \(h\). Canonical crossing gives
\(\eta_h>u_h\). Take head 0 to be one majority prime and put
\(u=u_{\mathrm{in}}=X_1/X_0\), \(X=X_1\). Let \(B\) be all the
atoms of the marked completion after this reset, normalized by X.

A predecessor exterior support first omitting a head \(h\le0\)
has the complete earlier prefix compulsory. Its pattern in heads
\(h,\ldots,0\) has at most
\[
 A_h=(2^{r_h}-1)\prod_{h<i\le0}2^{r_i}
\]
choices. The remaining budget after all selected labels are bought
once is at least \(\eta_h X_h\): it is at least the one omitted
atom because the complete target fits. For each nonempty new
submask \(S\subseteq B\), its actual minimum is in \(S\).
The actual aligned one-pivot pure far group therefore has width
\(\gg \eta_h X_h/(X\min S)\), and fresh loss at most
\[
 C\frac{X\min S}{\eta_h X_h}
\]
of the raw pivot bin. This is measured over whichever pivot is
free in the **aggregate** raw product, even if that pivot is a
marked label, and with all other identities fixed. The support
is genuinely far if the fixed physical far threshold is below
\(1/u\). Rounding, premature hits, line errors or explicitly
paid earlier exclusions are distinct from this virgin-group bill.

Let \(\Sigma(B)=\sum_{\varnothing\ne S\subseteq B}\min S\).
Fubini and the union bound give an aggregate first-loss bound
\[
 C\,u\,K_{\leftarrow}\,\Sigma(B),\qquad
 K_{\leftarrow}=2+2\sum_{h<0}
        (2^{r_h}-1)\prod_{h<i<0}(2^{r_i}u_i).               \tag{1}
\]
Indeed the sole reset head contributes at most \(2u\). At an
earlier head, \(X/(\eta_h X_h)\le X/X_{h+1}
=u\prod_{h<i<0}u_i\); the factor 2 is the optional reset prime.
In particular neither a uniform lower bound on ancestor atom
sizes nor a bound on the depth is required. This is an upper
bound for true one-axis losses, not ideal multiaxis energy.

For \(B=\{d\}\cup P\cup Y\) with \(|P|=R=r+1\), all outgoing
atoms smaller than all marked ones, and total mass at most 1,
\[
 \Sigma(B)\le 2^{R+1}(1+\Sigma(Y)).
\]
The pure predecessor bill is thus \(O(uK_{\leftarrow}2^r)\)
on the good suffix profiles, including all earlier supports with
only a partial mark, only \(d\), only an outgoing atom, and any
mixture of those. No small outgoing reset is needed to pay the
majority-filler transpose. The support \(\{d,p\}\) that defeated
a per-fixed-mark claim is simply one term in (1).

Supports wholly before the reset have no factor \(u\); such a
support does not depend on any new label and is part of the
predecessor's already settled/purchased book. If that book is
not retained (e.g. it is conditioned on an S-owned guard),
its loss can be one and cannot be called a new crossing cost.

## 2. A positive outside event for the coefficient

At the equilibrium crossing, (1) is finite almost surely on the
strict past, not just on bounded rank words. Here is a direct
derivation if a backward coefficient is not already available.
Let \(\rho_{\mathrm{raw}}=\nu_c/M\), let \(\Theta\) be the own
proper-mask survival, put \(J=3^r u_h,\lambda=2/5\), and let
\(I=\tfrac12\int J^\lambda\Theta\,d\nu_c<1\) by M3 round 08.
Every stationary maximizing component obeys
\[
 \eta+\lambda \mathbb E\log J
 \le \log I,\qquad \eta=\log(P^\star/2)=0.
\]
Indeed \(\mathcal D(Q)\ge D(Q_0\Vert\rho_{\mathrm{raw}})\) and
\(f\ge-\log\Theta\). Substitute these in the variational identity
and apply the one-site entropy inequality to
\(\lambda\log J+\log\Theta\). All means are finite by the
exponential rank and \(-\log u_h\) raw moments, one-site entropy,
and \(\mathbb E f<\infty\). To avoid assuming ergodicity, condition
on any positive-probability invariant event: its law and the
complement are both maximizing because the finite-word mixture
entropy differs from the weighted entropies by at most one
binary entropy, so entropy **rate** and the full objective are
affine in this split. The conditional invariant mean of
\(\log J\) is therefore at most \(\log I/\lambda<0\) almost surely.

The backward ergodic theorem gives exponential decay of products
of \(2^{r_i}u_i\le J_i\) for sufficiently long strict-past spans.
Finite mean rank and the first Borel–Cantelli lemma give
\(r_{-n}=o(n)\), without an independence assumption. This proves
absolute convergence of (1). A deterministic quantile \(K_0\)
defines an outside, strictly past measurable event of positive
probability where \(K_{\leftarrow}\le K_0\); it is chosen **before**
the rare reset/mark chart. The parent’s outside-event support
result is what allows the reset chart on that event. The present
bound assumes the settled finite-board guard interface, not a
game with literally infinitely many completed heads.

## 3. P-ready survival and repeated carrier faces

For any fixed regular tag profile, measure the new crossing
exclusions using the ambient raw label product and bin-stable
gross weights. After restricting the earlier physical losses to
the event in (1), Markov gives bad marked rows of ambient mass
at most twice the lost tag fraction: a bad row has lost at least
half its raw (or bin-stable) positive completion gross. Apply
the corresponding uniform marginal inequality to each marked
corner of a joint donor. For \(q\) relevant projections and
marginal distortion at most \(C_m\), this removes at most
\[
  2 q C_m C\,u K_0\Sigma(B) + o(1)
\]
of the raw donor stock. From a simultaneously obtained ready
reservoir of density \(\rho\), choose this \(<\rho/4\), then
send the finite-board errors below \(\rho/4\).

If predecessor cross losses are instead already ineligibility
for some of the local proper-face guards, the half-cylinder
preparation proof tolerates them **provided it applies to the
actual eligible slices**. In the existing larger-to-smaller
insertion, let test \(T\) be the proper-cylinder intersection
at each substitution, \(\mathcal I_F\) the affected face's
predecessor-ineligible vertices, and \(\beta_F\) its proved
conditional local guard rate. The actual half/scalar bound is
at least \(\beta_F\mathbb P(T\cap{\rm elig})-o(1)\), hence at
least \(\beta_F\mathbb P(T)-\mathbb P(\mathcal I_F)-o(1)\);
intrinsic earlier-face eligibility is fixed by the other
required faces as in the original insertion. Iteration costs
at most the sum of the physical predecessor errors over the
finitely many faces. Every new such error contains a nonempty
postreset projection, even if it consists entirely of marked
atoms. Its loss is in (1); bounded extra copies from a union
over faces are absorbed before taking \(u\) small. Alternatively
include the prehits as exceptional vertex deletions in an
actual simultaneous shadow test with the appropriate incidence.
Just intersecting a counterfactual clean-board ready family
with the survivors is *not* a proof that the same policy still
prepares that family.

For a compound proper face of an actual repeated marked carrier,
use the old remote affine signature guard **if installed on that
footprint**, not a squarefree one-axis estimate for a repeated
divisor. All repeated marked labels use total capacity \(O(r)\)
in unit pin units, so the whole carrier has \(O(r)\) labels and
at most \(2^{O(r)}\) concrete subfaces. If the bounded regular
signature/band is admitted, its smallest repeated cost is
\(\le X\), its band upper scale is at most \(e^L X\), and the
fixed packet labels use at most \(O_K(e^L X)\) extra capacity.
Make \(u\) small so this is below half the omitted slack
\(\eta_h X_h\ge X_0/2\) at every crossing. Then the existing
aligned remote-union proof gives loss
\(O_K(X/(\eta_h X_h)+1/q_{\rm aff})\) averaged over its whole
packet cube in the correct marginals, with the same divisor
closure and on-hit authority. Summation gives
\(O_K(2^{O(r)}u K_0)\) and finite-board error. This uses the
existing packet cube/lift and guard hypotheses; it does not
build Hamming-compatible physical packets. A divisor containing
a genuinely outgoing atom is not a divisor of the marked-only
donor carrier, and a divisor repeating a marked bin is not a
divisor of a squarefree raw terminal tag. Thus there is no need
to multiply a compound-face bill by all arbitrary outgoing
subsets for this comparison.

## 4. Mixed old lows: first incursions versus existing debt

If an old low is part of the reset-contained target **and its
whole bin is an available uniform free variable**, the actual
old mixed aligned full-capacity service can be counted in the
same way. Its minimum is usually old, not new, but it is a
genuinely free pivot in this statement. Include the old variables
in \(B\) for (1), or use the following exact accounting when
all old \(L\) are smaller than all the new \(B\) (the actual
macro separation convention):
\[
 \Sigma(B\cup L)=\Sigma(B)+2^{|B|}\Sigma(L),\qquad
 \Sigma(L)=\sum_i2^{a-i}\ell_i
\]
for old log sizes \(\ell_i\) indexed increasingly, in the same
units. This includes old-only residual projections at crossing
ancestors. The required bound is on \(2^{|B|}\Sigma(L)\), not
just \(\Sigma(L)\). For bounded old rank and old total mass at
most \(A/X\), the residual estimate below controls this uniformly
on the good suffixes. If the old inventory can be huge, the raw
chronological scale bound \(\sum\ell_i\le A/X\) alone does not
control \(\Sigma(L)/(A/X)\).

The genuinely signed M3 mixed book uses \(Q_i=2^{a-i+1}P_i\),
\(E=\sum_iQ_i s_i\) in absolute logs, and current lower main W.
For first-incidence mixed fees the M3 per-exterior-mask estimate
has factor \(E/(W\eta_h X_h)\), with its actual remaining signed
discounts; summing masks adds \(A_h2^{|B|}\). In particular, if
the already paid lower interface provides \(E/(WA)\le M_0\)
for physical final budget A, the **size term** at the cut is
also \(O(u)\): on good suffixes
\[
 2^{|B|}A/X \ \le\
 2^{R+2}\Sigma(Y)\quad(Y\ne\varnothing).
\]
The full residual \(A/X\) is at most the smallest outgoing atom
and the subsets using that atom alone as minimum give
\(2^{|Y|-1}\min Y\); if \(Y=\varnothing\) use \(A/X=V'\).
Thus the fee's combinatorial size and denominator have the same
backward \(uK_{\leftarrow}\) factor. Any actual comparison in
discounted signed units has to keep the M3 discounts (or use
their own backward coefficient with the appropriate \(g_h\));
this is not a proof that a signed local liability vanishes or
that fresh gross is realized on its inherited stock.

**Existing debts and fixed bans are the term not proportional
to \(u\).** A physical old minimum \(z_0\) can already be banned,
or the old mixed cell can put its permitted hole at \(z_0\) in
every assignment of the other labels. If the inherited old
inventory fixes \(z_0\) or is supported on that residue, its
conditional fresh-gross loss is one even as \(u\to0\). M3
charges incurred \(P_i\) by the actual later mandatory halves,
not by a new far multiplier \(s_i/X_h\). A tiny \(s_i\) can make
its contribution to \(E/(WA)\) small without making \(P_i/W\)
small. Physically fixed low logs also do not automatically fit
a smaller reset at a frozen entering scale; compatibility with
the prescribed residual is a hypothesis. A chronological reset
scales the **new** word and crosses ancestor guards; it neither
resets the inherited signed book nor redistributes its old
labels. A genuinely fresh standardized lower interface, or a
separate paid bound on old incidence, remains necessary.
