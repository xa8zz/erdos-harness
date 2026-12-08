# Independent audit of the composite baseline at \(c=7/12\)

**Pass, for M2 commit `7c21e20a8f6d`.** The rigorous intervals below come
from `python audit_buchstab.py 32 62 4 66`, which uses no project code and no transcendental
library or floating-point operations. Endpoints are rounded outward:

| quantity | lower | upper |
|---|---:|---:|
| \(B=\widehat\omega(-c)\) in log coordinates | -1.352768357692699243523684800713 | -1.352768357692699243523684800712 |
| \(M(c)\) | 3.834721363731585074515917739334 | 3.834721363731585074515917739335 |
| \(I(c)\) | 2.185451831348093376577211558901 | 2.185451831348093376577211558902 |
| \(M(c)-I(c)\) | 1.649269532383491697938706180433 | 1.649269532383491697938706180434 |
| \(H_4(M-I)\) | 0.081479623790361681989936041803 | 0.081479623790361681989936041804 |

## Root measure and transform

1. For \(A=\lceil n^u\rceil,\ X=\lfloor n/A\rfloor,\ 0<u<1/2\), the covered
   mass of the same roots \(r\le X\) in either board \([n]\) or \([X]\) is
   \(\sum_{r\le X}1/r+o(1)\): their least prime exceeds \(A\), so their count
   is \(O(X/\log A+1)\). Thus the residual-log CDF is the limiting proportion
   with \(F(m)\le n\) in \([X]\). For fixed \(C>1\) that count lies between
   \(D(X,n/X)\) and \(D(X,Cn/X)+X/C\), where \(D(X,Y)\) counts \(F(m)/m\le Y\).
   Equations (6)–(8) of [Weingartner, arXiv:2310.13038v2](https://arxiv.org/abs/2310.13038v2)
   give the CDF \(d(1/u-1)\). For \(u\ge1/2\) it is 1.
   Uniform integrability follows from the finite dilation inequality:
   \(\Pr(Q<A)\le O(A/n)+A\,\#\{m\le X:F(m)\le n\}/n
   \ll\log(2A)/\log(2n)\), using the dense-divisor upper estimate on dyadic
   blocks. In particular the uncovered, \(Q=0\), points have tilted mass
   \(O((\log n)^{c-1})\), not a limiting atom. Layer cake gives
   \(M=1+c\int_0^\infty d(v)(1+v)^{c-1}\,dv\).
2. For the raw Buchstab normalization, the unique maximal \(Y\)-dense ascending
   prime prefix writes \(m=ab\) with \(F(a)/a\le Y,\ P^-(b)>Ya\).
   The nonempty remaining suffix has \(a\le\sqrt{X/Y}\). The rough-count
   main term is \((X/a)\omega(\log(X/a)/\log(Ya))/\log(Ya)\). In
   \(v=\log X/\log Y,\ t=\log a/\log Y\), this is precisely the normalization
   in Weingartner (7):
   \[
   d(v)=1-\int_0^{(v-1)/2}\frac{d(t)}{1+t}
           \omega\!\left(\frac{v-t}{1+t}\right)dt
   \]
   with zero integral for \(v<1\). Use \(x=\log(v+1)\);
   \(G(x)=d(e^x-1), W(x)=\omega(e^x-1)\) satisfy \(G+G*W=1\).
   Here \(W=0\) on \(x<\log2\). Since \(G=O(e^{-x})\) and \(W-h\)
   decays super-exponentially at infinity, with \(h=\lim\omega\), the identity
   \(s\widehat G(s)(1+\widehat W(s))=1\) continues to \(s=-c\).
   Thus \(M=1+c\widehat G(-c)=B/(1+B)\), where the exactly equivalent
   cutoff formula for any \(E\ge1\) is
   \[
   B=\int_1^E\omega(v)(1+v)^{c-1}dv-\frac{h(1+E)^c}{c}
       +\int_E^\infty(\omega(v)-h)(1+v)^{c-1}dv .
   \]
   Equivalently the normalized integrand \(((1+v)/2)^{c-1}\) used in A2
   must be multiplied by \(2^{c-1}\) **after** subtracting \(2h/c\);
   the source does so.
3. The prime roots are exactly \(\sqrt n<p\le n\). Off \(u<\delta\), their
   finite weight is uniformly \((1+o(1))p^{-1}(1-\log_n p)^{-c}\).
   PNT/Mertens gives \(I=\int_0^{1/2}u^{-c}du/(1-u)\). At \(7/12\), substituting
   \(u=t^{12}/2\) gives \(12\,2^{-5/12}\sum_{j\ge0}2^{-j}/(5+12j)\);
   the omitted tail from \(j=q\) is at most \(24\,2^{-q}/(5+12q)\) before
   the prefactor \(2^{-5/12}\). At \(c=0\) the prime mass is \(\log 2\)
   while the full mass is 1; no factor counting orientations or factorial appears.

## Independent interval arithmetic

Put \(g(v)=v\omega(v)\), \(g=1\) on \([1,2]\), \(g'(v)=g(v-1)/(v-1)\) thereafter.
On each cell \(v=a+\ell x,\ 0\le x\le1,\ \ell=1/4\), store degree-\(D=62\)
rational \(P(x)\) and a symmetric uniform error. If the delayed cell has
polynomial \(P_-\), divide by \(a-1+\ell x\) through degree \(D-1\) to get
\(Q\). The only residual of this polynomial identity is
\((\ell Q_{D-1}-P_{-,D})x^D\). Integrating \(\ell Q\) from the preceding
cell endpoint adds at most
\[
\ell e_-/(a-1)+\ell|\ell Q_{D-1}-P_{-,D}|/((a-1)(D+1))
\]
to the endpoint uncertainty. The sum of the individual coefficient rounding
errors is included every time coefficients are rounded.

For a quadrature cell, divide the resulting \(P\) by \(a+\ell x\) through
degree \(D\), treating the last residual \(\ell Q_Dx^{D+1}\) and polynomial
error explicitly. Multiply by the degree-\(D\) binomial Taylor polynomial
of \((1+\ell x/(1+a))^{-5/12}\); its alternating remainder is bounded by the
first omitted coefficient. Integrate that product exactly as a polynomial
in \(x\) and multiply by \(\ell(1+a)^{-5/12}\), enclosed by integer 12th roots.
No cell-extrema quadrature or harmonic-number enclosure from A2 is used.

The range of \(\omega\) on \([j,j+1]\) lies in the range on \([j-1,j]\)
contracted toward \(\omega(j)\) by a factor at most \(1/(j+1)\), because
\(\omega(u)=\frac ju\omega(j)+\frac1u\int_j^u\omega(t-1)\,dt\).
The base width is \(1/2\) on \([1,2]\), so all later values and their limit
lie inside the closed \(j\)-th hull of width at most \(1/(j+1)!\).
For \(E=32\) we enclose \(h\) by \(\omega(E)\pm1/(E+1)!\), without
computing Euler's constant. The entire omitted integral in the cutoff formula
has absolute value at most \((E+2)/((E+1)(E+1)!)\). Two other independently
parameterized runs, \((E,D,\ell)=(24,46,1/4),(22,30,1/8)\), agree inside
their explicit, wider enclosures.

## Finite baseline, fixed depth, and orientation

* The shipped mesh-50000 interval has \(B<-1\), on which \(B/(1+B)\) is
  **increasing**. It correctly subtracts the **lower** \(I\) from the
  **upper** \(M\). At \(Q=10^{13}\), the exact integers fed to C++ are
  \(16494685701926,\ 494034614662\) for the composite mass and \(H_4\).
  The initialized row baseline is \(814894569473/Q\), larger than the true
  one by \(0.0000098331569383\ldots\). Subtracting the rounded-up \(H_4\)
  in the positive corrections also works: take this rounded \(H^*\) as
  the baseline throughout, so \(H^*+(H-H^*)_+\ge H\).
* In relative log coordinates the full rank-\(k\) root measure is
  \(u^{-c}\prod_i da_i/a_i\) on descending profiles crossing at the final
  prefix. For \(u>\delta\), each factor is \(>\delta\); PNT on rectangles
  gives the product measure, with repeats and boundaries null. Each finite
  path weight telescopes into one-step ratios \(w_c(q)/w_c(n)\). Their
  one-step convergence is uniform as the integer parent size tends to infinity.
  For any \(c<c'<1\), one-step \(c'\)-moments are uniformly bounded by
  \(K_{c'}\); the \(c\)-mass where the leaf-to-top normalized log ratio is
  \(<\delta\) costs at most \(K_{c'}^d\delta^{c'-c}\) for fixed depth \(d\).
  The relative-to-absolute log profile map down a regular path is triangular
  with positive Jacobian, so it introduces no positive-mass equality
  hyperplanes. No claim here is uniform in growing \(d\).
* With \(k\) levels left, the missing log mass is \(z=\prod_{j=1}^ku_j\)
  in the limit, so \(z\le2^{-k}\), not merely the first \(u_1\). At finite
  size \(\log(n/t)-\log\lfloor n/t\rfloor\le\log2\); floors disappear
  on the fixed cutoff. Completing with smooth atoms costs at most
  \(e^{(1+4+27/2)z}\): charge each new edge to one new member, and the
  other singleton/pair sums are \(\le1,1/2\). The last step needs only
  \(H\le1\), so all earlier levels incur at most \(e^{37/4}\) together.
* Let \(\mu_c\) denote the **unnormalized** tilted law, \(X_i\) the type cells,
  \(m_i=\mu_c(X_i)\), and let \(h(x,j)\) be a price upper bound from the
  current profile and next type. Then \(B_{ij}\ge\int_{X_i}h(x,j)d\mu_c(x)\);
  the intrinsic undiscounted last step is \(m\). Integrating the independent
  fixed-depth profile law gives the explicit bound
  \(Z_d\le e^{37/4}\mathbf1^\top B^{d-1}m\), not a one-step row-stochastic
  formula. A baseline in every column is correct; child mass enters at the
  next integration. The original sources at 480/20 and 960/24 reproduce
  the exact positive-vector ratios
  \(1901864126334164455762989/957508411309000000000000\) and
  \(87619800377197582510327/44281603833200000000000\), respectively.
  For example \(d=2000\) suffices without optimizing constants: in the
  second certificate normalize \(\max f_i=1\). Then \(\min f_i>1/14\),
  \(\sum_i f_i\le25\), \(m_i<4\), and \(Bf<1.98f\). Consequently
  \(Z_{2000}/2^{2000}\le (1400\cdot 3^{10}/2)(99/100)^{1999}<0.078\).
