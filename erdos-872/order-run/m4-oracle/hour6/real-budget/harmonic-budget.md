# All-rank homogeneous and fixed-rank clamped real budgets

Let \(\mathcal H\) be a finite family of nonempty distinct supports, all
having the same sum of positive label costs \(a_i\), and assume the
costs within each individual support are linearly independent over
\(\mathbb Q\). These hypotheses include the generic liftable tied
families. No pair-cover assumption is required.

**All-rank homogeneous theorem.** For arbitrary positive coefficients
\(c_E\),
\[
\max_{\substack{x_i\ge0\\ \sum x_i=1}}
\sum_E c_E\prod_{i\in E}x_i
=\max_E \frac{c_E}{|E|^{|E|}}.
\]
In particular, \(c_E=|E|^{|E|}\) gives simultaneous unit load **even
across different ranks**.

**Proof.** Choose a maximizer \(x\) with the smallest support, and
restrict to its positive coordinates and the edges wholly supported
there. At least one edge remains. Represent the finite-dimensional
rational span of these \(a_i\)'s in a rational basis, extend scalars to
\(\mathbb R\), and quotient by the line of the common sum \(t\). Call
the images \(v_i\in\mathbb R^d\); take their linear span as ambient
space. Every edge has \(\sum_{i\in E}v_i=0\), and \(r=|E|\le d+1\)
because the unprojected costs of that edge are independent. This use
of formal rational coordinates matters.

Write \(P(x)=\sum c_E x^E\). At the positive maximizer all first partial
derivatives are equal to the same \(\lambda=\sum_E |E|c_E x^E>0\).
Hence
\[
\lambda\sum_i x_i v_i=\sum_i x_iP_i v_i
=\sum_E c_E x^E\sum_{i\in E}v_i=0.
\]
The point is interior relative to the probability polytope
\(K=\{y\ge0:\sum y_i=1,\ \sum y_iv_i=0\}\). Every edge's uniform
probability vector is also in \(K\).

At a positive point \(y\in K\), let
\(\Sigma=\sum_i y_iv_iv_i^\top\),
\(h_i=v_i^\top\Sigma^{-1}v_i\),
\(w=\Sigma^{-1}\sum_i y_ih_iv_i\), and put
\[
D_{ij}=y_i\delta_{ij}-y_i y_j(1+v_i^\top\Sigma^{-1}v_j),\qquad
b_i=y_i(d-h_i+v_i^\top w).
\]
If \(d=0\) all edges are singletons and the theorem is immediate.
Otherwise \(\Sigma\) is invertible. Both \(b\) and the range of \(D\)
are tangent to \(K\): use \(\sum y_i h_i=d\) and \(\sum y_i v_i=0\).
Moreover \(D\) is strictly positive definite on its tangent space:
it is the diagonal \(\sqrt y\) sandwich of the orthogonal projection
*off* the vectors \((\sqrt{y_i})_i\) and the \(d\) columns
\((\sqrt{y_i}v_{i,k})_i\). Its kernel is exactly the constraint normals.

Use the tangent second-order operator
\(\mathcal Lf=\sum D_{ij}f_{ij}+\sum b_i f_i\). On a monomial of an
edge of rank \(r\), squarefreeness and its zero vector sum give
\[
\frac{\mathcal L y^E}{y^E}
=-r(r-1)+\sum_{i\in E}h_i+\sum_{i\in E}(d-h_i+v_i^\top w)
=r(d+1-r)\ge0.
\]
Thus \(P\) is subharmonic for a locally elliptic tangent operator. On
a positive-dimensional \(K\), an interior maximum forces \(P\) to be
constant on \(K\). One needs no analytic theorem here: if nonconstant
on the affine hull, take the first nonconstant homogeneous Taylor term
\(H_k\) at this maximum. It has degree \(k\ge2\), is nonpositive and not
identically zero. In the limit along rays, \(\mathcal LP\ge0\) implies
\(D(x):\nabla^2 H_k\ge0\); the first-order term is higher order.
An invertible tangent change makes this \(\Delta H_k\ge0\).
In tangent dimension \(s\ge1\), its spherical average equals
\(k(k+s-2)\) times the strictly negative spherical average of \(H_k\)
(polar Laplacian; for \(s=1\) the formula is immediate). Contradiction.

If \(K\) has positive dimension, its boundary therefore supplies another
global maximizer with a smaller support, contrary to the choice of \(x\).
So \(K\) is a point. It is the uniform vector on any active edge because
every such vector belongs to \(K\). This proves the upper bound. Conversely
the uniform vector of an edge attains its displayed individual value;
positive tied costs forbid proper containments of edges.

**Clamped real theorem for every fixed-rank class.** Given donor
counts \(k_i\ge1\), budget \(C\ge\sum_i k_i a_i\), and
\[
b_E^\mathbb R(C)=\max_{n_i\ge1,\ \sum_E n_i a_i\le C}\prod_{i\in E}n_i,
\]
the *same-rank* class of tied generic edges satisfies
\(\sum_E\prod_E k_i/b_E^\mathbb R(C)\le1\). Indeed take \(C\) equal to
the actual donor sum without loss, \(x_i=k_i a_i/C\), and \(r\) the common
rank. Choose \(\tau>0\) so \(\sum_i\min(1,x_i/\tau)=r\) (if the donor
has just \(r\) represented labels, take \(\tau=\min_i x_i\)). Then
\[
\sum_{i\in E}\max(x_i,\tau)
\le r\tau+\sum_i(x_i-\tau)_+=1 .
\]
So the feasible real candidate \(n_i=C\max(x_i,\tau)/a_i\) is even
augment-only, \(n_i\ge k_i\). Set \(y_i=\min(1,x_i/\tau)/r\); the
load is bounded by \(\sum_E r^r\prod_E y_i\le1\), by the theorem.
This is a real allocation, not an integer rounding assertion. Different
ranks have different \(\tau\); this argument alone does not prove the
mixed-rank *clamped* real budget.

**Hamming counterexample in the real model.** For one-copy unperturbed
costs \(1,w+1\) in each of \(r\) pairs, \(C=r(w+2)\). Equal real log mass
\(C/r=w+2\) is feasible, so no clamp even binds. For exactly \(\ell\)
light choices, the entire real load is
\[
\binom r\ell\frac{(w+1)^{r-\ell}}{(w+2)^r}
=\Pr\{\operatorname{Bin}(r,1/(w+2))=\ell\}.
\]
As \(w/r\to\lambda>0\) with fixed \(\ell\), this tends to
\(e^{-1/\lambda}\lambda^{-\ell}/\ell!\), maximized at
\(1/\lambda=\ell\), asymptotically \(1/\sqrt{2\pi\ell}\). In particular
the unbounded integer load is genuinely a rounding effect. Small
internally generic perturbations leave the real inequalities valid;
indeed arbitrary label costs and donor counts on such a fixed-rank
generic tied family obey the clamped theorem.
