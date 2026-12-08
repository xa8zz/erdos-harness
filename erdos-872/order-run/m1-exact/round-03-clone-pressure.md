# The pure-prime clone pressure: rigorous sign at .61 and 5/8

**A model critical exponent, not the integer-game exponent.** For
[one fixed labelled transverse shape](round-03-transverse.md) the
product of cloning factors is a true minimax. Extrapolating that
product to arbitrarily long pure-prime outer paths yields an explicit
pressure with critical exponent
\[
             .61<c_{\rm clone,pure}<.625.
\]
Numerical finite-memory quadrature places it near **.614**. This is
not a fit to the integer game and does not assume the fixed-shape
theorem uniform in rank. The sign at .625 is M2's
[`static-wall-5-8.md`, `e95cdb6`](https://github.com/xa8zz/erdos-harness/blob/e95cdb6/erdos-872/order-run/m2-upper/static-wall-5-8.md);
the opposite sign and the numerical radar are computed here.

## Definition

At each canonical prime-root level, let \(u_j\in(0,1/2)\) be the
remaining fraction of local log budget. The pure-prime tilted step
measure is \(u_j^{-c}du_j/(1-u_j)\). Write
\(\theta(J)=b(J)/(1+b(J))\) for the largest integer Cartesian
product subject to the residual knapsack constraint, as in the fixed-
profile theorem. Classify every global nonempty factor subset by its
first omitted prime. A subset consisting of a full initial prefix
has cloning capacity 1: no member of that prefix can be doubled once
it and the earlier members are present. These yield exactly \(d\)
half factors at depth \(d\). Otherwise the prefix has consumed its
budget, the prime at the first omission is absent, and relative to that
parent the remaining nonempty subset \(J\) uses lower log-sizes
\[
       x_i=u_j\,u_{j+1}\cdots u_{j+i-1}(1-u_{j+i}),
            \qquad 1\le i\le d-j .
\]
There is no further log budget expended by the omitted prime.
Put \(H_j=\prod_{\emptyset\ne J\subseteq[d-j]}\theta(J)\) on these
sizes. The pressure *before* the factor \(1/2\) per level is
\[
 Z_d(c)=\int\prod_{j=1}^d
            u_j^{-c} H_j\,\frac{du_j}{1-u_j},\qquad
 P(c)=\lim_d Z_d(c)^{1/d}.
\]
Appending levels adds coupons to earlier factors, so \(Z_{d+e}\le
Z_d Z_e\) and the limit is the infimum. It is positive: for a tail
subset of rank \(r\), since its total mass is at most \(1/2\),
\(b(J)\ge \prod_i[1+\lfloor(1-\sum_J x)/(r x_i)\rfloor]\), so
\(\log(1+1/b(J))\le(2r)^r\prod_{i\in J}x_i\).
The decreasing list has \(x_i\le 2^{-i}\), whose \(r\)-th elementary
symmetric sum is \(2^{-r(r+1)/2}/\prod_{i\le r}(1-2^{-i})\).
Thus \(-\log H_j\) is bounded by an absolute finite constant
uniformly in the block lengths. Also \(P(c)\) is finite for \(c<1\),
log-convex as the pointwise limit of log-convex normalized moments,
and \(P(c+t)\ge2^t P(c)\). The two strict signs below and continuity
therefore define the unique root \(P(c)=2\).

## Rigorous .61 sign (upper bound on formal pressure, not on length)

Drop every tail coupon except the first singleton, the second singleton
and their pair. This increases the pressure. For an incoming \(u\)
and two later fractions \(v,w\), the two sizes are \(x=u(1-v)\)
and \(y=uv(1-w)\). A step shifts the memory \((v,w)\mapsto(u,v)\).
The last two finite boundary factors differ from padded two-tail
coupons by at most an absolute multiplicative constant, immaterial
in the \(d\)-th root.

Partition \(u,v\) into 256 equal intervals on \([0,1/2]\) and \(w\)
into 16; the latter grid coarsens the former. On each triple box use
the lower endpoints for \(u,v\) where they occur positively and the
upper endpoints in \(1-v,1-w\). The resulting \(x_-,y_-\) upper-bound
all three coupons, since a smaller cost can only increase packing
capacity. Singleton capacity is exactly \(\lfloor1/x_-\rfloor\).
Enumerate feasible integer pairs, or use the continuous AM–GM upper
bound \(1/(4x_-y_-)\) when cheaper; zero costs are safely given
coupon 1. Majorize \(1/(1-u)\) at the upper endpoint. The remaining
cell mass is
\((100/39)(u_{\rm hi}^{39/100}-u_{\rm lo}^{39/100})\).
Integer-power comparisons round the upper endpoint up and the lower
endpoint down at scale \(2^{48}\), then every mass and applied
coupon is rounded upward at scale \(10^{12}\).

`python3 clone_sign.py` prints the exact maximum-row-ratio bound
**\(1,993,880,186/10^9<2\)** for this nonnegative majorant. A floating
power iteration merely proposes the positive integer witness; the
entire final inequality is checked in unsigned 128-bit integers.
Iteration of the matrix inequality proves \(P(.61)<2\).
M2's positive integer minorant for the pure-prime paths at \(5/8\)
prices *all* omitted-tail subsets by the necessary cloning budgets,
and proves \(P(5/8)>2\).

## Numerical radar and its limitations

`clone_pressure.cpp GRID MEMORY` uses
\(u=\tfrac12 z^{8/3}\) quadrature cells with exact
\(\int u^{-c}du\) and midpoint local costs. It computes all subsets
through `MEMORY` later labels, exactly optimizing small integer
products. Very large products are bracketed by a feasible integer
packing and the optimistic continuous AM–GM packing. Examples:

| grid | tail memory | roots using lower/upper within-cell product approximations |
|---:|---:|---:|
| 64 | 1 | .600604 |
| 64 | 2 | .612017–.612018 |
| 24 | 3 | .613460–.613467 |
| 16 | 4 | .614087–.614102 |
| 10 | 5 | .613526–.613545 |
| 8 | 5 | .614531–.614551 |

The narrow ranges here apply *only* to the stated finite discretization,
not to discretization error or the infinite tail. Dropping all deeper
coupons increases the pressure and lowers its root before discretization.
The only rigorous interval claimed for the limiting model is (.61,.625).
Transferring this model to an actual lower strategy would be a
substantial new theorem: it needs growing-rank or block-sewing control,
not merely multiplication of true fixed-shape limits.
