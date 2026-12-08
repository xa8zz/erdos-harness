# All prime powers may be removed at the logarithmic-exponent scale

**True minimax reduction for both starters.** Work on the unweighted
monotone endpoint game [established here](round-02-endpoint-bridge.md).
Let \(X=\{2,\ldots,n\}\), \(S=\{x\in X:\mu^2(x)=1\}\).
Writing \(E_i\) for either starter's endpoint value,
\[
       E_i(S)\le E_i(X)\le(\log n)^{o(1)}E_i(S).
\]
This is not pointwise radical-preservation of the original legal
length histories. The result transfers via the actual endpoint payoff.
The same proof works after deleting a set of primes, provided the
residual board still has \(\gg n/\log n\) isolated large primes, e.g.
after M4's small-prime removal.

**Exact weighted retraction.** For every nonnegative weight supported
on squarefree vertices, the exact value on \(X\) equals its value on
\(S\). One direction uses that \(S\) is a downset. In the other
direction couple real P to virtual P by projecting a real move \(x\)
to \(\mathrm{rad}(x)\). All squarefree divisors of \(x\) divide that
radical. Maintain \(D_X\cap S\subseteq D_S,\ U_X\cap S\supseteq U_S\).
If the radical is virtually up then \(x\) was real up, impossible.
If virtually down all needed claims are already virtual; otherwise
claim the live radical and extend to a virtual maximum. A virtual
S move \(y\) cannot already be real down. If live, take a real
minimum below it; if already real up any real minimum works. These
actions preserve both inclusions, including early termination.
This is M4's odd-shadow coupling applied to another interior map.
It works with \(1\) adjoined on both sides as well.

**Controlling the radical fibers.** For uniform \(x\le n\),
\(\mathbb E[(x/\mathrm{rad}(x))^\theta]=O_\theta(1)\) for each
fixed \(0<\theta<1\). Expand the multiplicative weight in positive
prime-power increments and bound divisibility frequency by \(1/d\):
the \(p\)-factor is \(1+O_\theta(p^{\theta-2})\), since its
nonconstant part begins at \(p^2\). Hence \(x/\mathrm{rad}(x)>B\)
costs \(O_\theta(n/B^\theta)\) vertices. Take \(B=(\log n)^2\),
\(\theta=3/4\), giving \(o(n/\log n)\).

For the rest, one squarefree \(y\) has at most
\[
    \#\{d\le B:\mathrm{rad}(d)\mid y\}
       \le B^s g_s(y),\qquad
       g_s(y)=\prod_{p\mid y}(1-p^{-s})^{-1}
\]
preimages, for any fixed \(s>0\). For every fixed \(r\ge1\),
\(\mathbb E[g_s(y)^r]\ll_{s,r}1\) over all \(y\le n\), by the
Euler product \(\prod_p[1+((1-p^{-s})^{-r}-1)/p]\). Its logarithmic
tail is \(O_{s,r}(\sum_p p^{-1-s})\). A downset \(D\) containing \(x\)
contains \(\mathrm{rad}(x)\), so Hölder gives the **uniform pathwise**
\[
 |D|\le C_{s,r} B^s n^{1/r}|D\cap S|^{1-1/r}
                     +O(n/(\log n)^{3/2}).
\]
Apply minimax using the monotone right side and the exact weighted
retraction. On the squarefree board the isolated primes \(>n/2\)
guarantee at least \(\gg n/\log n\) total plays, and P's turns
individually count in its downset, so \(E_i(S)\gg n/\log n\).
The ratio is at most \((\log n)^{2s+1/r+o(1)}\), and \(s,r\) may
be chosen after the desired accuracy. This proves the assertion.

In particular the common exponent is that of the Hanner mean of the
rooted, **unweighted squarefree knapsack complex**
\(\{A\subset\{\text{primes}\}:\sum_{p\in A}\log p\le\log n\}\).
This uses M4's rooted factor-two sandwich, equally valid on the
squarefree complex. It does not by itself locate the exponent relative
to \(5/8\).

**A tempting shifted-complex shortcut fails.** Since this complex is
shifted under replacing a large prime by a smaller missing prime, one
might always open on the primorial facet. Exact unweighted DP
(`squarefree_open.cpp`) disproves this at \(n=78\): the unique optimal
maximal P move is \(78=2\cdot3\cdot13\), not
\(30=2\cdot3\cdot5\); the unrestricted endpoint values without
the root 1 are \(24,15\). The code strips only *pairs* of isolated
unit items, which form a constant one point by answering any move in
the reserved pair with its mate.
