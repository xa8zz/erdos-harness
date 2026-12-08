# A2 · what the single-cutoff argument actually gives

All bounds here are **true minimax**, uniform against all strategies. These
weaker benchmarks explain why the weighted result is not a consequence of
simply iterating a factor \(1/2\) at comparable scales.

## R179, without any stronger arithmetic theorem

Keep the dependence on \(K\) in Lemma 2.2. For \(1<z<2\) fixed, put
\(\lambda=\log z/\log2\), \(\kappa=\lambda-(z-1)>0\). A \(K\)-dense
\(a\in(\sqrt X,X]\) has \(2^{\Omega(a)}\ge\log X/(2\log K)\). R179's
moment bound (2.7) gives, uniformly for \(K,X\ge2\),
\[
 D_K(X)\le\sqrt X+C_z X(\log K)^\lambda/(\log X)^\kappa.
\]
For fixed \(\gamma=1/3\), partial summation on \(N^\gamma<a\le N\)
in (2.11) now costs \(O_z(N(\log K)^\lambda/(\log N)^\kappa)\),
plus \(O(N^{1-\gamma/2})+O(\sqrt N)\); the other exceptional terms are
\(O(\delta N+N(1+\log A)/\log K+A)\).

Let \(\log A=(\log N)^\alpha,\ \log K=(\log N)^\beta\) up to ceilings,
\(\delta=1/\log N\), where \(0<\alpha<\beta<\kappa/\lambda\).
The total discarded density is \(O((\log N)^{-\eta})\) for some
\(\eta>0\). In the finite sweep (4.7) use the supremum only on actual
quotient scales \(A\le q<N\), as allowed by (4.3). The induction
\[
 V_b(N)\ll d_0^b N/[\log\log(e^e N)]^s
\]
closes when \(1<d_0<2\alpha^s\): \(\log\log A\sim\alpha\log\log N\)
and all errors are little-oh of the asserted density. Large \(b\) is
covered trivially when \(d_0^b\) exceeds the denominator; otherwise
\(b=O_s(\log\log\log N)\), so the opening error is negligible.

* With R179's written choice \(z=1/\log2\), \(\kappa/\lambda=0.1627776\ldots\).
  This gives **every \(s<0.3818213\ldots\)** (more exactly
  \(s<\log2/[-\log(\kappa/\lambda)]\)).
* Optimizing the very same moment argument by taking \(z\downarrow1\)
  gives \(\sup_z\kappa/\lambda=1-\log2=0.3068528\ldots\), hence
  **every \(s<\log2/[-\log(1-\log2)]=0.5867231\ldots\)**.

The bottleneck is the tradeoff \(\log A/\log K\) versus
\((\log K)^\lambda/(\log N)^\kappa\), not growth of the opening block.
The unoptimized last line of R179, \(K=\lceil e^{A^3}\rceil\), was chosen
for a qualitative iterated limit, not as a finite-scale optimum.

## Mira's literal primorial implementation

One explicit safe extraction is \(L(N)/N\ll_\theta
2^{-\theta\log^* N}\) for every fixed \(\theta<1\), with natural iterated
logarithm. This statement concerns the displayed finite witnesses, not a
limitation of the axiom-free theorem. In `exists_selfRough_cover`, taking
the least available integer witnesses, \(K\le(2A)^{C/\varepsilon}\),
\(B\ll1/\varepsilon,\ E\ll1/\varepsilon^2\),
\(L_{\rm req}\ll\log(2\log K)+\varepsilon^{-3}\). The periodic error uses
\(\sum_{a\le A}\operatorname{primorial}(Ka)\le A\exp((KA)^2)\).
The other large threshold is \(\exp(\exp L_{\rm req})\). Thus for
\(0<\varepsilon\le1/16\), \(A\ge\exp(\exp(C\varepsilon^{-10}))\), an
outer board \(N\ge\exp(A^D)\), \(D=C\varepsilon^{-10}\), suffices
(enlarge the absolute \(C\)). It also absorbs opening errors below.

For depth \(k\), fix \(\varepsilon=4^{-k-2}\) and let \(T_0\) be the
last enormous lower threshold. Take \(T_{j+1}=\exp(T_j^{2D})\);
ceilings in the local cutoff \(A=\lceil T_j\rceil\) are harmless.
If \(N\ge T_{j+1}\), Mira's finite `V_bound_of_cover` bounds density
by \(2\varepsilon+(1+\varepsilon)/2\) times the smaller density **in
the following precise sense**: the additive term is \(2\varepsilon\),
and the coefficient on the tail supremum at \(T_j\) is
\((1+\varepsilon)/2\), since \(b\le k+1\ll\varepsilon\sqrt N\).
Depth \(k\) gives \(O(2^{-k})\). Put \(S_j=4D T_j^{2D}\);
\(S_{j+1}\le \exp(S_j)\), so \(\log^*T_k\le k+O(\log^*k)\).
Take \(k=\lfloor\theta\log^*N\rfloor\). Here each primorial step costs
about a whole logarithm, unlike the elementary Selberg bound in R179.

## Replacing the arithmetic alone vs retaining all scales

The finite dilation in `round-01-exponent.md` gives discarded mass
\(\ll N\log(2A)/\log(2N)\) at a single cutoff \(A\). Write
\(t=\log\log N\), choose \(\log\log A=t-\lambda\sqrt t\).
The additive density is \(O(e^{-\lambda\sqrt t})\). Inducting with
\(e^{-\mu\sqrt t}\) as the target density works whenever
\(\mu<\lambda,\ d_0 e^{\mu\lambda/2}<2\) for some \(d_0>1\):
\(\sqrt{t-\lambda\sqrt t}=\sqrt t-\lambda/2+o(1)\).
This yields \(L(N)\ll_\mu N e^{-\mu\sqrt{\log\log N}}\) for every
\(\mu<\sqrt{2\log2}\), still weaker than any fixed log-power.
The power improvement comes from pricing **all** quotients together.
