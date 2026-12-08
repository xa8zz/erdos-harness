# A uniform future-coupon bound for the ternary Hamming band

This is a **per-prefix energy comparison** on a fixed nominal
lattice chart. It addresses foreign completions of a marked ordinary
slot, not yet its integrated, conditioned, signed stake on the
actual board. In particular it does not assert a strict improvement
on `977652c`.

Let \(r\) be a large multiple of 11. A marked type \(E\) has costs
\(4,15,37\) with multiplicities \(r(1,3,7)/11\), total \(t=28r\).
Let the full capacity be \(C=56r+\Delta\), \(\Delta>8\) fixed.
For a finite list of labelled costs \(S\), write \(b_S(c)\) for
the maximum integer multiplicity product at capacity \(c\);
\(b_\varnothing=1\), \(\ell(b)=\log(1+1/b)\). Put
\[
 L(E)=\sum_{S\subseteq E}\ell(b_S(t)).
\]
The empty subset here supplies the constant majority-filler half.
For **any finite** foreign list \(F\) with total \(C-t-v\),
\(0<v\le1/10\), one has
\[
 \sum_{\substack{S\subseteq E,\ T\subseteq F\\
                       \mathrm{cost}(S)+\mathrm{cost}(T)>t}}
       \ell(b_{S\cup T}(C))\ \ge\ L(E)-O_\Delta(r^{2802}).             \tag{1}
\]
The error is a polynomial in \(r\), independent of foreign arity.
Often the left side **exceeds** \(L(E)\) exponentially in \(r\).
The target tranching allowance \(Q/B\) for the repeated ternary
constellation grows exponentially in \(r\), unlike this error.
The restriction to **future** masks is essential: already scored
coupons cannot be used to upper-bound a prospective slot weight.
At a \(t<C/2\) band, no actual canonical head at this parent has
yet closed. A future far coupon of this subtree cannot already
have been consumed at a previous pivot introduction: its true
near threshold is first reached at a later complete prefix.

## Dual partition of the marked cost

Write \(m(s)=\min_{n\ge1}e^{ns}/n\). For every \(\lambda>0\),
\[
 \frac1{b_S(c)}\ \ge\ e^{-\lambda c}\prod_{x\in S}m(\lambda x).
\]
There is also an upper bound twice the maximum of the right side:
the ordered additional-copy increments \(\log((k+1)/k)\) per cost
have an ordinary fractional knapsack relaxation. At most one
increment is fractional; rounding it down loses at most \(\log2\).
The LP dual is exactly the stated envelope. Its slope breakpoints
are \(\lambda=\log(1+1/k)/x\); on a fixed finite grid of atom
sizes, only \(O(r)\) of them can be needed at budget \(28r\)
(and a boundary with all mandatory counts already affordable is
handled by the last breakpoint). The empty-support term is
constant and harmless.

Let \(D_\lambda=e^{-\lambda t}\prod_{x\in E}(1+m(\lambda x))\):
the sum of the individual duals over *all* marked subsets.
There is a unique maximal breakpoint
\(\lambda_0=\log2/37\); write \(D_0=D_{\lambda_0}\).
All other breakpoints contribute
\(O(rD_0e^{-\zeta r})\), with \(\zeta=.0007\) sufficient.
On intervals between breakpoints, \(\log D_\lambda\) is convex.
At \(\lambda\le.001\) take \(n=\lceil1/(\lambda x)\rceil\) to
get \(m(\lambda x)\le e^{1+37\lambda}\lambda x\), whence
\(r^{-1}\log D_\lambda<.06\). Above the last breakpoint the
function decreases. For the finite comparisons run
`python3 -B check_ternary_energy.py`: 340 competing breakpoints
are separated, with
\(\exp(11r^{-1}\log D_0)>45.4908\) versus \(<44.5468\).
The script encloses powers of \(e^\lambda=(1+1/k)^{1/x}\) by
integer roots, including directed values of the minimizing
integer \(n\). Breakpoints below its smaller \(e^\lambda\)
cutoff already satisfy the small-\(\lambda\) estimate.

Under the normalized \(\lambda_0\) dual, select each marked
coordinate independently with probability \(p_x=m(\lambda_0 x)/
(1+m(\lambda_0x))\). For the three classes these probabilities
are about \(.16927,.43481,2/3\). The mean cardinality exceeds
\(.55r\); the mean cost is \(17.53727\ldots r\).
Except on an exponentially small tail, the selected counts
\(n_4,n_{15},n_{37}\) are linear and close to these means.
At this breakpoint the optimal clamped ordinary counts are
13 per light, 4 per middle, and 1 or 2 per heavy. The minimum
nominal cost of that choice has mean \(23.6122r\); the maximum
has mean \(39.3092r\). Hence, typically, \(t\) is strictly between,
with linearly many rounding adjustments available.

Round the number of doubled heavies down. For its remaining
residue modulo 37 use some light upgrades \(13\to14\), a few
middle downgrades \(4\to3\), and compensate by changing a bounded
number of heavy copies to reach the budget exactly. For every
residue the integer check finds \(0\le a\le36,\ 0\le b\le2\)
with the right \(4a-15b\) residue and dual loss factor at most
\[
 \left(e^{4\lambda_0}13/14\right)^a
 \left((4/3)e^{-15\lambda_0}\right)^b <1.01920.
\]
The generic two-times LP bound covers the atypical counts and
the other breakpoints. Therefore
\[
                 L(E)\le(1.01920+o(1))D_0 .                         \tag{2}
\]
For any cut \(|S|\le.26r\) the **entire** marked cost on that cut
is \(O(rD_0 e^{-\zeta r})\): at \(\lambda_0\) this is an
exponentially small cardinality tail, and all other breakpoints
have the preceding uniform gap.

## Force the dual to pay for masks *after* the band

Force all foreign costs \(x>110\) into the subset: since
\(m(\lambda_0x)=e^{\lambda_0x}\), this cancels their budget
in the dual. Call all remaining foreign coordinates optional.
On them use the same independent odds \(m(\lambda_0x)\) as
on the marked coordinates. Relative to \(D_0\), these choices
(before enforcing time) have raw factor
\[
 e^{-\lambda_0 v}\exp G,\qquad
 G=\sum_{\rm optional}\{\log(1+m(\lambda_0 x))-\lambda_0x\}.
\]
Write \(zt+O(1)\) for the mean selected foreign mass, counting
the forced coordinates, where \(z\) is the mean fraction of the
total foreign mass. Let \(z_0=1-\mathbb E[\mathrm{cost}(S)]/t
=.37367\ldots\). Forcing all \(E\) costs relative entropy
\(Ir\), \(I=-\sum (n_x/r)\log p_x=.64664\ldots\) (here
\(n_x\) denotes the number of available labels of each size).
The loose bounds \(.64<I<.65,\ .37<z_0<.38\) already suffice.

For any optional \(x\), with \(s=\lambda_0 x\),
\[
 \frac{\log(1+m(s))-s}{x}
       +\frac{I}{28z_0}\frac{m(s)}{1+m(s)}
 \ \ge\ (e-1)\lambda_0 .
\]
Indeed \(m(s)\ge es,\ \log(1+y)\ge y/(1+y)\), and
\(I/(28z_0)>e\lambda_0\). A forced coordinate satisfies the
same bound using gain zero and selection probability one.
Summing over \(F\) leaves
\[
          G-Ir(1-z/z_0)>.24r-O_\Delta(1).
\]
If \(z\le z_0+.02\), increase each marked success chance to
\(p_x+\theta(1-p_x)\), with \(\theta\) chosen to raise mean
total mass above \(t+r^{2/3}\), or force all marked coordinates
if necessary. Convexity bounds its entropy cost by
\(\theta I r\), where
\(\theta\le\max(0,1-z/z_0)+O(r^{-1/3})\).
Thus there is still a fixed linear surplus in log dual mass.
The cost variance is \(O_\Delta(r)\) because optional sizes
are \(\le110\) and their total is \(O(r)\). The marked
log-likelihood variance is also \(O(r)\), including as their
new Bernoulli chances approach one. Retain the typical event
and undo this change of law at an additional \(o(r)\) cost.
In the all-marked case any nonempty selected foreign subset
suffices; either a coordinate was forced, or the sum of the
bounded optional odds is \(\gg r\), so emptiness costs \(o(1)\).
In these cases the number of selected marked atoms and the
unspent one-copy slack are both \(\Omega(r)\) with probability
\(1-o(1)\): for small \(z\) the foreign side supplies slack;
otherwise at least a fixed fraction of the marked mass is
omitted. Thus the actual \(b_{S\cup T}\) on the retained event
is exponentially large (double linearly many marked copies).
Replacing \(1/b\) by \(\ell(b)\) loses a factor only \(1-o(1)\).
This gives more than (2), even for arbitrarily diffuse dust.

If \(z>z_0+.02\), the unchanged law already has a linear
margin above \(t\); the same variance and slack argument applies.
On \(x\le1\), \(\log(1+m)-\lambda_0x>.029x\) by the displayed
elementary bounds. On \([1,37]\) use the smaller endpoint value
of the concave \(\log(1+e\lambda_0x)-\lambda_0x\), and on
\([37,110]\) use \(\log(1+e^{-\lambda_0x})\); both are \(>.029\).
Thus if the optional mass is at least .85, \(G>.0246\)
(a single optional atom \(\ge1\) already suffices).
After subtracting \(\lambda_0v\le.00188\), this is still a
factor \(>1.022\) versus (2). The usual power-series bounds on
\(\log2,e,\log(1+x)\) give all the loose decimal inequalities
with room; the near rounding comparison was done by integers.

## Tiny optional remainder: exact clamp rather than an LP approximation

It remains that the total optional mass \(\epsilon<.85\). The
forced foreign atoms \(A\), each \(>110\), have total
\(C-t-v-\epsilon>t\). Use just these atoms with a marked subset
\(S\). Write \(b=\min A\). If \(|S|\ge(t+1)/b\), any extra
copy of a forced atom can be replaced, without loss, by doubling
a marked coordinate whose *current* allocation costs at most
\((t+v+\epsilon)/|S|\le b\). Indeed all marked allocations
use at most that whole budget even before the transfer. Repeating
strips the foreign extras. Since \(v+\epsilon<1\), the **integer**
marked costs give the identical optimum \(b_S(t)\). All these
masks are future since \(A\) alone already exceeds \(t\).

If \(b>.01r\) the omitted small-cardinality marked masks number
only \(O(r^{2802})\), which proves (1). If \(110<b\le.01r\),
the omitted cost by the cut following (2) is at most
\(O(rD_0e^{-\zeta r})\). Also use the disjoint family *omitting
one* atom of size \(b\) from \(A\), again varying \(S\) with
the \(\lambda_0\) odds. There are at least two forced atoms in
this case; their remaining mass plus a typical marked subset
exceeds \(t\) by a linear margin. The one-copy slack is likewise
linear. The additional future log cost is at least
\((1-o(1))D_0 e^{-\lambda_0(b+v+\epsilon)}\); all the retained
foreign atoms use their forced single term in the dual. Since
\(.01\lambda_0<\zeta\), this more than pays the entire cut loss.
This completes the unbounded-foreign-arity comparison.

## Scope for the game

One may allow sufficiently small perturbations for each **fixed**
\(r\), with positive marked residual clearance at the base integer
thresholds, and with \(v+\epsilon\) on the stated side of the
unit slack in the exact clamp case. A lower-cost foreign mark
cannot be discarded merely for having larger root rank; (1) is
a different statement about the largest possible *remaining*
profile score. Passing from it to \(A/a\) for a physical row
needs an integrated comparison of the allowed trailing profile
law/old low inventory, and a simultaneously forceable lower
reference across the marked slots. No arbitrary-start Hamming
cash or strict pressure inequality is inferred from (1) alone.
