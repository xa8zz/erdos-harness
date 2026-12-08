# Sharp pathwise cost of removing primes up to a power of log-log

Let \(L=\log N,\ H=\log L,\ B=H^{\theta+o(1)}\) with fixed
\(\theta>0\). Write \(Y\) for the \(B\)-rough part of the divisor
board up to \(N\). Both statements below hold already on the
squarefree knapsack (and the upper inequality on the full integer
board). If \(D\) is any downset, then for every fixed
\(\max(0,1-1/\theta)<s<1\),
\[
   |D| \le e^{o(H)}\,N^s(1+|D\cap Y|)^{1-s}.                \tag{1}
\]
For \(\theta>1\), the power \(1/\theta\) in the induced transfer of
logarithmic saving exponents cannot be increased in general, even
if only \(D\cap(N/2,N]\) is counted on the left. This is a pathwise
optimality theorem, not an assertion that an adversary can force
the worst downsets from the initial minimax state.

**Upper.** If \(x\in D\), its rough part \(y\) divides \(x\), so lies
in \((D\cap Y)\cup\{1\}\); this includes all-smooth \(x\) on the
rootless board. Its fiber size is at most
\[
  (N/y)^s\prod_{p\le B}(1-p^{-s})^{-1}
        \le (N/y)^s\exp(O_s(B^{1-s})).
\]
Here \(B^{1-s}=o(H)\). Summing over any \(m\) distinct positive
rough labels uses \(\sum y^{-s}\le\sum_{j=1}^m j^{-s}
\le m^{1-s}/(1-s)\), proving (1) with no chosen tail cutoff.
The exact weighted rough shadow from `../hour2/rough-retraction.md`
then makes the identical inequality hold for both optimal endpoint
values, and \(E_i(Y)\le E_i(X)\). The isolated-prime floor gives
\(E_i(Y)\gg N/L\) for both rootless starters. Taking fixed \(s\)
as close to the strict threshold as desired transfers each lower
and upper log-saving exponent with factor at least
\(\min(1,1/\theta)\); for \(\theta\le1\) it is preserved. Rooted
means inherit this statement through the factor-two sandwich.

**Matching pathwise obstruction.** Suppose \(\theta>1\). Fix any
\(a>0\) and set
\[
   D=\{x\text{ squarefree},\ 2\le x\le N:
                     {\rm rough}_B(x)\le N/L^a\}.
\]
This is a genuine downset, and \(|D\cap Y|\le N/L^a\).
Choose \(r=\lceil aH/\log(B/2)\rceil\) distinct primes from
\((B/2,B]\). Their product \(z\) satisfies
\(L^a\le z\le L^{a+o(1)}\) uniformly. The pool has
\(M\asymp B/\log B\) primes by PNT and
\[
 \log\binom Mr \ge r\log(M/r)
        = \left(\frac{a(\theta-1)}{\theta}+o(1)\right)H .
\]
For each such \(z\), take a squarefree \(B\)-rough
\(y\in(N/(2z),N/z]\). Uniformly there are
\(\gg N/(z\log B)\) choices: ordinary inclusion-exclusion over
\(\prod_{p\le B}p\) gives the interval count with main density
\(\prod_{p\le B}(1-1/p)\gg1/\log B\) and absolute error
\(O(2^{\pi(B)})=o(N/(z\log B))\); discarding multiples of squares
of primes \(>B\) costs \(O(N/(zB))\) by the elementary square sum.
The full-board products \(zy\) lie in \((N/2,N]\) and in \(D\),
and are distinct even across different \(z\), since \(z\) is
exactly their small-prime part. Therefore
\[
  |D\cap(N/2,N]|\ge N\,L^{-a/\theta+o(1)}.                  \tag{2}
\]
Direct inclusion-exclusion also gives
\(|D\cap Y|=N L^{-a+o(1)}\). Thus (1) is sharp at logarithmic
scale. For any fixed floor exponent \(c>0\), choose
\(c<a<c\theta\): (2) exceeds \(N/L^c\) by a power whereas the
rough mass is below it by a power. No bound of the form
\(|D|\le L^{o(1)}|D\cap Y|+o(N/L^c)\) works beyond \(\theta=1\).
In particular an attempted cure for the small-pool discrepancy
problem by simply dropping all primes up to \(H^2\) needs
strategic information, not a sharper cardinality estimate.
