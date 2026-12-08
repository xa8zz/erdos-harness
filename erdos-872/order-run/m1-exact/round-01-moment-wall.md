# Even every fixed-order *labelled* divisor marginal misses a log power

**Theorem (true reachable continuations).** For each fixed \(r\ge1\)
there are arbitrarily large common integer boards \(n\) with two legal
residuals, both with Shortener next, such that:

* The live counts divisible by **every specified integer with at most
  \(r\) distinct prime factors** agree in the two positions. This retains
  actual prime identities, not just the ranks of the divisors.
* For any fixed uniform finite prime-log binning, the full histograms
  of live binned prime multisets are identical (along the constructed
  sequence).
* Their true continuation values differ by a factor
  \(\gg_r \log n/\log\log n\).

Thus an all-histories bilateral value approximation from these data
cannot have distortion \((\log n)^{o(1)}\). This does not say that
either prehistory occurs on optimal play from the empty board. A
strategy restricted to its own histories, or a state recording a
high-order blocker, evades this obstruction. Our explicit periods grow
at most exponentially in \(k\), so these particular terminal regions
have only \(n^{o(1)}\) sites: they do not preclude a theorem with an
additive error measured against the **opening** value. The obstruction
is to relative continuation values, exactly the quantity a
state-uniform multiplicative sewing theorem would use.

## Indistinguishable defect laws

Put \(k=r h\), \(h\to\infty\), and let \(d_i\) be
\(0,1,h,2h,\ldots,rh\). The signed barycentric weights
\[
 w_i=\left(\prod_{j\ne i}(d_i-d_j)\right)^{-1}
\]
annihilate polynomials of degree \(\le r\), by taking the top
coefficient in Lagrange interpolation at these \(r+2\) nodes. Orient
the signs so the atom at zero is positive. The positive and negative
parts have equal mass. Normalize them to probability laws \(A,B\).
They have the same first \(r\) moments, \(B(0)=0\), and
\(1-A(0)=O_r(1/k)\): for \(i\ge2\), \(|w_i/w_0|=O_r(1/h)\) because
its numerator has order \(h^r\) and its denominator order \(h^{r+1}\).

Given \(d\), choose a uniform \(d\)-subset of \([k]\) of defective
coordinates. The probabilities of any specified pattern of at most
\(r\) coordinates agree under the two laws. A pattern with \(b\)
defects and \(a\) nondefects has conditional probability
\((d)_b(k-d)_a/(k)_{a+b}\), a polynomial in \(d\) of degree \(\le r\)
divided by a positive constant. Here \((s)_j\) is the falling factorial.

## Distinct monomials without leaking identities through a private label

Use distinct primes \(a_i,b_i\) for each coordinate. A pattern contributes
\(s=\prod_{i=1}^k(a_i\ \text{if nondefective, else }b_i)\); set
\(c=\prod_i a_i\). Choose a common period \(t\) clearing the individual
pattern probabilities of both laws. There are only \(r+2\) possible defect
counts, and weights for each \(d\) have denominators at most
\(k^{O_r(1)}\binom{k}{d}\); hence \(t\le \exp(O_r(k))\). Take \(t\) at
least \(k\) by multiplication if necessary. On a wheel of length \(t\)
list the exact pattern multiplicities. Use separate wheels for the two
laws.

Introduce distinct private prime pools \(u_{j,l}\), \(1\le j\le r+1\),
\(l\in\mathbb Z/t\). For **every** index tuple \(\mathbf l\) create the
top target
\[
        X_{\mathbf l}
          =s_{\sum l_j\bmod t}\prod_{j=1}^{r+1}u_{j,l_j}.
\]
There are \(M=t^{r+1}\) distinct targets. Conditioning on up to \(r\)
specified private labels either gives inconsistency within one pool or
leaves at least one coordinate free, so the residue remains uniform.
The mixed counts for any total of \(\le r\) private and shared primes
therefore agree exactly, not merely asymptotically. Using one private
label per target instead would leak the assignment already at order 2.

Include in **both** positions the identical family of proper extensions
\[
       T_0=\left\{c\prod_{j\in J}u_{j,l_j}: J\subsetneq [r+1]\right\}.
\]
The union of \(T_0\) and the tops is order-convex: the only proper
comparabilities ending in tops are between \(T_0\) and an all-\(a\)
top, and every intermediate divisor belongs to \(T_0\). All tops have
the same rank. In A, S plays \(c\); only \(M(1-A(0))\) isolated tops
survive. In B, *every top is already isolated*, so its value is at least
\(M+1\). Their ratio is \(\gg_r k\).

## Arithmetic cost and verification

Apply the [convex realization](round-01-residuals.md) on a common board,
with the optional three-vertex gadget to set the next player. The
common prime multiplier on each remaining site preserves all the
marginal equalities (and all remaining vertices are squarefree).
Choose the \(2k\) shared primes in a single interval of sizes
\(\asymp k\log k\); the \(O_r(t)\) private primes can be taken
\(\ll_r (t+k)\log(t+k)\). Thus the maximum monomial including any
necessary marker has log \(O_r(k\log k)\). The board can be taken of
size \(n=O(K^2)\) as in the realization; also \(\log n\gg k\log k\)
from the \(k\) distinct factors of \(c\). So
\(k\asymp_r \log n/\log\log n\). All shared and private coordinates
have \(\log p/\log n=o(1)\), and the sole large tag is identical;
therefore full per-bin profile multisets really do coincide for fixed
bins. The two algebraic families have identical counts even within
each pooled live rank, as \(T_0\) is identical.

`python3 moment_wall.py` checks the rational moment and all mixed-pattern
identities through \(r=7\). It separately materializes every labelled
top and counts all mixed labelled subsets for \((r,k)=(1,3),(1,8),(2,4)\).
At \((2,4)\) there are 729 tops per family, an A value at most 487 and B
at least 730; the growing separation is the proof as \(h\to\infty\), not
a numerical extrapolation of this small case.
