# The ideal equilibrium can see a rare mark after a good exterior history

Let \(Q\) be an unrestricted ideal equilibrium as in M4's
[variational theorem](https://github.com/xa8zz/erdos-harness/blob/256a382/erdos-872/order-run/m4-oracle/hour6/joint-pressure/unrestricted.md).
Fix \(m\), and let \(B\) be a bounded-rank \(m\)-head set of
positive raw probability \(\mu^m(B)\). For **each fixed**
positive-\(Q\) event \(A\) measurable outside those \(m\) sites,
\[
                        Q(A\cap\{X_{1:m}\in B\})>0 .
\]
In particular one can choose a useful positive-probability past
guard-coefficient bound first and only *then* a much rarer reset
or mark depending on that bound. Unconditional equivalence of
the \(m\)-coordinate marginals alone would not justify this.
There is no uniform positive number over all exterior conditions.

Suppose the displayed probability is zero. Strengthen \(A\) by
the good-site condition on all \(m\) edit positions from the
variational theorem. For almost every sequence \(r_{-n}=o(n)\),
and these are finitely many positions, so a sufficiently large
deterministic rank-envelope cutoff leaves probability \(p>0\).
Call the strengthened condition \(G\). For a change at any such
window the existing three-head bound limits the finite-word
energy increase by a constant \(L\), also after other disjoint
windows have been replaced by the same bounded-rank alphabet:
the three-head rank sums increase by at most three times its
rank bound. This remains true if \(G\) uses additional atoms
inside the edited window; the *predictor* used below reads only
the unedited exterior event \(A\).

Choose a small Bernoulli rate \(s>0\) with
\(\,H(s)>2s(L+\log(1/\mu^m(B)))\). For any \(\varepsilon>0\)
there is a finite-exterior predicate \(A_R\), reading at most
\(R\) coordinates to either side, with
\(Q(A\mathbin{\triangle}A_R)<\varepsilon\) (finite cylinders
generate the exterior sigma-field). Work on a lattice of spacing
greater than \(2R+m\), using only interior windows in a length-\(d\)
sample. On sites satisfying \(G\cap A_R\) toss an independent
\(s\)-coin. Replace successes by independent \(\mu^m(\cdot\mid B)\)
draws. Write \(I\) for the edit mask and \(Y\) for the result.
If \(n\) is the number of candidate lattice windows, their
common eligibility probability \(p'\) is at least \(p-\varepsilon\),
and \(\mathbb E|I|=np's\).

The finite exterior of a candidate is unchanged by every edit.
Therefore \(J_i=1\{A_R(Y),\,Y_{i:i+m-1}\in B\}\) never misses a
true edit. Its false-positive probability is at most
\(Q(A_R\cap B)\le\varepsilon\), using the assumed null intersection.
Binary entropy and subadditivity give
\(H(I\mid Y)\le H(I\mathbin{\triangle}J)\le n H(\varepsilon)\)
for \(0<\varepsilon<1/2\). Unlike the unconditional visible-edit
proof, perfect decodability is not needed.

Condition on \(I\), discard edited original coordinates, then
insert the independent restricted-\(\mu\) draws. The relative
entropy chain rule, including the residual decoding uncertainty,
gives
\[
 D(Y\Vert\mu^d)\le D(X\Vert\mu^d)-H(I\mid X_{1:d})
       +\mathbb E|I|\log(1/\mu^m(B))+H(I\mid Y).
\]
For instance this follows by first including the revealed mask
on both sides, then forgetting it after the edit. The entropy
of the mask given the entire original sequence is \(np'H(s)\),
so the weaker conditioning on \(X_{1:d}\) yields at least this.
The expected finite energy increases by at most \(Lnp's\).
The trial \(Y\) would therefore improve the equilibrium free
energy by
\[
 \frac nd\{p'[H(s)-s(L+\log(1/\mu^m(B)))]-H(\varepsilon)\}
\]
in the large-volume limit. Choose \(\varepsilon\) sufficiently
small **after** \(s\) and \(L\), then choose the finite lattice
spacing. The braces are strictly positive and \(n/d\) has a
positive limit, contradicting the variational identity.

This is a statement about the stationary positive pressure model.
It does not make a particular physical prefix likely against S,
or give a two-sided Gibbs-density constant on arbitrary old
inventories.
