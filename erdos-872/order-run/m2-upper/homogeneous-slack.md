# Strict harmonic slack from integral donor counts

In a fixed finite donor let \(B\) be its matrix of tied nonempty
supports, \(a_i\) the positive label costs, \(t\) their common
sum on each support, and \(k_i\) the integer positive donor
multiplicities. Write \(u=a/t\), so \(Bu=\mathbf1\). Minimize
\(\sum k_i q_i^2\) over \(Bq=\mathbf1\). The unique minimizer
is rational: a rational independent subsystem of the constraints
gives an invertible rational normal system, and the weights \(k_i\)
are integers. If a support of rank at least two is internally
rationally independent, then \(u\ne q\).

Put \(g=q-u\). Every tied slot has \(\sum_{i\in E}g_i=0\).
The first-order projection identity \(\sum k_i q_i g_i=0\)
gives the strict inequality
\[
 \sum_i k_i a_i g_i=-t\sum_i k_i(q_i-u_i)^2<0 .
\]
Thus \(Z(\lambda)=\sum k_i a_i e^{\lambda g_i}<
\sum k_i a_i\le1\) for some \(\lambda>0\). Apply the
homogeneous theorem to masses
\(k_i a_i e^{\lambda g_i}/Z(\lambda)\): every smooth rank-\(r\)
monomial improves by \(Z(\lambda)^{-r}\) simultaneously. At a
fixed positive cutoff there are only finitely many support patterns
and donor counts. Compact cells uniformly separated on any selected
slot from all their possible rational least-norm projections
therefore have a uniform positive slack.

This shows why exact smooth saturation is not a generic donor
phenomenon. It does not give a useful explicit bound independent
of cutoff, prove the full integer law (which is false), or resolve
the actual game's exponent.
