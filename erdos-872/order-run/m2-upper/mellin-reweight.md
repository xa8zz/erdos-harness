# Comparing exponents without extrapolating pressure

For a word of \(d\) canonical roots write \(u_j\) for each root's
residual fraction. Changing the exponent from \(c\) to \(c-\delta\)
multiplies the exact positive integrand by \(\prod u_j^\delta\);
the strategy's offers do not depend on \(c\). Since \(u_j\le1/2\),
an upper rate \(R\) before the half-draft at \(c\) gives rate at
most \(2^{-\delta}R\) at \(c-\delta\). For example the earlier
three-fifths upper
\[
 R=\frac{26998046494902327663344151210279}
          {13487431463828709716000000000000}
\]
has \((R/2)^{800}<2\) by exact integer comparison; the same strategy
already contracts at \(479/800\). This uses a bound on arbitrarily
long finite-block integrals, not a slope fitted to numerical data.

A stronger one-sided test multiplies each matrix row by the upper
power of its root's residual bound: \(1/4\) for the high-root
bins, the dimer residual bin's upper endpoint, and the upper
endpoint of the **coarser prime memory bin** for each prime. The
last choice ensures this additional factor is constant when that
prime occurs as the grandchild in the conditional-cell proof. In
the one-child-only case the same conservative choice works. Every
ideal path's multiplier is bounded by its product of state factors.
The matrix comparison for these surrogate paths remains valid:
the previous state factors are constant inside the conditional
prime cells, including the coarser memory cells.
`assemble_chart.py --mellin-delta` computes these factors rationally.
For \(u\le1/2\), reduce \(-\log u\) by powers of two and use the
first seven positive odd terms of
\(2\sum ((1-u)/(1+u))^{2j+1}/(2j+1)\) for a lower \(\ell\).
Then \(u^\delta\le(1+\delta\ell+(\delta\ell)^2/2)^{-1}\).
On the same old `wide-5760` matrix this gives
\[
 \frac{6751632659431268138357659328303808012009271}
      {3376580335327577279750000000000000000000000}
       =1.9995474678\ldots<2
\]
at \(c=1199/2000\). The proof uses only that matrix, not an
assumption about what the \(3/5\) sign will be.

For an exponent *above* \(3/5\), the low-root quadrature and the
conditional prior masses are recomputed at the new exponent.
High-root chart entries can be reused with an upward Hölder bound:
if a particular output bin/profile has upper \(H\) at \(3/5\),
then for \(\theta=(c-3/5)/(9/10-3/5)\) its upper at \(c\) is
\(H^{1-\theta}21^\theta\). Indeed the unpriced total canonical-root
moment at \(9/10\) is \(<21\) by the existing rational Buchstab
enclosure at `moment-grid=10000`, endpoint 9. All discounts are at
most one. This inequality holds pointwise in the child profile,
even when different chart bounds were combined by taking minima.
The low-root program verifies the independent moment bound; the
assembler rounds each high entry's power upward.
