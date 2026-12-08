# Conditional foreign completions at a fixed Hamming slot

Write the *actual pinned* small atom sizes as \(E=(e_1,\ldots,e_r)\),
\(z=\min e_i\), \(t=\sum e_i=\frac12-\Delta\). The marked local word
is \((d)\mid E\), \(d=\frac12+\Delta-U>1/2\), with absolute trailing
residual \(U\). Necessarily \(U<\min(\Delta,z)\); assume the earlier
prefixes of \(E\) fail their tests. Denote by \(A(E)\) the supremum
of the lower residual requirements for these failed tests, so this
last condition is simply \(U\ge A(E)\).

**If only \(E\) is fixed, there is a foreign channel that does not
split the dummy.** For \(\Delta<V<z\), take the *single* filler
\(b=\frac12+\Delta-V<1/2\). Now \(b,E\) are one canonical head:
the \(b\) test fails, all the preceding \(E\) tests are still failed
because the remaining absolute residual increased, and the last one
crosses. Here \(b>\max E\), as in the many-small-atoms Hamming patch.
Every subset is carried from the marked word by just decreasing
\(d\) to \(b\). Its integer capacity cannot decrease, so its actual
survival cannot decrease. This uses **all** masks, including the
compulsory prefix masks in the absolute product; no smooth cap
approximation is used. The raw fibre density is \(v^{-c}\,dv/b\)
times the common \(\prod de_i/e_i\), versus \(u^{-c}\,du/d\).
Thus the after-half free-end local weights integrated over the
allowed residuals obey, whenever \(A(E)<\Delta<z\),
\[
  {W_{\rm foreign}(E)\over W_{\rm marked}(E)}
   \ \ge\ {\int_\Delta^z v^{-c}\,dv\over
                   \int_{A(E)}^\Delta u^{-c}\,du}
   \ \ge\ (z/\Delta)^{1-c}-1 .
\]
The roles have different numbers of heads, so this channel is not
itself a counterexample when conditioning on the *whole* clock or
a prescribed output budget. In particular do not import the bound
into such a conditioning. But per-\(E\) concentration does not
follow just by letting \(d\) tend down to \(1/2\). If the mark
also requires just one thin \(d\)-bin, other majority \(d\)-bins
are additional foreign mass unless they are genuinely synchronized.

**Even with \(E,U\) and the same two-head clock pinned** there is
a quantitative foreign subfamily. Suppose \(\max(\Delta,2U)<z\).
Take \(V\in(\max(\Delta,2U),z)\), first head \(b,E\) as above,
then second prime of absolute size \(q=V-U\) (relative size
\(1-U/V>1/2\)). Thus \(b+q=d\); all unchanged atoms, the final
absolute residual, and the head count agree exactly. Relative to
the marked fibre density, this foreign raw measure is exactly
\( (d/b)\,dV/(V-U)\), even for \(c\ne0\). The factors from
residual scaling telescope to the *same* \(U^{-c}\) on both sides.

On the isolated two-head block, every old mask *without* \(q\)
is no more expensive by \(b<d\). At most \(2^{r+1}\) new masks
contain \(q\), each costing at most \(\log2\). Consequently, without
ignoring any savings whatsoever,
\[
 {W_{\rm foreign}(E,U;2)\over W_{\rm marked}(E,U;2)}
 \ \ge\ 2^{-2^{r+1}}\log {z-U\over\max(\Delta,2U)-U}.
\]
A stronger small-\(\Delta\) comparison is available. Apart from
the single full mask \(b,E,q\), every \(q\)-mask either omits \(b\)
(leaving slack \(\ge1-t\)) or one \(E\)-atom (leaving slack
\(\ge z\)) before assigning \(q\)-copies. If \(q\le z/2\) these
coupons cost at most \(2q/z\), without optimizing *any* earlier
counts. If \(3\Delta\le z/2\), integrate only \(2\Delta<V<3\Delta\);
\(d/b\ge1\), \(q\le3\Delta\). This gives
\[
 {W_{\rm foreign}(E,U;2)\over W_{\rm marked}(E,U;2)}
 \ \ge\ {\log(3/2)\over2}\,
             \exp[-6\,2^{r+1}\Delta/z].
\]
Hence in the boundary regime \(\Delta/z\ll2^{-r}\) even the
two-head, fixed-output comparison rules out dropping the foreign
mass relative to \(1/(B+1)\). For general \(\Delta/z\) this last
conclusion does not follow without the actual number: distinguish
the nominal \(1/B\) scale from the much smaller burst/shield error.

**If \(\Delta\ge z\)** one can instead split \(d\) into two
macroscopic nonmajorities plus a final prime. Let \(U<z/4\),
choose \(V\in(2U,3U)\), choose \(b_1\) in a fixed small interval
near .3, set \(b_2=1-t-V-b_1\) (near .2) and \(q=V-U\).
The word is \((b_1,b_2,E)\mid(q)\), with \(b_1<1/2\) and
\(b_2<t+V\); the original \(E\)-prefix conditions hold. The
raw fibre multiplier is \(d\,db_1\,dV/[b_1b_2(V-U)]\), with
fixed positive integral \(k_0\) in this regime. All its subset
costs together are bounded by \(2^{r+3}\log2\). Thus the conditional
foreign/marked weight is at least \(k_0\,2^{-2^{r+3}}\) on this
same-clock, same-output isolated block. This coarse but completely
general lower bound is already vastly larger than
\(2^{-2^{3r}}\) at \(r=242\). Integrating additional arbitrarily
small atoms cannot undo a *lower* bound from this finite subfamily.

**Scope.** These are exact local fibre comparisons, not estimates
of an arbitrary clipped equilibrium's conditional law. For fixed
identical outside roots with rank bounded by \(K\), the three-head
ancestor bound extends the same-clock comparison, with a conservative
extra exponent \(O(2^{r+2K+O(1)})\), independent of exterior
length. There is only one rank-\(r+O(1)\) root on either side.
No such numerical constant is uniform over every high-rank
prehistory from a finite-mean-rank hypothesis. Additional physical
filters or a menu which excludes these shapes may change both
masses; it needs a quantitative retained-pressure proof, not an
unconditional rank tail. If one seeks a loss tolerance as tiny as
\(2^{-2^{3r}}\), discarding all those foreign completions cannot
hold uniformly. If the tolerable loss is only \(1/(B+1)\) and the
clock is rigid at a non-tiny fixed \(\Delta/z\), the bounds here do
not decide whether the foreign mass is below it.

Full pressure comparability is a different possible strategy: a
symmetric **nominal** ideal fibre kernel for a fixed bounded clock
and compact, shell-stable finite menu varies continuously away
from its arithmetic thresholds. Precisely equal cost multisets
have equal such fibres after relabeling; nearby assigned siblings
can have comparable nominal weights. This says nothing by itself
about actual post-stakes: earlier adaptive S losses and signed
low bans need not be symmetric, and shared prehistory plus an
unsigned conditional mass comparison does not buy their debts.
