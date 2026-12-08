# The quantitative nominal fiber survives one-sided near-optimal thinning

All conditionals here concern *completed earlier canonical heads*.
Neither S's observed within-head actions nor an already selected
future/physical child fiber is being conditioned on.

Fix the marked rank \(r\), its compact unequal-bin Hamming parameter
box, and an observation threshold \(t<1/2\). First fix any finite
root rank cap \(K\ge r\) that admits the two marked roots. Let
\(\pi_{K,D}\) be the exact, unthinned, full-coupon Gibbs law on \(D\)
permitted roots, with product tilted raw reference. Suppose
\(D(q_D\Vert\pi_{K,D})=o(D)\). A whole-word or fractional thinning
that retains \(\exp[-o(D)]\) of the unthinned mass satisfies this
assumption. The constants in the *order of limits* matter: \(r\)
first, then \(K\), then predictively sufficient finite lookahead,
then \(D\) large. No rate of KL convergence uniform in \(K\) is
required.

At a common older prefix, delete from the full remaining log energy
the coupons already priced before the ordinary \(t\) decision. This
defines the *nominal* post-weight reweighting \(H=\exp(F_{\rm pre})\)
of the full Gibbs conditional. Old-only constants cancel. As in
`factored-fiber.md`, the pre family consists of current-parent
subsets of cost at most \(t\), plus any already priced older-proper
cross masks. For this nominal statement the rule for a given mask
depends on its own coordinates and the known prefix, not on an
unseen future tail. The full reference and its retained law must use
the **same** reweighting. If \(q_D=f_D\pi_{K,D}/\pi_{K,D}(f_D)\),
then a conditional post-weight computed under \(q_D\) is the
physically thinned *nominal* post-weight divided by one common scalar
\(\pi_{K,D}(f_D\mid P)\). This scalar cancels between siblings.

**Uniform cylinder approximation at fixed cap.** There is a finite
\(C_K\) independent of the prefix, word length and remaining depth
such that \(1\le H\le\exp C_K\). Keeping only pre masks through
the next \(\ell\) roots gives a prefix-measurable \(H_\ell\) with
\(\sup|H-H_\ell|=O_K(2^{-\ell})\). To see this, group a pre mask by
its first incomplete head. Since a whole current head costs more
than \(1/2\), this first omission is no later than the first current
head. At that earlier unit budget a missing atom leaves at least
\(2^{-K}\) of slack and all completely included older atoms are
compulsory once. For a \(k\)-element subset of later coordinates
one-copy slack permits extra counts
\(\lfloor 2^{-K}/(k x_i)\rfloor\), so its reciprocal charge is at
most \((k2^K)^k\prod_i x_i\). Fold the at-most-\(K\) coordinates
of the first incomplete head into this subset. With at most \(K\)
atoms per halving, the elementary symmetric sums have bound
\(2^{-k^2/(2K)+O_K(k+\log k)}\) as in the audited bounded-rank
cut comparison. Requiring at least one coordinate beyond current
depth \(\ell\) gives an extra total factor at most \(2^{-(h+\ell)}\)
when the first omission is \(h\) heads before the current head,
using the order-\(k-1\) elementary sum for the rest. Sum over
\(k,h\) and use \(\log(1+y)\le y\). For the untruncated total,
charge only masks with at least one current/future coordinate and
use \(\ell=0\); earlier-only masks were removed at the outset.
The resulting constants need not be remotely competitive with the
Hamming ratio. They are used only to set the needed TV tolerance.

**Predictive post-weight comparisons.** The chain rule and Pinsker
give
\[
 \frac1D\sum_{i\le D-\ell} \mathbb E_{q_D}
    \|q_D(X_{i+1:i+\ell}\mid P_i)
      -\pi_{K,D}(X_{i+1:i+\ell}\mid P_i)\|_{\rm TV}=o(1)
\]
for fixed \(\ell\): in the KL bound each conditional step is counted
at most \(\ell\) times. A pinned E and the intrinsic exit through it
are fully observed in \(j_0=1+\lceil\log_2(1/a)\rceil\) roots,
where \(a\) is a lower bound on its least normalized atom. On these
roots the number of candidate E projections of any fixed signature
is bounded by \(\binom{Kj_0}{r}\). Counting all such projections,
or just its marked \(d\mid E\) completions with the prescribed
residual, gives two finite positive intensity measures on the E
parameter space. For \(\ell\ge j_0\), weighting by \(H_\ell\)
and pushing forward changes conditional TV by at most a fixed
factor \(\binom{Kj_0}{r}e^{C_K}\). Replacing \(H_\ell\) by \(H\)
in both measures costs arbitrarily little by first taking \(\ell\)
large. Thus the average conditional \(L^1\) difference of the
**post-weighted**, future-integrated densities for the thinned
and full laws can be made arbitrarily small. Merely using raw
one-step predictive TV without this reweighting argument would
not justify that conclusion.

**Uniform nominal spread on good prefixes.** At a prefix with
\(2^{r+1}A(P)\le O(1)\), the full-law marked density in every
prescribed sibling box is at least
\[
    a_P=c_r\,Z_{K,n-2}/Z_{K,n}(P),
\]
where \(n=D-i\), \(Z_{K,n}(P)\) is the conditional partition with
the old-only energy removed, and \(c_r>0\) depends only on the
chosen mark. This is exactly the marked lower in `factored-fiber.md`
in conditional units. Since \(Z_{K,n}(P)\le Z_{K,n}\le
M(c)^2Z_{K,n-2}\), the threshold \(a_P\) has a positive lower bound
independent of \(P,n,K\). The full-law total density is at most
\(a_P\,\exp(O_\Delta(r+\log r))\), on the same units and compact
boxes. Each sibling projection of the common donor parameter law
has bounded density relative to the E-coordinate measure (fix
shared offsets, then the \(r\) base coordinates give a nonsingular
affine chart). Markov's inequality and a finite union bound therefore
give, on prefixes with sufficiently small intensity \(L^1\) errors,
a fixed positive measure of common donor parameters on which the
thinned marked density is \(\ge a_P/2\) and thinned total density
is \(\le a_P(\exp(O_\Delta(r+\log r))+1)\), simultaneously for
all siblings. The number of them can be huge but is fixed *before*
choosing the TV tolerances. Absolute errors are compared with a
uniform positive lower bound for \(a_P\); its potentially larger
actual value is harmless.

Good incoming prefixes themselves have positive density uniformly
in \(K\) before taking these tolerance limits. The Gibbs reference
identity and the clipped prime-only lower partition give
\(\mathbb E_{q_D} F_D=O(D)+o(D)\), uniformly in the rank cap of the
reference bound. Since \(A(P_i)\le4I_{i+1}\) and the ledgers are
disjoint, a positive fraction of prefixes have \(A(P_i)\le A_0\).
On those the true conditional mass of a next prime in a fixed tiny
reset interval is uniformly positive by `incoming-reset.md` (the
rank-one current, any future, and \(Z_{n}\le M(c) Z_{n-1}\)).
One-step predictive TV transfers this positive fraction to \(q_D\).
Choose that interval tiny enough that the resulting prefixes satisfy
the displayed marked condition. Applying the longer forward-TV bound
on all positions loses only a vanishing fraction for fixed positive
tolerance. The bounded number of final positions is irrelevant.

**Boundary.** A checksum on the sum of marked signature colors
modulo \(m\) costs only \(\log m\) per *whole word*; one residue
retains at least \(1/m\) of its partition. With past **and** future
fixed it leaves at most one marked sibling, even in a fully valid
nominal normalized library. Thus this causal integral statement
cannot be promoted to arbitrary exterior- or physical-history
conditional comparability. In particular it does not show that
actual S-chosen earlier holes preserve this density on the physical
donor stock, nor pay a required mixed-cell response.
