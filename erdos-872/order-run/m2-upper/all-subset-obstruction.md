# All static label-symmetric subset coupons still stop below \(2/3\)

**What this rules out.** This is a lower bound on the cost of an *upper
certificate*, **not** on \(L(N)\). Enlarge the Wave 1 pressure test
generously: give every terminal prime-factor subset a survival multiplier
\((1+g)^{-1}\), no majority/square-root restriction, and allow arbitrary
prices subject only to the static one-donor unit budget. Give a pure
prefix a free half-draft. The prices may depend on the full log profile
and the fixed prefix, and separate support types may even have separate
phases. The required symmetry is that substituting primes of the same
size bin leaves that support's offered price unchanged, and all such
labeled slots incur that price together if one integer preempts them.
Charges are tested against *arithmetically possible* donors, not only
survivors of the observed game. Each global subset is used at most once.
This relaxation includes the old coupon products. It does not cover an
incidence-dependent price, geometric guards that remove donor options,
or conditional component prices such as [these](component-draft.md).

**Conclusion.** Even this optimistic product test fails at \(c=2/3\).
No nonprime root is needed for the obstruction. In particular allowing
every missing non-majority subset *alone* cannot reach the range
\(0.70\)--\(0.79\). This is not a proof that it cannot improve \(0.551\)
or cannot reach \(0.63\).

## Cloning is a necessary budget test

Restrict the fixed-depth kernel to paths all of whose canonical roots
are primes. At each step write \(u=\log_N(N/p)\) in local coordinates.
Its one-step measure is \(du/(1-u)\), \(0<u<1/2\); separately tilt it by
\(u^{-c}\) as usual. Each successive quotient gets the same kernel.
Retain \(u\le b=27/64\) at every step. After the next prime is **omitted**,
the available smaller relative log sizes \(x_1,x_2,\ldots\) have total at
most \(u\), and their tail after \(i\) more prime roots is at most \(ub^i\).

Classify a divisor subset by its first missing prime in prefix order.
It consists of the entire preceding prefix and a subset \(J\) of this
smaller tail. The empty-tail choices are pure prefixes; their multipliers
are at least \(1/2\), one per level including the full terminal prefix.
Ignore the empty global subset, which is not a legal move.

For nonempty \(J\), there is a necessary inequality
\[
 g_J\le\frac1{\prod_{i\in J}m_i}
 \quad\text{whenever integers }m_i\ge1,\quad
                    \sum_{i\in J}m_i x_i < 1.                 \tag{2}
\]
Indeed take one donor containing the fixed prefix and \(m_i\) different
primes of each type \(i\). It contains \(\prod m_i\) distinct assignments
of the *same* offered slot. Its allowed log mass after the prefix is 1
in the relative units. Each fixed open bin contains enough primes as
\(N\to\infty\); for limiting profiles use strict inequalities and omit
bin-end/equality hyperplanes of measure zero. If needed an additional
microscopic factor makes it a proper multiple. Allowing other support
types their *own* budget only strengthens the attempted certificate.

For a singleton the loss \(\log(1+g)\) is at most \(5x_i/4\) off reciprocal
integer boundaries: with \(s=\lfloor1/x_i\rfloor\ge2\) one has
\((s+1)\log(1+1/s)\le3\log(3/2)<5/4\).
For a rank \(k\ge2\) subset use
\(m_i=1+\lfloor(1-u)/(kx_i)\rfloor\).
Their total log mass is at most \(\sum_Jx_i+1-u\le1\), strictly below
except null equalities (or first truncate the infinite tail). Thus
\[
                  \log(1+g_J)\le (k/(1-u))^k\prod_{i\in J}x_i .
\]

The elementary symmetric sum \(e_k(\mathbf x)\) is bounded by that of
the infinite geometric list \(u(1-b)b^{i-1}\). Here is a direct
finite-list proof, also covering an unfinished terminal tail. Write
\(A_1=1,\ A_k=A_{k-1}(1-b)b^{k-1}/(1-b^k)\). If the first smaller prime
leaves relative fraction \(t\le b\), its size is \(u(1-t)\).
Induction on the remaining list length bounds \(e_k/u^k\) by
\(A_k t^k + A_{k-1}(1-t)t^{k-1}\), using the identity separating
terms containing the first prime. For \(k\ge2\) both terms are
nondecreasing on \(0\le t\le b<1/2\), and at \(b\) their sum is \(A_k\).
Rank one just uses total log mass. Thus the desired upper bound is
\[
   \frac{[u(1-b)]^k b^{k(k-1)/2}}{\prod_{j=1}^k(1-b^j)}.
\]
Thus the entire loss of **all** nonempty-tail coupons at this prefix is
at most
\[
 F_b(u)=\tfrac54u+
  \sum_{k\ge2}\frac{[ku(1-b)/(1-u)]^k b^{k(k-1)/2}}
                       {\prod_{j=1}^k(1-b^j)} .
\]

## Exact sign certificate

For the ratio of successive summands at rank \(k\ge8\) use
\(3(k+1)u(1-b)b^k/[(1-u)(1-b^{k+1})]\), since
\((1+1/k)^k<3\). It decreases in \(k\) and is \(<1/20\) at \(u=b,k=8\).
In the integral put \(u=t^3\), \(t\in[0,3/4]\). On each of 128 rational
intervals use \(F_b\) at the right endpoint, the density factor
\(1/(1-u)\) at the left, and the degree-23 odd Taylor lower bound to
the exponential; every rounding direction is explicit. The result is
\[
 \int_0^b u^{-2/3}e^{-F_b(u)}\frac{du}{1-u}
       \ \ge\ \frac{2562601627}{1250000000}=2.0500813016>2 .
\]
Retaining only these prime paths and charging all the pure prefixes at
\(1/2\) therefore leaves depth-\(d\) normalized moment at least
\((2.0500813016/2)^d>1\), instead of contracting. Everything numeric
in this inequality is reproduced by `python3 all_subset_barrier.py`
using rational arithmetic. The obstruction is specifically the memoryless
slot-price ansatz on separated prime chains, not the small-root cutoff
and not a ceiling on any minimax strategy.
