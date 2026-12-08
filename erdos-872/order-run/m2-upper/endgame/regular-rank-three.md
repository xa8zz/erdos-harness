# A single budget for three similar, distinct atom costs

Let \(I\) be any interval of positive normalized costs with
\(K\sup I<1<(K+1)\inf I\) for some integer \(K\ge3\).
Each tagged slot is a distinct squarefree triple with all
three costs in \(I\), with pairwise gaps \(>2h\), and total
in one collar \([t-h,t+h]\). Any donor captures at most
\[
       B_3(K)=\lfloor K/3\rfloor\lfloor(K+1)/3\rfloor
                              \lfloor(K+2)/3\rfloor
\]
of these slots. This is exactly the dedicated integer clone
capacity on each triple: any \(K\) labels fit, no \(K+1\) do,
and the maximum product of three positive multiplicities at
fixed sum is balanced. In particular the ideal clone prices
work simultaneously here. This is a full-dimensional open
region of normalized shape space. It does not include arbitrary
heterogeneous triples, particularly protected/pad-blocked
donors in the [prepared example](prepared-positive-volume.md).

**Proof.** Form the hypergraph of captured triples on the
actual prime names of one donor, whose number \(L\) is at most
\(K\). Its edge count is
\(Q(y)=\sum_{ijk\in H}y_i y_j y_k\) at initial vertex
multiplicities \(y_i=1\). When two positive coordinates
never occur together on an edge of the positive support,
\(Q\) is linear in their two multiplicities there; move their
entire integer total onto the coordinate with larger marginal,
setting the other to zero. This never decreases \(Q\).
These are auxiliary integers in a counting proof, not actual
new prime factors or a claim about their total log cost.

If \(d\ge4\) vertices remain, sort their costs as
\(x_1\le\cdots\le x_d\). Suppose every pair occurs on some
surviving edge. The edge on the two least satisfies
\(t-h\le x_1+x_2+x_d\); the edge on the two largest satisfies
\(x_1+x_{d-1}+x_d\le t+h\). Thus \(x_{d-1}-x_2\le2h\).
These two different vertices cannot lie together in any
permitted triple, a contradiction. Hence another linear
compression is possible. At the end \(Q\) is zero or the
single product of three integer multiplicities of sum \(L\);
it is at most \(B_3(L)\le B_3(K)\), proving the claim.

The same argument, starting with arbitrary nonnegative
masses of sum one, gives \(\sum_{ijk\in H}y_iy_jy_k
\le1/27\), even without the common \(K\)-count cap. With
\(y_i\) proportional to the occupied prime log mass this
gives the unconstrained-real clone inequality; it does not
settle a heterogeneous **integer** budget. In the common
integer chamber the [reciprocal one-clock argument](regular-rank-two-prices.md)
also applies over distant output collars: price exceptions
and light slots fully, and the costlier heavy captures in
one donor are an exponentially small error behind its
cheapest stripe. Pairwise-equality strips inside a compact
three-atom chart have vanishing reciprocal volume.
