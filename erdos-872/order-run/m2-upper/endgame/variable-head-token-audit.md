# Variable-head tokens: physical stopping and a buffered exit

Counting complete tokens rather than heads is not a defect
in the M3 owner or signed book. The sufficient conditions
are a **prefix-decidable public parser**, one shared physical
cutoff at macro entry, and a **buffered common absolute
exit**. Matching an absolute output removes one major
substitution problem, but is not itself the physical buffer.

## 1. The parser must stop on evidence already present

Use the actual canonical head sequence as the alphabet.
At a publicly recognized token start declare an upper bound
on the number of heads read before deciding, and require
that no branch can end before the evidence deciding its
own end. More formally: if an admissible word ends its
current token after \(j\) whole heads, every admissible
word sharing that complete prefix has the same token end.
A later word may trigger fallback only when this does not
revoke an endpoint the shared prefix already declared.

The proposed short branch is compatible with this rule:
read the three canonical heads \(d\mid E\mid p\); test the
predeclared intrinsic \(v\) intervals then, and read head
four to test purity and the **public** absolute residual
condition \(U\le\mathrm{cut}\). If the test passes, stop at
four; otherwise latch the default continuation. The default
and any longer \(s+1\) branch must not end before those
tests are available; in particular use \(s\ge4\) for the
four-head test. If default is also allowed to end at four,
both outcomes must have the same physical endpoint there.
A delayed test searching for the pin in a foreign raw
prefix can be completed by \(s\): after enough canonical
halvings the residual is below the **least** allowed
relative pin, so it either appeared or cannot appear in
that token. Use a strict margin at that threshold.

Here “public absolute” matters. Residual means the
remaining budget from the actual physical starting
prefix and current complete heads (with its bin-stable
nominal implementation). The cut may depend on the
known macro entry, public token ordinal and earlier
completed prefix, never on which **later source suffix**
this trace will be paired with. The same four heads cannot
be a stop in one prospective continuation and a fallback
in another because one later tuple has a more convenient
matching \(U\). A predicate that checks the fifth head
before declaring a four-head endpoint gives an immediate
counterexample to intrinsic macro ownership.

Use strict clearance or a public bin-stable rounding rule
for the mode tag, normalized \(v\) division, absolute
output inequality, and pure/head-closing tests. Actual
physical ownership can be deterministic and still break
the old whole-bin exchanges if some labels in one nominal
bin choose the short branch and others choose fallback.
Keep one immutable physical bin/packet system and common
macro cutoff; do not specialize the physical response to
a hidden prospective token mode.

## 2. Ownership of an incompletely decoded generator

Fix an exact physical generator \(g\) dividing any
admissible completion. Peel its intrinsic complete
**raw canonical heads**. Canonical completeness is
intrinsic here: a feasible completion containing a
closed head has the same head there, because its whole
remaining budget is less than that head's least atom.
On this common raw prefix, parse the definitely
completed tokens. Their endpoints coincide in any
completion by the prefix-decision property.

If the last few complete raw heads in \(g\) are not
enough to decide the next token, those heads still
belong to the same open macro, whose actual entry
and high/low cutoff are already known. Its exterior
owner is the first omitted **raw head** after the
common peeled prefix. No rule needs to decide the
eventual new token length at that point. When the
\(m\)-th token does close on a prefix of \(g\), it closes
for all completing traces: that one actual prefix
opens the child, at its proper frontier activation.
If \(g\) contains only an incomplete next head, it
does not enter any alternative child, just as in M3.

This is why scheduling a macro by the first \(m\)
recognized tokens is allowed but re-partitioning
identical raw heads differently for different future
comparisons is not. Virtual joint skeletons inherit
this parser and the genuine existing outer prefix;
they still cannot launch a synthetic child. Any
prehit to a true complete endpoint before its
activation remains the old prepaid/inactive prefix
case, not another immediate reply.

An ordinary paid row may aggregate continuations
that *eventually* have different token modes, head
counts, and future mandatory discounts. Sum those
termwise signed after-stakes before it is served.
The reply may not depend on which future mode is
actually realized. Proper-support guards, shared
mixed cells and extrema are keyed by the actual
physical prefix and footprint, as in the augmented
registry; the future declared token is not in the
row key.

## 3. Absolute output: what matching really buys

At a token starting with absolute budget \(Y\), let its
special intrinsic exit be \(vY\). A one-prime reset to
absolute output \(U\) uses an atom of log size
\(vY-U\). It is a pure canonical head iff
\[
                         U<vY/2 .
\]
Choose a strict buffer. A source with \(s\) canonical
heads has output at most \(2^{-s}Y\), so a fixed positive
intrinsic exit interval can accommodate all such outputs
once \(s\) is long enough. Similar inequalities must be
checked for the split \(s+1\) mode. Saying the \(v\)
intervals are disjoint only decides the grammar; it
does not prove that the desired pure reset fits.

Exact per-token **nominal absolute** output matching
has a real benefit: replacing a token no longer
rescales the subsequent outside suffix, and with the
same token boundary its public remaining token clock
agrees. This works compositionally for the macro.
For actual distinct prime products, literal equality
of \(\log(N/P)\) would mean equal integers \(P\); the
physical realization must use stable nominal
bin-endpoint residuals or a common buffered slab
(and account for the rounding shell), not posit new
distinct tuples with literally identical products.

The actual M3 scale requirement for an entry budget
\(X_0\) is fixed \(\tau\) with **all** scored macro atoms
above \(2\tau X_0\), and the total child residual below
\(\tau X_0/2\). Here are two concrete pitfalls.

* If `cut` is the *macro's low cutoff* and a nonfinal
  token can already stop below it, later heads do not
  become new highs. E.g. with \(\tau X_0=.1X_0\),
  an internal token exiting at \(.04X_0\) leaves every
  subsequent atom at most \(.04X_0<2\tau X_0\).
  It cannot continue the same fixed-\(m\)-token high
  macro. An internal token matching cut is a different
  threshold, or the permitted intermediate endpoints
  must stay on the high side.
* Equal final output does not by itself give the
  fourfold buffer. A final ordinary prime of size
  \(.51Y\) leaving \(.49Y\) is canonical, but no cutoff
  can put that prime above \(2\tau X_0\) and the
  \(.49Y\) output below \(\tau X_0/2\).

A sufficient implementation is to retain the **old
final ordinary reset outside the replacement window**.
Choose a common preterminal absolute slab
\([L,H]\) for the source macro and require every
replacement to preserve its preterminal output.
Every earlier completed canonical atom is at least
that branch's preterminal residual, hence at least
\(L\), regardless of the head count. Choose the
reset's output slab and \(\tau\) so that the reset's
smallest possible atom \(L-\sup U_{\rm out}\)
is above \(2\tau X_0\) and
\(\sup U_{\rm out}<\tau X_0/2\). For example first
take \(\tau X_0=L/4\) and then take
\(\sup U_{\rm out}<L/16\) with actual slack.
The reset can be a public closing operation (or
a distinguished final token); **no child opens
between the token count and that reset**. If no
extra reset is used, impose the same condition on
the last token's own qualifying reset across all
allowed branches. Per-token matching preserves an
already chosen absolute slate; it does not create
one from an uncontrolled range of source outputs.

## 4. Signed end book is per actual trace

Write \(D\) for the actual number of closed heads
of this macro, including the closing reset if used,
and \(B=\sum_{h=1}^{D}r_h\). One mandatory half is
paid at each actual complete head, not at each
token. Before a shared ordinary or mandatory job,
sum each contributing trace's after-stake with
its own number of later halves and coupons. There
is one physical reply to that job. No term may
move to a lower program before the publicly
recognized macro endpoint.

With the established maturity split, the old
equations hold trace by trace. In positive
undiminished coupon notation \(G\), put
\(R_{h-1}=\prod_{v<h}u_v\),
\(B_{<h}=\sum_{v<h}r_v\), and
\(H_h=\sum_{\ell=1}^{r_h}2^\ell a_{h,\ell}\).
Then
\[
\begin{split}
 P'_i&\le2^{-D}P_i,\qquad
       Q'_i\le2^{B-D}Q_i &&(\text{old low}),\\
 P'_{h,\ell}&\le2^{-D}WG_{h+1:D},\qquad
       Q'_{h,\ell}=2^{B_{<h}+\ell}P'_{h,\ell},\\
 E'&\le2^{B-D}E+
       2^{-D}WX\sum_h2^{B_{<h}}R_{h-1}H_hG_{h+1:D}.
\end{split}
\]
The high-only price remains prospective **positive**
suffix loss. At an active mixed gate its first
incomplete **raw head**, not token number, determines
the proper-support prefix used by the maturity split.
So \(T_D,S_D\) and \(b_h=2^{r_h}u_h/g_h\) retain their
old forms on this trace. A uniform lower haircut can
use \(\xi=(1-\omega)^{B_{\max}}\). Do **not** use
\(D_{\max}\) in the outgoing price upper bounds: that
would discount a shorter branch more than the
mandatory heads actually did. The end/debt bound
still needs uniform hypotheses for the retained trace
family; exact output alone does not imply them.

For example at fixed input/output a substitution
leaves \(\prod u_h\) fixed but changes the angular
product \(\prod 3^{r_h}u_h\) by \(3^{\Delta B}\), and
the end product \(\prod b_h\) by
\(2^{\Delta B}G_{\rm old}/G_{\rm new}\).
These are the checks to make on whole token
alternatives rather than inferring drift from a
shared absolute scale.

## 5. Intrinsic angles and the census

Matching outputs does eliminate the old
rescale-the-unchanged-suffix angle obstruction:
all absolute atoms wholly outside a replaced token
remain unchanged. For mixed angles, if a signed
sum has a constant coefficient on **all** atoms of
the replacement, its local value is the unchanged
total input-output log difference, so the old
source answer applies. For nonconstant coefficients
one can apply the M3 linear-coordinate proof
**conditional on the matched output** if the
marked replacement windows have uniformly
bounded conditional density on their affine
total-cost slices. For instance a positive-width
pin and a free intrinsic \(v\), with the reset
solving for the fixed \(U\), leave the ordinary
constant-total degrees of freedom. If more
equalities are imposed on the conditional menu,
check the constraints: a new nonconstant rigid
angle is not covered by this density argument.

With bounded token ranks/lengths and whole-token
angular contraction, the usual sum can be
grouped by the earliest nonconstant token; its
subsequent signed offsets contribute the suffix
product of \(3^{B_{\rm token}}R_{\rm token}\).
An angle restriction that removes an arbitrarily
large share of a newly selected marked fibre is
not paid by a global assertion of exact-tie
nullity. This is the remaining conditional density
and retained-volume issue, not a parser obstruction.

For fixed finite \(r,s,m\), \(D\) and \(B\) have
fixed caps (add one to \(D_{\max}\) for an
exterior closing reset). The deterministic parser
adds only a bounded mode/index factor to the old
microtypes. Along the entire physical path raw
heads still halve residual log at each close, so
there are \(O(\log\log N)\) of them above the
existing prime floor. The old
\(\exp(O((\log\log N)^2))\) type census, uncredited
skinny count and zero-cash shadow deduplication
continue to apply. Token decisions introduce no
new real turns, no extra pivot answer and no
new compulsory half.
