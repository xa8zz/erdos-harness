# A bounded cut price and convergent finite-block pure clone pressure

**Ideal pure-prime product, not the game exponent.** A cut in a
superincreasing prime path costs at most an absolute constant in its
*entire* mixed log coupon bill, independently of the lengths on either
side. This gives a finite-block characterization with a two-sided
\(O(1/d)\) error in log pressure. No hypothesis about a random typical
path is needed for the cut inequality.

Suppose a list of normalized prime costs \(x_1,\ldots,x_d\) has
\(R_0=1,\ R_i=R_{i-1}-x_i>0,\ R_i\le R_{i-1}/2\). For strict purity
take \(x_i>R_{i-1}/2\); ties at one half are null under the path law
and are **not** included in the assertion about integer clone counts.
For any nonempty index subset \(S\), at initial capacity \(R\) write
\[
 b_R(S)=\max_{\sum_{i\in S}k_i x_i\le R,\ k_i\ge1}\prod_{i\in S}k_i,
 \qquad \beta_R(S)=b_R(S)/(1+b_R(S)).
\]
Let \(G_R(B)=\prod_{\varnothing\ne S\subseteq B}\beta_R(S)\). At a cut
after \(m\) primes, write \(A=[1,m],B=[m+1,d]\). Then
\[
 e^{-C}\,G_1(A)G_{R_m}(B)
 \ \le\ G_1(A\cup B)\ \le\ G_1(A)G_{R_m}(B),\qquad C<85.   \tag{1}
\]

Any subset containing **every** outer prime has one copy of each:
the first is a strict majority and the next is a strict majority
of the residual, and so on. The components involving these primes
and a nonempty suffix are exactly the child product \(G_{R_m}(B)\).
Subsets with no suffix give \(G_1(A)\). For every other subset there
is a unique first omitted outer prime \(i\). All earlier primes are
again single mandatory copies. What remains is an exterior nonempty
set \(E\) of later primes meeting the suffix, at capacity
\(R_{i-1}\). Multiplying these exterior factors gives exactly the
ratio in (1).

Normalize that capacity to 1. All later primes together have mass
at most \(1/2\). If \(|E|=k\), assign one copy of each then split
the remaining capacity into \(k\) equal parts, rounding down each
additional count. Thus \(1/b(E)\le(2k)^k\prod_{j\in E} x'_j\)
in these normalized units. For a superincreasing sequence of
nonnegative entries of total mass \(u\), its elementary sum of order
\(k\) is at most \(u^k/\prod_{j=1}^k(2^j-1)\): each partial sum is
at least \(u(1-2^{-j})\), so it majorizes the corresponding infinite
halving sequence. Splitting/redistributing mass toward the less
concentrated sequence increases elementary sums. For a finite
input of length \(m\), first compare with the halving sequence
whose entire tail starting at position \(m\) is gathered into its
last entry. All the partial-sum comparisons hold. Splitting this
*geometric* last entry out to infinity only increases elementary sums.
The value on a halving sequence follows by separating the first
entry in the generating product and rescaling the rest by \(1/2\).

In every \(E\) mark any of its suffix primes, allowing overcounting.
The normalized suffix mass at level \(i\) is at most \(R_m/R_{i-1}\),
and the other \(k-1\) factors contribute at most the elementary sum
at \(u=1/2\). Since \(-\log\beta(E)=\log(1+1/b(E))\le1/b(E)\),
the total log bill at level \(i\) is at most \(C R_m/R_{i-1}\), where
\[
 C=\sum_{k\ge1}\frac{(2k)^k2^{1-k}}{\prod_{j=1}^{k-1}(2^j-1)}
       <84.925751<85.
\]
Indeed the next-term ratio is
\((k+1)(1+1/k)^k/(2^k-1)\le3(k+1)/(2^k-1)\); bound the tail after
15 by its 15th term. The sum of the geometric \(R_m/R_{i-1}\) over
the cut is at most 1, proving (1).

## Consequence for the ideal pressure

Integrate \(G_1\) on the \(d\)-step pure path with the usual product
of tilted factors \(u^{-c}du/(1-u)\), \(u=R_i/R_{i-1}\in(0,1/2)\),
and call the result \(Z_d(c)\), for \(c<1\).
The child product after normalization uses exactly the same law.
Integrating (1) proves
\[
    e^{-C} Z_j(c)Z_k(c)\le Z_{j+k}(c)\le Z_j(c)Z_k(c).
\]
Thus \(P(c)=\lim_d Z_d(c)^{1/d}\) exists and for **every** \(d\),
\[
     d^{-1}\log Z_d(c)-C/d\ \le\ \log P(c)\
                            \le d^{-1}\log Z_d(c).
\]
This identifies a convergent hierarchy for the complete ideal
pure clone law. The constants are deliberately coarse at \(d=2,3\).
Since \(Z_1(c)=\frac12\int_0^{1/2}u^{-c}du/(1-u)\), \(P(0)<1\)
and \(P(c)\to\infty\) as \(c\uparrow1\). The finite positive
log-convex functions \(\log Z_d/d\) converge to a finite convex
\(\log P\) on \(c<1\), hence a continuous one. Increasing \(c\) by
\(h>0\) multiplies pressure by at least \(2^h\). In particular the
ideal pure critical exponent is the **unique** root \(P(c)=1\);
see the [numerical sign bracket](https://github.com/xa8zz/erdos-harness/blob/773194e/erdos-872/order-run/m1-exact/round-03-clone-pressure.md).
This law is for generic continuum costs, ignoring integer tie
hyperplanes, not for full composite roots.

`python3 pure_block_boundary.py` checks the constant with rationals
and the exact mixed-factor identity and bounds over finite integer
paths. Formula (1) concerns prices of well-formed static clone boxes.
It does not grant P a hereditary lower-density statement for actual
carriers in every mixed ancestor context. An actual cost-free
restart, including one at block length two or three, does not follow.
