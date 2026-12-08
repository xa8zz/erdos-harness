# An all-rank replacement for the failed integer offers

The harmonic theorem proves a legal simultaneous **smooth homogeneous**
S rule on every generic tied family. At exact residual capacity \(C\),
give an \(r\)-element distinct-size slot the offer
\[
                   r^r\prod_{i\in E}(a_i/C).
\]
For a donor with counts \(k_i\) and cost at most \(C\), put
\(x_i=k_i a_i/C\). Its total load over *all* tied ranks is at most
one by `harmonic-budget.md`. If the sum of \(x_i\) is below one,
enlarge the probability vector coordinatewise. This is the
unclamped real optimal-box price, not the integer optimum. It
continues to hold after conditioning on a common family of locks
which occur once in every slot of this donor, using residual
capacity and costs. Exact singleton slack can be retained: with
\(k\) singleton labels of residual size \(t\) and
\(j=\lfloor C/t\rfloor\), all composite residual slots together
cost at most \((1-kt/C)^2\le1-k/j\) for \(k<j\), and none fit
when \(k=j\). Empty residual gets the unique slot.

For a finite-width compactness transfer it is enough to remove
nonliftable incidence patterns at fixed minimum atom size and depth.
There are then only finitely many incidence patterns. If the
contrast row space has a relation supported inside a retained
edge, it has an integer such relation for that pattern, hence one
of finitely many discarded tag hyperplanes. Otherwise the common
kernel admits generic positive perturbations. The harmonic
inequality depends on the pattern alone once the donor probabilities
are free, so it also holds at a nongeneric limit of that liftable
pattern. Lock/floor guards and damping are still required as in
M2's previously audited real-board transfer.

On a class of **one fixed rank**, water filling gives even the
clamped real optimum with counts bounded below by one. This does
not yet authorize taking the maximum of all-rank smooth and a
stronger clamped pair/triple price pointwise, or simultaneous
clamped offers across genuinely different ranks. Convex mixtures
of full valid budgets remain valid. No new opening exponent is
obtained here without an appropriate transfer sign.
