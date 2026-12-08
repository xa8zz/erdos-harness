# Fixed-clock synchronized output without a foreign-rank cutoff

Fix the ordered labels \(E\) of a sub-half marked type, with smallest
normalized size \(a\). The unweighted absolute-coordinate integral
up through the head containing the last \(E\) has residual density
\(\le C_0 a^{-2}\); a fresh unweighted head at entering residual 1
has residual density \(\le C\). These are the two estimates of
[the pinned-root density proof](https://github.com/xa8zz/erdos-harness/blob/3c51c19/erdos-872/order-run/m3-lower/round-09-residual-interface.md).
The no-foreign deterministic exit is impossible on this sub-half
event. Importantly, both density bounds sum arbitrary root arities.

Suppose the fixed clock permits at most \(D\) additional complete
heads before a common final residual \(U\in[u,A u]\), \(A\) fixed.
After *exactly* \(j\) more heads the conditional unweighted density
obeys
\[
  g_j(U)\le C_0 a^{-2} C^j{(\log(1/U))^j\over j!}.
\]
Indeed the next scaled residual contributes
\(\int_U^1 g_j(y) h(U/y)\,dy/y\), with \(h\le C\), and the claimed
polynomial integrates explicitly. Any further menu or prefix
restriction only decreases this positive upper. Sum from \(j=0\)
to \(D\); reinstating the tilted complete-head law multiplies by
the **same** \(U^{-c}\) on all branches by telescoping.
There is no factor \((1/u)^{D}\), and no dependence on the number
of foreign atoms inside those heads.

If a synchronized marked comparison fibre has tilted raw density
at least \(c_0 U^{-c}\) on the same slab, the extra log ratio from
raw integration is at most
\[
   O\!\left(\log(1/a)+|\log c_0|+
           D\log(2+C\log(1/u))+\log(1+D)\right).
\]
For a ternary mark with \(a\asymp1/r\), even a reset
\(\log(1/u)=\exp(O(r))\) therefore contributes only \(O(Dr)\)
apart from the explicitly stated lower reference. This concerns
*raw integrated stakes*. M3's separate future coupon comparison
bounds the possible foreign positive log survival excess in its
lattice/exit regime. Neither bound permits integrating foreign
branches to larger unsynchronized residuals, treating a thinned
child as fresh gross, or ignoring expenses in the signed book.
Nor is the fixed-\(D\) estimate uniform as \(D\to\infty\).
