# A positive density of clock indices carries a bounded far-mask tail

This is a statement about integrated **positive** unrestricted
finite-clock portfolios, not a physical guarantee in a thinned
or signed child.

Write \(Z_n\) for the ideal **after-half** full word integral at
the critical clone crossing. Thus \(Z_0=1,\ Z_n\ge1\): deleting
cross coupons is submultiplicative and the limiting rate is one.
The following also allows a nonnegative added log reward of at
most \(\epsilon\) per prepended head, whenever the reward on
the unchanged suffix depends only on its own word and remaining
clock. Then \(Z_n\ge1\) still, and \(Z_{n+1}\le AZ_n\) for a
fixed \(A\), by the finite raw root mass and the reward cap.
A reward requiring an additional head *before* a suffix position
must be separately charged at that one adjoining boundary;
prefix consistency is a hypothesis here.

Fix \(\delta>0\). Call \(n\) a record if \(e^{\delta n}Z_n\)
is a running maximum over \(0,\ldots,n\). It satisfies
\[
                   Z_{n-j}/Z_n\le e^{\delta j},\quad 0\le j\le n .
\]
The records have positive lower density: the running log maximum
is at least \(\delta n\), while a single new record increases
it by at most \(\delta+\log A\). No uniform Gibbs comparison
over arbitrary lengths is being assumed.

For a tail root \(h\) with rank \(r\), ordered costs
\(a_1\ge\cdots\ge a_r\), residual \(u\), put
\[
       J(h)=3^r u,\qquad H(h)=\sum_{i=1}^r2^{i-1}a_i .
\]
At \(\lambda=2/5\), M3's [all-rank drift estimate](https://github.com/xa8zz/erdos-harness/blob/977652c/erdos-872/order-run/m3-lower/round-08-unrestricted.md)
gives \(I=\tfrac12\int J^\lambda\Theta\,d\nu_c
\le1.935384351341/2<1\), where \(\Theta\) contains the true
integer prices of the head's own proper masks, without its half.
We also have \(K=\tfrac12\int H^\lambda\Theta\,d\nu_c<\infty\).
Indeed the failed crossings give \(a_i\le
2^{r-i-1}(a_r+u)\) for \(i<r\) and \(u<a_r\), whence
\(H\le r2^r a_r\ll3^r a_r\). To integrate \(a_r^\lambda\),
fix all earlier atoms, with remaining budget \(w\) before the
final crossing. Its last residual varies in an upper interval
of \((0,w/2)\), with density proportional to \(u^{-c}/(w-u)\).
The earlier failed crossings are already fixed. As \(u\) increases,
the last atom decreases, so all real integer clone capacities on
proper masks containing it are nondecreasing; hence \(\Theta\)
is nondecreasing. A fixed fraction of the indicated
\(\Theta\)-weighted mass has \(u\ge w/4\): truncate the lower end
of the interval and compare the two quarters using \(c<1\) and
the factor \(1/(w-u)\). There \(a_r^\lambda\le4^\lambda
u^\lambda\); bounding the entire integral by a constant times
its upper quarter proves \(K\ll I\), uniformly in rank.

At a record \(n\), let \(\mathbb P_n\) denote the normalized
finite positive word. Dropping cross costs, splitting after the
first \(j+1\) heads, and retaining their own \(\Theta\)'s gives
\[
 \mathbb E_n\left[\left(H(h_{j+1})\prod_{i\le j}J(h_i)\right)^\lambda\right]
 \le K e^{(\delta+\epsilon)(j+1)} I^j.
\]
Choose \(\epsilon,\delta\) with \(I e^{\delta+\epsilon}<1\).
Concavity of the \(\lambda\)-power bounds the \(\lambda\)-moment
of the sum of these forward quantities by a constant independent
of \(n\). Markov's inequality leaves, for example, half the
integrated positive mass on tails with bounded sum.

In particular, if the flattened absolute atom list is \(Y\)
in units of its entering capacity, then
\[
 \sum_{\varnothing\ne S\subseteq Y}\min S
 \le\sum_{j=0}^{n-1} H(h_{j+1})
                   \prod_{i\le j}(2^{r_i}u_i)
 \le\sum_{j=0}^{n-1} H(h_{j+1})\prod_{i\le j}J(h_i).
\]
Charge each subset to its last selected atom. Thus a fixed
positive portion of the genuine Gibbs suffix mass has bounded
total single-smallest-pivot bill at these times; after entering
at capacity \(V\) the corresponding absolute bill is \(O(V)\).
This retains all possible foreign ranks. To use it physically
one must still show that the pertinent prior row losses can be
bounded **conditional on the ready marked products**, rather than
discarding an \(O(V)\) fraction of a much smaller joint reservoir.
