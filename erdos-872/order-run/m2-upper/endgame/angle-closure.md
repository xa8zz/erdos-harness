# Angular closure by separated cuts and conditional fibre thinning

This supplies angular clearance for fixed-window replacements at
unchanged normalized exterior and for a fresh normalized suffix
graft with the same protected-cut conditions. It does not choose
or compare the common absolute output slab.

## 1. Conditions at protected cuts

In a finite canonical word, choose disjoint candidate windows
of fixed width and keep the incoming tiny-reset prime immediately
before each window immutable. Candidate cuts are just *before*
these reset primes. The terminal cut is just before its separate
terminal reset. Space all candidates and the terminal cut so that
there are at least \(L\) complete heads from the end of each
replaceable window to every later candidate/terminal cut.

At a cut of residual \(R\), the angular test at level \(\gamma\)
is
\[
      |D+kR|>\gamma R,\qquad k=-1,0,1,
\]
for every signed sum \(D\) on its preceding actual atoms with a
nonzero coefficient vector in \(\{-1,0,1\}\). Fix \(0<\gamma<1/10\).
When a candidate passes, its subsequent incoming-reset prime of
relative residual \(u<\gamma/4\) gives a **strong prefix** through
the reset: every nonzero prefix sign vector has sum of magnitude
greater than \(2uR\). For a vector using some earlier atom this
follows by subtracting a term of magnitude at most \(uR\) from
its buffered angular test. If only the reset prime occurs the
claim follows from its size. This strong prefix cannot take part
in a violating sign vector at any later cut, under **any**
normalized continuation fitting its residual: the whole later
signed mass including the \(kR_{\rm cut}\) term is at most \(uR\).

Use a past-only second test at any protected cut. For every
preceding candidate-window *end*, let \(S\) be the segment from
that end to the cut, of head length \(m\). Require
\[
        \prod_{h\in S}\widehat J_h \le K e^{-\kappa m}.       \tag{B}
\]
Here product notation uses whole block envelopes (defined in §3)
and ordinary singleton factors in immutable intervals. It is
enough to test these endpoints, not partially edited blocks.
Both tests refer only to the actual past and fixed nominal scalar
parameters. No hidden seed label or future rank is used. Protect
all later cuts that currently pass both tests and the terminal
cut, which is required to pass both.

## 2. Quantitative conditional loss at one replacement

Normalize the budget after the current incoming reset to one.
Keep the chosen concrete marked tuple \(E'\), total \(t<1/2\),
fixed, and write \(z=(z_i)\) for the **unpinned absolute costs
inside the replacement window** in these units. They include the
majority filler and the cheap-prime padding. Its output is
\(w(z)=1-t-\sum z_i\), with \(0<w\le w_{\max}<(1-2t)/4\).
Restrict the replacement integration to a uniform compact
full-dimensional interior patch in \(z\); the local absolute
coordinates and normalized reset coordinates have a nonsingular
triangular change of variables. Pick all finite families with a
positive coordinate-width bound. Standardized prices/positive
fibre weights on this patch have an upper bound relative to its
raw-coordinate volume and a positive lower total, up to the
**same exterior price factor**. The fixed-exterior window
comparison provides such lower/upper estimates before angular
deletion. Even bounding a deleted price by 1 and using the
whole marked lower for comparison suffices here; the resulting
constant is allowed to be enormous but fixed at the mark scale.

Choose the common chart perturbation so that all nonzero signed
coefficient vectors on every marked tuple have magnitude at least
\(\Delta_*>0\). This is possible within arbitrarily tiny
one-sided chart widths. Use one independent tiny offset per
Hamming coordinate shared by all its options, and an independent
offset for the common pin. Every sibling uses each coordinate
once, so these offsets preserve the common total among equal
census siblings. Each internal nontrivial sign vector has a
nonzero linear coefficient on an offset; the finite family of
proper hyperplanes cannot cover an open positive-perturbation
box. Then retain smaller buffered intervals. \(\Delta_*\) can be
extremely small; it will dictate **spacing** \(L\), not an
additional rare residual requirement on the marked local integral.

Fix one entire normalized exterior and one protected later cut.
Its middle segment \(S\) (after the replaceable window through
that cut) has \(N_S\) atoms, normalized residual \(U\), and
at most \(3^{N_S+1}\) values of
\(q=\sum_{i\in S}\sigma_i x_i+kU\), with \(|q|\le1\).
The prospective bad angular strip for a choice of signed
coefficients \(\sigma\) on the window is
\[
 \left|b+\sum_i \sigma_i z_i + q w(z)\right|
                       \le \gamma w(z) U,\qquad
 b=\sum_{i\in E'}\sigma_i x_i .                            \tag{A}
\]
All nonzero coefficients on the strong prefix have already been
excluded. For the remaining possibilities:

* If the signs on the free \(z_i\)'s are nonconstant, some
  slope \(|\sigma_i-q|\ge1/2\). Conditioning on the other
  coordinates, (A) is contained in an interval of length
  \(O(\gamma w_{\max}U)\).
* If all the free signs equal \(s=1\) or \(-1\), the left-side
  expression is \(b+s(1-t)+(q-s)w\). Its first two terms have
  magnitude at least \(1-2t\), and the last at most \(2w_{\max}\).
  No violation is possible after the fixed tiny-output margin.
* If all free signs vanish and \(b\ne0\), a violation implies
  \(|q|\ge\Delta_* /(2w_{\max})\), provided
  \(\gamma w_{\max}2^{-L}<\Delta_*/2\). Consequently varying
  any free coordinate again bounds the interval length, now by
  \(O(\gamma w_{\max}^2 U/\Delta_*)\).
* If also all pinned signs vanish, the inequality concerns
  only \(q/U\). It is inherited from the pre-edit cut's angular
  property by keeping the edited window and prefix coefficients
  zero. The trivial case where just \(k\ne0\) is automatically
  safe; the completely zero vector is not tested.

The strip unions, after multiplying by the upper/lower marked
weight bounds and the finitely many choices of signs within the
window, remove at most
\[
     C_{\rm mark} \, 3^{N_S}U
       = C_{\rm mark}\prod_{h\in S}J_h
       \le C_{\rm mark} K e^{-\kappa m}                     \tag{C}
\]
of the **actual positively weighted marked fibre** for this
fixed exterior. This is not a global probability bound or a
claim about null ties. It is independent of the rank, shapes
and length of the fixed exterior beyond (B), and of its
prospective suffix price. The constant also works with a
bounded tilt/positive reward spread, or with the nominal
reference used before adding a bounded-comparison reward.
Apply a union over every later already-good cut and every
signature that needs to share the same local parameter choices.
The penalty is at most
\(C'_{\rm mark}K\sum_{m\ge L}e^{-\kappa m}\), since there is
at most one cut at each head length. Choose fixed \(L\) to
make this \(<1/2\). Restricting standardized replacements to
the survivors costs at most a factor two on the original
conditional lower. **No change to the marked outgoing
residual scale or to the terminal angle budget is made.**

The same proof handles a normalized fresh-grafted exterior if
it meets the protected-cut requirements through its current
pre-edit representative: in particular, all its pure normalized
suffix sign tests at designated cuts, and (B), must hold. An
arbitrary graft with a bad pure-suffix sign or a retrospective
new cut not tested before cannot be fixed by changing the
current window.

## 3. Uniform backward tests through all substitution states

For a potential replaceable block \(B\), set
\[
 \widehat J(B)=
   \max\left(\prod_{h\in B}3^{r_h}u_h,\ b_{\rm std}\right)
\]
when its actual local geometry permits this replacement; take
the actual product otherwise. The standardized bound \(b_{\rm std}\)
is fixed uniformly across its family, including all future
angular thinnings. A standardized block cannot introduce a
different promotable template. Thus all these envelopes are
unchanged or decrease in any edit. Every test (B) at a different
cut that held before the edit still holds. No need to control the
post-edit value by a hidden original seed.

To see that (B) need not be an unlikely additional global
condition, let \(I_J<.968\) and \(\lambda=2/5\) be the M3
critical fractional moment. For a candidate block of width s,
\[
   \int \widehat J(B)^\lambda\,d Z_s
       \le I_J^s+b_{\rm std}^\lambda Z_s .
\]
Here \(Z_s\) is the actual after-half isolated block integral.
Choose the existing constant \(K'\) in \(V'\asymp a2^{-K'r}\)
larger than \(\log_2 3\) by fixed room. Since the total
standardized rank is \(r+O(s)\), \(s=O(\log r)\), we get
\(b_{\rm std}\le e^{-c_1r}\). At large r the displayed integral
is \(\le I_1^s\) for any fixed \(I_J<I_1<1\), using
\(Z_s\le A^s\). This no longer needs a tail bound involving
inflated per-head \(3^r\) factors. Singleton immutable heads
already have the original moment. The same proof applies if
the block includes the immutable incoming reset, changing the
bound by a fixed factor.

Split at whole block boundaries, drop cross coupons, and use
the record/quasi-record prefix ratio of the cut. For any test
segment of length m ending at such a cut,
\[
 \mathbb E\big[(\prod_{h\in S}\widehat J_h)^\lambda\big]
                   \le C_0 (I_1e^\delta)^m .
\]
Therefore (B) fails with probability \(O(K^{-\lambda})\)
uniformly, taking fixed \(\kappa>0\) with
\(I_1 e^{\delta+\lambda\kappa}<1\) and summing over lengths m.
The constants can be picked before the tiny chart perturbations
and the spacing L. Spacing only thins the deterministic
candidate positions, not the sampled paths. Candidate cut
prefix banks at record lengths have arbitrarily high angular
test probability, for fixed sufficiently small \(\gamma\),
by M3 `59db708`. The same is true for a terminal record or
quasi-record cutoff. These tests are compatible with the
common-record-pair extraction of `closure-fibre-audit.md`:
thin its linear list to the required spacing (losing just a
fixed factor), impose both tests on the record prefix before
inserting the tiny incoming reset, and use the quasi-record
angle/end moment estimate at the terminal. Its uniform prefix
marginal bound transfers the high probability of eligible
prefixes to the sampled large words. This uses the finite
record-law proof; no uniform angular conditional law of the
infinite stationary Gibbs state is assumed.

Under iterative closure, at an actual good gate the rule adds
the current standardized family restricted to those members
preserving every currently good later gate and the terminal
cut. (C) guarantees a positive uniform conditional reference
on each actual foreign exterior. Earlier cuts are unchanged;
later backward/rank flags cannot increase; their angular
flags in force are preserved by the strip rule. Some new flags
can appear. Treat these using the actual new state, not an
initial hidden mask. Each window switches only once to its
own standardized family, no longer creating a new kind of
template at this position. Thus the restricted closure works
for arbitrarily many allowed substitutions in the fixed
finite word. Existing local positive bonuses at later good
gates do not disappear. After the terminal test, a terminal
reset with residual below \(\gamma/20\) in relative units
gives the terminal gap with arbitrary smaller subsequent
low inventory in the stated total-budget range.

For concatenation of several independently completed letters,
put a fixed normalized seam reset in a compact interval below
\(\gamma/20\) after each protected letter-ending cut (or give
the next letter that immutable first head). The same strong
prefix argument then separates sign vectors first differing
in earlier letters, regardless of later letter lengths,
geometries or replacements. This is a fixed per-letter
positive mass/price charge chosen from \(\gamma\) before the
Hamming rank; it is not a cost growing with the number of
internal windows or depending on \(\Delta_*\). Without such a
seam, the per-letter angular tests by themselves do not certify
cross-letter angular clearance; one would have to use the
protected-cut rules at whole-macro level instead.

## 4. Physical perturbation and separate output issue

Perform the comparisons at twice the needed physical angular
tolerance. Coordinatewise fixed-ratio prime label bins change
normalized atom logs by \(O(1/\log N)\); on the eventual
fixed finite compact menu, all required residual scales are
positive, the atom count is bounded, and every tested signed
expression changes by \(O_{\rm menu}(1/\log N)\). Thus a
large enough board preserves the required smaller margin and
all the buffered pinned sign gaps simultaneously. This
directional margin argument includes all substitution states,
not only the original seed or representatives.

An arbitrary subsequent output clipping can preferentially
remove the surviving chart, which is not claimed away. A
buffered output selection that retains the whole local window
patch preserves the result. There is also a useful **conditional
exact-output variant**: if another argument supplies a
uniformly nondegenerate interior slice with \(\sum_i z_i\)
fixed and the same normalized exterior, then all free-constant
sign vectors are invariant between pre- and post-edit, using
the same sign on every pre-edit free atom. Nonconstant vectors
have slope \(\sigma_i-\sigma_j\) of magnitude at least one in
a swap direction on the fixed-sum slice. The same bound (C)
applies with interior slice widths/density constants. No
assertion is made that such slices exist at every prescribed
absolute output, or at a grazing boundary.
