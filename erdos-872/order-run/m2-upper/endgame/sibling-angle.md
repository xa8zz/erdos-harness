# Same-output sibling masks: a priced invariant angular filter

At exact local output \(U\), that part of the angular condition
which has zero signed coefficients on the free window atoms
is invariant for the *same* pinned tuple. To make it invariant
across nominal siblings and later edits, use the following
finite language, not signed differences between two siblings.

## 1. The sibling mask language

For each disjoint, recognized candidate window, allow either
its actual complete signed masks, **or** a signed mask of the
pinned atoms of **one** of its finitely many nominal sibling
profiles. The latter modes contain no free window atoms.
Use all combinations over different windows; never take two
sibling profiles in the same window. At a protected cut
test every nonzero tagged coefficient vector in the language,
including the \(kR_{\rm cut}\) term, as in the protected-cut
argument. Earlier letter/seam guards use the same convention.
The invariant masks of other windows are left unchanged by a
same-output edit: their absolute input/output, raw exterior
labels, nominal sibling mapping, and window boundaries are
unchanged. Local decoding must give the actual disjoint window
boundaries (potentially of different permitted head lengths);
do not read them off a hidden original word.

Use one independent offset \(\theta_i\) per coordinate, shared
by the possible options at that coordinate (and a common pin
coordinate). Each sibling then has costs
\(x_i^{(j)}=\theta_i+c_i^{(j)}\) with identical total cost,
because the option choices have the same census. The following
linear-algebra fact resolves the identity issue. A signed
pinned vector is constant under all swaps
\(\theta_i\leftrightarrow\theta_j\) preserving \(\sum_i\theta_i\)
if and only if its coefficient vector is constant. If all
coefficients are \(+1\) or \(-1\), the signed value is exactly
the corresponding **actual** full pinned sum. The zero vector
contributes nothing. Thus the genuinely new virtual signed
vectors have a nonzero unit-or-larger slope in a swap direction
**even when both the total pinned cost and the block output
are held fixed**. The unavoidable equality between the totals
of two siblings would arise only by allowing both in the
same window, which is not a physical mask and is not tested.
Independent within-chart coordinates of distinct window
instances matter; a common integration variable tying their
offsets together is not the required raw product law.

Put \(Q_{\rm eff}\) equal to the maximum number of admitted
virtual profiles at a window (all interpretations if needed),
and \(\Lambda=1+Q_{\rm eff}\). This is finite: atoms in marked
bins cost at least \(a>0\), so at most \(1/a\) can occur in one
window even when foreign ranks are unlimited. A window that
permits virtual masks already contains a whole actual pinned
tuple. Its actual-plus-virtual sign choice count is therefore
at most \(\Lambda 3^{N_B}\) for its actual atom count \(N_B\).
With immutable spacing L, a suffix of m heads has at most
\(\Lambda^{1+m/L}3^{N_S}\) candidate offsets. For states
with variable actual head clock, use the same lower bound in
terms of its immutable intervening heads. The proof only
uses a count of disjoint, separated decoded windows.

## 2. Price in the finite Gibbs pre-law

At any record/quasi-record prefix-bank cut, actual-only
failures still have the original M3 `59db708` bound. The
additional failures use a virtual window, at least L heads
from the protected cut. Consider the first nonzero signed
contribution in the tested word.

* If it is in an actual head, the far-from-end M3 proof applies
  to that head verbatim, with at most
  \(\Lambda^{1+m/L}\) extra suffix offsets at distance m.
  For the exceptionally small leading \(u_h\) part of that
  proof simply ignore the signs, as M3 already does. For the
  other part its fractional moment sum acquires the geometric
  factor \(\Lambda^{\lambda/L}\) per suffix head, in addition
  to the original \(e^{\delta+4\lambda e}I_J<1\).
  Here \(m\ge L\) because some later virtual window is used.
* If it is in a virtual window, replace a constant sibling
  sign by the identical actual pinned sign, so we need only
  consider a nonconstant virtual mask. At that whole window
  normalize entering capacity to one, write w for its output,
  and condition on a normalized suffix of m heads and
  residual \(U_S\). Its prospective bad form is
  \[
       \left|\sum_i \sigma_i x_i^{(j)} + wq\right|
                  \le \gamma w U_S,\qquad |q|\le1 .
  \]
  Fix all actual absolute atoms except two marked ones with
  differing signs; use their sum, equivalently w, and one of
  them as coordinates. The Jacobian is one and the bad
  interval length is \(O(\gamma w U_S)\). The absolute raw
  density on the block is \(w^{-c}\prod dx_i/x_i\): the
  normalized-head tilt telescopes and the relative-to-absolute
  change is triangular. Both distinguished marked atoms
  have cost at least a. The other marked atoms have a fixed
  finite integral. All remaining unpinned atoms of the
  block are at least w because their canonical heads
  finished before that output. After assigning typed pinned
  positions, use the symmetry factorial on the remaining
  absolute atoms and sum their scalar reciprocal integrals:
  \[
   \sum_{b\ge0}\frac1{b!}
               \left(\int_w^1\frac{dx}{x}\right)^b=w^{-1}.
  \]
  The canonical grouping of a sorted absolute list is
  intrinsic. Thus extending its raw integration in this
  bound does not multiply by a head-arity partition
  count. If needed sum the finite possible code lengths
  separately. Dropping all local coupons, the cost per
  suffix offset is at most
  \[
       C_{\rm mark}\gamma U_S
          \int_0^1 w^{-c}\,dw=O_{\rm mark}(\gamma U_S).
  \]
  There is no lower cutoff on w, foreign rank bound, or
  assumption of a uniformly positive conditional pinned
  density. This is an **upper** on the actual positive
  pre-law strip, not a comparison after adapting to that
  strip.

For the second case also cap by the finite whole raw block
mass \(M_{\rm block}\), and take the fractional interpolation
\(\min(M_{\rm block},x)\le M_{\rm block}^{1-\lambda}x^\lambda\).
Drop cross coupons, use the record ratio for the preceding
piece and the \(J\)-moment for the isolated suffix. The total
extra virtual-leading loss, normalized by the critical
partition, is bounded by
\[
 C'_{\rm mark}\gamma^\lambda\Lambda^\lambda
      \sum_{m\ge L}
          (e^\delta I_J\Lambda^{\lambda/L})^m.
\]
The actual-leading part has the M3 small-u tail and the
series with \(e^{\delta+4\lambda e}\) just described. All
converge and tend to zero by increasing L. One may make the
extra loss smaller than a fixed rare-mark tolerance **after**
choosing the chart and its siblings, keeping the original
angular threshold \(\gamma\) and terminal-reset bill. This
estimate is per protected cut; the global word is required
to pass its terminal cut, and candidate cuts that fail are
skipped. In a common-record-pair extraction, use the prefix
marginal/Markov bound on the number of failed candidates, not
a union rejection across a linear number of cuts.

## 3. Conditional fibre and iterative closure

At any currently good gate, the tiny incoming reset protects
the generalized prefix through it just as for actual masks:
the signed mass of each virtual window is bounded by its
consumed mass. For a later currently good cut, pure suffix
masks are unchanged. With all free signs zero the current
window's contribution is one of the virtual pinned modes
already checked, **for every sibling**. Constant nonzero
free signs are separated by the sub-half gap:
if the normalized output is w, then
\[
 |b+s(1-t)+(q-s)w|\ge1-2t-2w
 \qquad(s=\pm1).
\]
Only nonconstant free signs need same-output thinning.

On the short branch with free \(v\) and \(q_1=v-U\), the
nonconstant signs of \(d=1-t-v\) and \(q_1\) give a unit
or larger slope in v. On a long cheap-prime branch, write
\(R_0=v,R_\ell=U,q_i=R_{i-1}-R_i\). If the signed cheap
prime coefficients are not all equal, an adjacent sign
difference gives \(|\partial_{R_i}|\ge1\). In log coordinates
the derivative is at least U. For a cheap residual ceiling
\(\epsilon_0\) the allowed logarithmic gaps have lower
bound \(a_0=|\log\epsilon_0|\), and at fixed v their total is
\(\log(v/U)\). On the full positive simplex with excess
\(L_{\rm eff}=\log(v/U)-\ell a_0\), the projection onto
the other \(\ell-2\) free log coordinates has volume at
most \(L_{\rm eff}^{\ell-2}/(\ell-2)!\). A strip of
absolute width tolerance \(\eta\) therefore removes at most
\(C(\eta/U)(\ell-1)/L_{\rm eff}\) of its log volume.
When all cheap-prime signs equal s and only the majority
sign differs, their sum is \(s(v-U)\); use the free v
interval instead as on the short branch. If \(L_{\rm eff}\)
is bounded below by a fixed multiple of \(\ell\) throughout
the v interval, its simplex volume varies by only a fixed
factor there. In both cases the true conditional positive
weight is comparable to this tested volume times its
common exterior price, with fixed chart constants: the
v and reciprocal weights are bounded on their patch,
\(\prod (1-R_i/R_{i-1})^{-1}\) is between 1 and \(e^{O(\ell)}\),
and the cheap-head price is bounded in log by \(O(\ell)\)
on the full simplex. The local mark price and the after-half
constant are the same factors as in the marked reference.
At a later cut \(\eta=\gamma U U_S\), so the uniform removed
fraction per offset is \(O_{\rm mark}(U_S)\), independently
of how extreme this exact U is. This requires the admitted
short/long parameter families really contain the stated full
v and simplex sets with that slack, not a thinning that cuts
them down to hostile angular subsets.

Use the previous backward cut envelope at all good cuts,
measuring distance in immutable heads if necessary. After
counting virtual suffix offsets the conditional loss
over the protected later cuts is now at most
\[
   C_{\rm mark} K\Lambda\sum_{m\ge L}
        \exp(-(\kappa-\log\Lambda/L)m).
\]
Increase L once to make this <1/2 along with the pre-law
conditions. This gives a conditional weighted lower for
**every admitted fixed exterior and exact output** on
these chart families. It does not require the pre-law strip
event to be uniformly small conditional on pinned coordinates:
failures of the invariant mask test were excluded or marked
inactive in the earlier common guard rule. At each edit
retain all previously good future cuts, using the actual
language/backward flags, then allow newly good cuts. Since
the output is unchanged and the local virtual catalogue
does not grow to new templates, the state can be updated
without reverting to a hidden original word. An arbitrary
new graft has to arrive with the appropriate normalized
pure-suffix/virtual-angle certificates or satisfy the pre-law
tests in the graft stock. Angular tests do not grant a
new exact-output library or clock legality.

For actual fixed-ratio labels, use strictly buffered nominal
angles and affine template offsets; after the finite menu,
all sibling charts, and positive slate endpoints are chosen,
the realized normalized atom logs move by
\(O_{\rm menu}(1/\log N)\). The tested differences have the
same bound, so take N large after the smallest actual
residual scale and required angular margin. The analytic
unrestricted integration uniform in \(U\downarrow0\) is a
separate upper/lower estimate, not a demand for uniform
finite-label error at zero.
