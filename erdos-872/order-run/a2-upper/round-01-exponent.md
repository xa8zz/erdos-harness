# A2 · explicit logarithmic exponent from the boundary distribution

**Result (true minimax, analytic proof, not Lean-verified).** For every
\(0<c<c_*\),
\[
 L(N)\ll_c N/(\log(2N))^c,\qquad 0.3434<c_*<0.3435.
\]
In particular \(c=1/3\) or \(c=0.3434\) is admissible. Here \(c_*\) is the
sharp threshold of the **full-cone-mass, half-draft contraction used here**,
not a claimed exponent of the actual game or a ceiling on other strategies.
The previous note proves the weaker existence of an exponent with less
analytic machinery. This note computes the whole limiting moment.

## 1. A scaled-board count gives the quotient law

Write \(F(x)=\max_{s\mid x,s>1}sP^-(s)\), \(F(1)=1\), and
\(\mathcal B(N)=\{r\le N:F(r)>N,\ F(s)\le N\ \forall s\mid r,\ s<r\}\).
This is precisely the minimal self-rough-root family of the previous note:
any minimal \(r\) with \(F(r)>N\) must itself witness the maximum crossing.
Let \(Q_N(x)=\lfloor N/r\rfloor\) for the unique \(r\in\mathcal B(N)\)
dividing \(x\), or 0 when there is none.

The analytic inputs below are [Weingartner, *The Schinzel–Szekeres function*,
arXiv:2310.13038v2](https://arxiv.org/abs/2310.13038), §2 equations
(6)–(8), (29); equivalently, the uniform dense-divisor theorem in
[*Practical numbers and the distribution of divisors*,
Theorem 3](https://doi.org/10.1093/qmath/hav006). In particular
\(D(X,Y)=\#\{m\le X:F(m)/m\le Y\}\ll X\log(2Y)/\log(2X)\)
for \(X,Y\ge2\) (trivial when \(Y>X\)); for \(X\ge Y\to\infty\) and
\(\log X/\log Y\to v\), one has \(D(X,Y)/X\to d(v)\).
Here \(d(v)=1\) on \(0\le v\le1\), \(d\) is continuous, and
\(d(v)\sim[(1-e^{-\gamma})(v+1)]^{-1}\) at infinity.

**Finite dilation.** For integer \(2\le A\le N\), let \(X=\lfloor N/A\rfloor\)
and \(H=\#\{x\le X:F(x)\le N\}\). The cones with roots \(r\le X\) partition
all but \(H\) points of \([X]\), and \(\lfloor N/r\rfloor\ge
A\lfloor X/r\rfloor\). Therefore
\[
 \#\{x\le N:Q_N(x)<A\}\ \le\ N-AX+AH. \tag{1}
\]
For \(A\le\sqrt N\), count \(H\) on the dyadic intervals
\((X/2^{j+1},X/2^j]\). There \(F(x)\le N\) implies \(F(x)/x\le
2^{j+1}N/X\le 2^{j+2}A\). For blocks with \(X/2^j\ge\sqrt X\), the dense
upper bound gives \(O((X/2^j)(\log(2A)+j)/\log(2N))\). The remaining
points cost at most \(\sqrt X\). Thus \(H\ll X\log(2A)/\log(2N)\), and
(1), with the trivial bound when \(A>\sqrt N\), gives uniformly
\[
 \mathbb P(Q_N<A)\ll \log(2A)/\log(2N). \tag{2}
\]

**Limit, not just an inequality.** Fix \(0<u<1/2\); take \(A=\lceil N^u\rceil\).
The proportions of \([N]\) and \([X]\) covered by the same roots \(r\le X\)
both differ from \(\sum_{r\le X,\,r\in\mathcal B(N)}1/r\) by
\(O(\#\{r\in\mathcal B(N):r\le X\}/X)=o(1)\): these roots have
\(P^-(r)>N/r\ge A\), and the rough-number upper sieve R179 (2.1) gives
\(\ll X/\log A+1\) of them. Thus \(\mathbb P(Q_N<A)=H/X+o(1)\).
With \(Y=N/X\) and fixed \(C>1\),
\[
 D(X,Y) \le H \le D(X,CY)+X/C.
\]
Apply the displayed density limit and then let \(C\to\infty\).
For \(u\ge1/2\) the result follows directly from \(Q_N<\sqrt N\).
Consequently \(U_N=\log(2\max(1,Q_N))/\log(2N)\) has limiting CDF
\[
 \mathbb P(U_N\le u)\longrightarrow d(1/u-1)\qquad (0<u<1).
\]
The \(2\)'s, floors and strict/weak thresholds do not affect this limit:
squeeze with \(u\pm\epsilon\), then use continuity. Equation (2) similarly
gives \(\mathbb P(U_N\le u)\ll u\) for every \(u\in(0,1)\), uniformly in
\(N\); below \(\log2/\log(2N)\) the probability is zero.

## 2. Exact limiting moment and the game

For \(w_c(q)=q/\log(2q)^c\), \(0<c<1\), dominated convergence in the
layer-cake integral yields
\[
 \lim_{N\to\infty}\frac{\sum_{r\in\mathcal B(N)}w_c(\lfloor N/r\rfloor)}
                              {w_c(N)}
 =M(c)=1+c\int_0^\infty d(v)(v+1)^{c-1}\,dv. \tag{3}
\]
Indeed \(E[U_N^{-c}]=1+c\int_0^1\mathbb P(U_N\le u)u^{-c-1}\,du\);
substitute \(v=1/u-1\). The omitted uncovered points have contribution
\(O((\log N)^{c-1})\) by (2) at \(A=2\). The root count plus uncovered
set is \(O(N\log\log(3N)/\log(2N))=o(w_c(N))\) by (2) at
\(A=\lceil\log(2N)^2\rceil\) and disjointness of the large cones.

The function \(M\) increases strictly from 1 to infinity on \(0\le c<1\):
the limiting \(U\) is supported in \((0,1/2]\) and \(d(v)\asymp 1/v\).
There is a unique \(c_*\) with \(M(c_*)=2\). For \(c<c_*\), choose a
number \(d_0>1\) so close to 1 that \(d_0M(c)<2\). Induct on \(N\)
simultaneously for all \(b\) with \(V_b(N)\le C d_0^b w_c(N)\), as in
the previous note, retaining \(d_0\) in place of \(4/3\). The post-opening
weighted draft has coefficient \(d_0(M(c)+o(1))/2<1\); when the trivial
bound is not enough, \(b=O_c(\log\log N)\) and the opening error is
\(O_c((b+1)\sqrt N)=o(w_c(N))\) before multiplication by \(Cd_0^{b+1}\).
The additive uncovered and root-firing costs are also \(o(w_c(N))\).
This proves the stated minimax bound. For \(c>c_*\) this particular
all-cone sum has multiplier \(M(c)/2>1\), which is a limitation of this
upper-bound certificate, **not** a lower bound on \(L\).

## 3. Locating the threshold

Let \(h=e^{-\gamma}\), with \(\omega(v)=0\) for \(v<1\) and \(\omega\)
Buchstab's function thereafter. Put \(G(s)=\int_0^\infty d(e^t-1)e^{-st}\,dt\)
and \(\Omega(s)=\int_0^\infty\omega(e^t-1)e^{-st}\,dt\) at first for \(s>0\).
Weingartner (29) is \(s(1+\Omega(s))G(s)=1\), obtained directly from (7)
by convolution on the log scale. Since \(d(v)\ll1/(1+v)\), \(G\) is
analytic for \(\Re s>-1\); subtracting \(h\) from \(\omega\) continues
\(s(1+\Omega(s))\) through \(s=0\) and to this half-plane. For real
\(0<c<1\) write
\[
 B(c)=\Omega(-c)=-h\,2^c/c+
     \int_1^\infty(\omega(v)-h)(v+1)^{c-1}\,dv.
\]
Analytic continuation of (29), followed by (3), gives
\(M(c)=1+cG(-c)=B(c)/(1+B(c))\), with \(1+B(c)<0\).
Thus \(M(c)<2\) exactly when \(B(c)<-2\).

`python3 buchstab_certificate.py` rigorously encloses the transform using
only integers and fractions. On mesh points \(y_j=1+j/m\), enclose the
nondecreasing \(g(v)=v\omega(v)\), initially 1 on \([1,2]\), by integrating
\(g'(v)=g(v-1)/(v-1)\) with lower/upper endpoint enclosures from each
previous cell. Enclose \(W=((v+1)/2)^{c-1}\) starting at 1 using
\(1-a x\le(1+x)^{-a}\le1-a x+x^2\), \(a=1-c,\ x=1/(2m+j)\).
Use cellwise extrema and directed integer rounding for \((\omega-h)W\).
For \(j\ge2\), the identity
\(u\omega(u)=j\omega(j)+\int_j^u\omega(t-1)dt\) shows the range on
\([j,j+1]\) lies inside that on \([j-1,j]\) with width at most
\(1/(j+1)\) times the previous width. Thus it contains the limit \(h\) in
its closed hull and has width at most \(1/(j+1)!\), bounding the entire
omitted tail. Finally \(m_0e^{-H_{m_0}}\le h\le m_0e^{-H_{m_0}+1/m_0}\)
and a Taylor enclosure of the two exponentials give the rational bracket
for \(h\); \(2^{c-1}\) is bracketed by integer powering.

For mesh \(120000\), cutoff \(9\), outward-rounded decimal summaries are
\[
 -2.000063<B(.3434)<-2.000045,\qquad
 -1.999597<B(.3435)<-1.999579 .
\]
The exact sign decisions in the code use fractions, not printed decimals.
An ordinary numerical (non-certificate) quadrature estimates \(c_*\simeq
0.34341162\). The finite-dilation inequality was also checked for all
\(2\le A\le N\le259\); game audits and time split are in the round summary.
