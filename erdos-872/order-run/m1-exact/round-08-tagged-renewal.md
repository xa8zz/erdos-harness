# Exact two-smallest-axis price from a tagged atom and a scalar

This is an all-depth price identity for a prescribed stationary
finite-state emission law. It is not an independently rounded
decimal pressure crossing. The same calculation permits extra
feasible banks on older axes and bounds the full price.

**Why one tag suffices.** If two or more atoms in a subset lie in
the still-unseen suffix, they are smaller than every historical
selected atom. Thus no old atom enters the two smallest. If there
is exactly one new atom, only the smallest old atom can be the
second-smallest. This partitions the true two-axis coupon calculation;
there is no interchange of the optimum with an expectation.

Let \(\Lambda_s\) be the intensity measure of **all** future individual
atom sizes in residual units, conditional on the previous state \(s\).
Its total count can be infinite, but \(\int x\,d\Lambda_s=1\)
since the infinite path exhausts its unit budget. The two scalar
distribution functions
\[
 N_s(z)=\Lambda_s((z,1]),\qquad
 M_s(z)=\int_{(0,z]} x\,d\Lambda_s(x)
\]
satisfy expectations over the next head \((D,u,s')\):
\[
 N_s(z)=\mathbb E_s[\#\{a_i>z\}+N_{s'}(z/u)],\qquad
 M_s(z)=\mathbb E_s[\sum_{a_i\le z}a_i+uM_{s'}(z/u)].
\]
Use \(N_s(z)=0,\ M_s(z)=1\) for \(z\ge1\). Since \(u\le1/2\)
these are acyclic on increasing threshold grids. For upper bounds
on \(N\), use upper head sizes and round \(z/u_{\rm hi}\) down
on the grid; for \(M\), use upper sizes for the mass, lower ones
for the inclusion test, upper \(u\) outside, and round
\(z/u_{\rm lo}\) up inside.

Let \(R_s(t)\) be the expected sum of two-axis negative log prices
for all future subsets with at least two atoms, in capacity \(t\).
Price immediate head subsets of size at least two exactly. For each
present \(S\subseteq D\) there is always a branch
\[
                  R_{s'}\big((t-\textstyle\sum_S a)/u\big).
\]
If \(S\ne\emptyset\) add the expected price of exactly one further
atom from \(\Lambda_{s'}\), charging all present atoms of \(S\)
once and permitting extra copies of its smallest. That further atom
can be arbitrarily many entire heads away. If \(S=\emptyset\) omit
this branch inside \(R\), as its eventual subset would have size
one. At the first omitted parent include that singleton branch for
*all* proper \(S\), as well as its direct nonempty proper prices.
This is the exact two-smallest-axis renewal at infinite tail depth.
To upper bound the full negative log price, older head multiplicities
can also be banked on the branches having at least two later atoms,
as in [the original bank](round-07-banked-dimer.md).

**Integer Stieltjes evaluation.** Let a finite list of feasible
old choices supply bank products \(p_j\) and remaining budgets
\(t_j\) in the next residual's units. For a single new atom \(x\),
its achieved capacity is \(b(x)=\max_j p_j\lfloor t_j/x\rfloor\);
a term with zero copies does not contribute. Then exactly
\[
 b(x)\le m\quad\Longleftrightarrow\quad
 x>T_m,\qquad
 T_m=\max_j\frac{t_j}{1+\lfloor m/p_j\rfloor}.
\]
For a bank \(B\ge1\), use \(\ell_B(m)=\log(1+1/(Bm))\);
the reciprocal version uses \(1/m\). On \(x>T_L\) the integrated
price is
\[
 \sum_{m=1}^{L-1}(\ell_B(m)-\ell_B(m+1))N_{s'}(T_m)
       +\ell_B(L)N_{s'}(T_L).
\]
All coefficients are **positive**. In particular the difference is
exactly \(\log(1+1/[m(B(m+1)+1)])\), avoiding any subtraction
of upper and lower logs. Put \(z=\min(1,T_L)\); on \(x\le z\)
the tail is at most
\[
 \frac{M_{s'}(z)}{B\max_j p_j(t_j-z)}.
\]
Indeed \(p_j\lfloor t_j/x\rfloor\ge p_j(t_j-x)/x\). The same
inequality with \(z=1\) and total tagged mass one is a global
alternative upper bound. Taking all possible copies of the older
minimum recovers the exact two-axis singleton capacity; any smaller
list is still a rigorous favorable player offer.

**A quadratic super-solution below the residual grid.** Put
\[
 z_s=\mathbb E_s\sum_{|J|\ge2} x_{\min J}x_{\rm second\ min\ J}.
\]
At each next head its affine recursion has constant term
\(\sum_{|S|\ge2}\min S\,\operatorname{secondmin}S
+u\sum_{\emptyset\ne S}\min S\), and continuation
\(2^{|D|}u^2 z_{s'}\). The second term uses the identity that all
future individual atoms sum to one. In capacity \(t=1+1/v\) take
one copy of every selected atom and spend half of the guaranteed
extra slack \(1/v\) on each of the two smallest. This bounds the
whole nonsingleton negative log cost by \(4v^2z_s\). The existing
linear slope \(D_s\), which majorizes the expected sum of minima
over *all* nonempty masks, also gives \((D_s-1)v\): singleton
minima sum to one exactly.

The current direct verifier takes integer bank/size envelopes before
querying \(T_m\), directed count/mass CDFs, the better of the tail
and global bounds, and both subgrid bounds. The representative
midpoint and empirical free-energy radar are separate. A lower
witness evaluating below two at `.602` cannot exclude a positive
pressure sign there.
