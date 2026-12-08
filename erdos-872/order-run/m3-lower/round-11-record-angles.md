# Robust angle clearance at unrestricted critical record lengths

Normalize the complete initial log budget to one. At the full
clone crossing write \(Z_n\) for the **after-half** ordinary
\(n\)-head partition. Then \(Z_\ell\le C_\epsilon e^{\epsilon\ell}\)
for each \(\epsilon>0\). A record length for this note obeys
\[
           Z_{n-k}/Z_n\le C e^{\delta k}\quad(0\le k\le n)
\]
with a fixed common \(C\); exact exponential records have \(C=1\).
Let \(R_n\) be the final residual, \(u_j\) the normalized shrink
in head \(j\), and \(r_j\) its rank. The all-rank drift certificate
`977652c` gives, with \(\lambda=2/5\),
\[
 \int\left(3^{\sum_{1}^\ell r_j}\prod_{1}^\ell u_j\right)^\lambda
       \,dZ_\ell
 \le I_J^\ell,\qquad I_J\le1.935384351341/2<.968 .
\]
Drop all cross-head coupons and use the head's retained own
proper-mask factor to get this inequality; \(dZ_\ell\) denotes
the unnormalized path integrand. The crossing is below .61.

For any fixed target failure probability one can choose
\(\beta>0\), independent of \(n\) and all head ranks, so that
on all but that fraction of a record Gibbs partition,
\[
  \left|\sum_i \sigma_i x_i+kR_n\right|>22\beta R_n             \tag{1}
\]
for **all** nonzero old coefficient vectors
\(\sigma_i\in\{-1,0,1\}\) on the absolute atoms and all
\(k\in\{-1,0,1\}\). In addition, failure whose first nonzero
coefficient is at least \(m\) heads back from the end has mass
\(O_H(e^{-\epsilon' m})\), for fixed choices below.

Take for instance \(e=.01\) and \(\epsilon=\delta=.0005\);
smaller \(\delta\) also works. At distance \(\ell=n-j\)
discard \(u_j<e^{-H-e\ell}\). The bounded raw residual density
of `3c51c19` gives tilted mass \(O(e^{-(1-c)(H+e\ell)})\).
Discard all cross costs, bound the prefix by its record ratio
and the suffix by \(C_\epsilon e^{\epsilon\ell}\). Summing
over \(\ell\ge m\) costs at most
\[
 C'e^{-(1-c)H}\sum_{\ell\ge m}
                 e^{(\epsilon+\delta-(1-c)e)\ell}.
\]

For the other failures fix a suffix path of \(\ell\) heads
and put \(U=\prod_{\rm suffix}u_j\). Suppose head \(j\) is
the first nonzero signed head. There are at most
\(3^{\sum_{\rm suffix}r_j}\) signed suffix offsets and three
choices of \(k\). In its local coordinates the tolerance
is \(22\beta uU\), with \(u=u_j\). If all coefficients in
this head have one common nonzero sign, the magnitude is at
least \(1-2u\): the entire later mass, including the
\(kR_n\) term, is at most \(u\). Thus \(u\) lies in an
interval of width \(O(\beta U)\) at \(1/2\), of tilted
mass \(O(\beta U)\) by bounded density.

For nonconstant coefficients there are two distinguished
atoms with differing signs (zero is allowed). Drop the
canonical ordering constraints except that all atoms are
\(\ge u\). Symmetrizing the sign union for rank \(m_0\) puts
the factor \(1/m_0!\) on its unordered integral. Choose an
ordered distinguished pair, costing at most \(m_0(m_0-1)\).
Change one of these two coordinates to \(u=1-\sum x_i\)
with unit Jacobian. At fixed \(u\), other atoms and signed
tail offset, the slope in the other distinguished coordinate
has absolute value at least one; its allowed length is
\(O(\beta uU)\). Their reciprocal denominators cost at
most \(u^{-2}\). Sum over the other atoms and their signs by
\[
  \sum_{k'\ge0}\frac1{k'!}
                   \left(3\int_u^1\frac{dx}{x}\right)^{k'}
       =u^{-3}.
\]
Consequently the total tilted integral on this one head
is \(O(\beta U\int_{u_{\min}}^{1/2}u^{-4-c}du)\) per offset,
where \(u_{\min}=e^{-H-e\ell}\). Here no conditional split
density bound is assumed on a rank-truncated box. With the
offset count, the violation mass is bounded by the minimum of
the finite total one-head mass and
\[
          C_1 \beta e^{4(H+e\ell)}
                        3^{\sum_{\rm suffix}r_j} U .
\]
Use \(\min(M,x)\le M^{1-\lambda}x^\lambda\). After dropping
cross coupons and the current head's prices, the prefix again
costs its record ratio, while the suffix costs \(I_J^\ell\).
The sum over \(\ell\ge m\) is at most
\[
       C_2\beta^\lambda e^{4\lambda H}
            \sum_{\ell\ge m}
                \left[e^{\delta+4\lambda e} I_J\right]^\ell .
\]
Both geometric series converge for the displayed parameters.
Take \(H\) large, then \(\beta\) small. This proves (1) and its
stated far-from-end refinement.

Append a prime of cost \((1-v)R_n\) for any
\(v\in[\beta,2\beta]\). Its contribution in a signed sum
differs from \(kR_n\) by at most \(2\beta R_n\).
If all old coefficients vanish the new nonzero sum is the
prime itself. Thus every nonzero combined sum exceeds
\(10vR_n\), after decreasing \(\beta<1/50\).
Every still smaller tail has total mass at most \(vR_n\);
it cannot cancel that difference. In particular this is a
clearance uniform in *later* letters, rather than one checked
only for one realized future tail. At a marked site well
before a common record suffix, failures first differing
inside that suffix are shared by all word variants; earlier
first differences have exponentially small **full partition**
mass when the common suffix is long. These are mass statements,
not pointwise conditional claims under arbitrary thinning.
The lemma does not certify physical Hamming preparation or a
strict saving exponent.
