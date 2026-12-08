# Blind audit: M1 `a508d66`

**Pass.** For each starter separately, the exact minimax
\(E=|D\cap(n/\log^2 n,n]|\) of the monotone endpoint game satisfies
\(L\le(2+o(1))E\le(\log n)^{o(1)}L\) for the unrestricted arithmetic
length (absorbing constant 2 in the last subpower). Thus upper and lower
logarithmic exponents transfer **without** a convergence assumption.
Neither the existence of a limit nor equality between starters follows.

**Order and the coupling.** All arrows are taken in the declared
poset \(X=\{2,\ldots,n\}\). A live move's ideal has no element in the
prior upset (or the move would already be there), and conversely its
filter misses the prior downset. Strict arrows assign equality exactly
once. For states with \(D_0\subseteq D_1,\ U_1\subseteq U_0\), a
virtual P move unavailable in state 1 must already be in \(D_1\), so
its whole ideal is paid. Any real maximum adds no strict upper point
to \(U_1\). Dually an unavailable real S move lies in \(U_0\), whose
filter is already lost; any virtual minimum adds no strict lower point
to \(D_0\). Equal moves preserve both inclusions immediately. Both sides
move at the same turn index until one terminates. If 0 ends first,
state 1 already contains its bank. If 1 ends first, every future
\(D_0\) is in the complement of current \(U_0\), hence in terminal
\(D_1\). Nonnegative terminal weights imply the two required inequalities.
Extending a P move upward or S move downward therefore weakly improves
the appropriate post-move state. P's maximal move and same-mover
monotonicity give \(V_P\ge V_S\) at every state. Disjunctive sums of
independent components inherit this; this is not naive addition of
either starter value, nor an assumption of independent arithmetic cones.

**Historywise transfer.** On an unrestricted saturated history \(A\),
all large P moves enter \(D\) by equality. Thus
\(\ell\le 2v+2n/K+1\), \(K=\log^2 n\). The mandatory isolated primes
above \(n/2\) imply \(\inf_A\ell\gg n/\log n\), so the additive term
is uniformly \(o(\ell)\) and gives the stated multiplicative bound
as \(n\to\infty\) (not a finite statement where \(T_n\) is empty).
Every scored \(y\) divides some played \(x\), and \(x/y\le K\);
cofactor **1** belongs in \(d_K(x)\) although 1 is not a game vertex.
Independently expanding the \(r\)-tuple of cofactors bounds the mean
of \(d_K^r\) by \(\sum_{d_1,\ldots,d_r\le K}1/[d_1,\ldots,d_r]\).
Removing the individual size restrictions, but not \(p\le K\), yields
the product in the proof: the local exponent maximum \(j\) occurs in
\((j+1)^r-j^r\) tuples. Its linear coefficient is \(2^r-1\), with the
tail \(O_r(p^{-2})\) uniformly. Mertens and Hölder give
\(v/\ell\ll_r(\log n)^{1/r}(\log(2K))^{(2^r-1)/r}\).
For any tolerance choose \(r\) fixed first, then let \(n\to\infty\).
These historywise inequalities compare extrema on the identical
unrestricted history set; the finite endpoint theorem changes only
the move set of the **colored-score** game.

**Useful consequence.** If \(L_{\min S}\) restricts only S's moves in
the length game, the same pathwise comparison plus existence of an
optimal minimal-only S for the colored game gives
\(L\le L_{\min S}\le(2+o(1))E\le(\log n)^{o(1)}L\).
There is a symmetric lower guarantee for restricting only P to maxima.
This explains why endpoint diagnostics can inform the exponent, but
not why finite raw-length values should be exactly equal.

`audit_endpoint.py` exhausts colored downset/upset states, not merely
states reached from an empty board. Across 942 small poset/weight
instances it checked 90,692 states with side to move, comparing both
minimax recurrences, nonnegative initiative and state monotonicity.
For every saturated arithmetic antichain on \(n=2,\ldots,45\) it
tested the pathwise inequalities for the extremal assignments of
actual P equalities, both starters: 133,184 checks. A separate
cofactor-lcm enumeration checked 48 exact rational moment inequalities.
