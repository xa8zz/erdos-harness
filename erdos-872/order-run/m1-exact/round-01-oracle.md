# A labelled simplex that does not throw out the composite mass

Use \(b_i\) distinct prime labels of integer cost \(i\); a vertex is
an **individual** nonzero exponent vector \(e=(e_{i,j})\) with
\(\sum i e_{i,j}\le M\). A legal move erases its coordinatewise lower
and upper cones among live vectors. The two starters are computed by
ordinary alternating max/min, an exact finite game for each choice of
\((M,b)\). Replacing a class of labels by one vector of bin counts
changes the cone relation; two distinct primes in one bin are not
comparable. The unlabelled single-atom-per-bin model has a partition
generating function, not the density of integers.

**Nondegenerate diagonal.** Set
\[
 b_i=i^{-1}\sum_{d\mid i}\mu(d)2^{i/d}=2,1,2,3,6,9,18,30,\ldots
\]
(the displayed list begins at \(i=1\)). This is exactly the
divisibility game on monic, nonconstant \(\mathbb F_2[t]\) polynomials
of degree at most \(M\). Unique factorization and the \(2^d\) monic
degree-\(d\) polynomials give the formal identity
\[
       \prod_{i\ge1}(1-z^i)^{-b_i}=(1-2z)^{-1}.
\]
There are **exactly** \(2^{M+1}-2\) sites, \(b_i 2^{-i}\sim 1/i\)
prime harmonic mass at degree \(i\), and all prime powers and
shared-label incidences are present. Incrementing \(M=3,4,5,6,7,8\)
therefore gives \(14,30,62,126,254,510\) vertices on one growing
sequence with \(\log n\asymp M\) and \(H\asymp\log M\).
This proposal was passed to M4. It is an arithmetic analogue, **not**
proved to share an exponent with the integers; fitting six sizes
would not establish even its own exponent.

By contrast, M4's `rounded-wall.md` (`f9ae486` on its branch) proves
that actual prime multiplicities on uniform normalized log bins with
ceiling-rounded costs give exponent **1** on every diagonal
\(M=o(\log n)\). Every fixed \(M\) in that system gives both lengths
\((1+o(1))\pi(n)\). The function-field choice changes that scaling,
not just the selection policy.
