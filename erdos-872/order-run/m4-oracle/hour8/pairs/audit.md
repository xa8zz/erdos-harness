# Exact integer pairs coexist with the higher smooth budget

**PASS `4f339704c3fa`.** In a tied family of distinct label costs
with rational independence on each support, all exact integer
pair offers coexist with every higher homogeneous smooth offer,
singleton floors, and the earlier higher-rank pair-lock upgrade.
This does not certify a new numerical short-game exponent.

**Nonlinear maximum.** At a mixed maximum some active edge has
size at least three, giving quotient dimension \(d\ge2\). For
\(p=4x_i x_j\), both weighted first derivatives of \(f(p)\)
are \(p f'(p)\). Since \(v_i+v_j=0\), the maximum is still on
the centered probability slice. The projection term drops out
of the squared diffusion gradient:
\[
 \Gamma(p)=p^2(1/x_i+1/x_j)-(2p)^2=4p(X-p),\quad X=x_i+x_j.
\]
Together with \(\mathcal Lp=2(d-1)p\) this gives
\(\mathcal Lf=2p f'[d-1-3(X-p)/(2(1-p))]>0\) when
\(X<2/3+p/3\). All ordinary active monomials have nonnegative
generator, contradicting a maximum. The nondifferentiable second
derivative at \(p=1\) never appears here. Pure disjoint pairs
are covered directly: at \(X\ge Y,\ X+Y\le1\),
\(X(1-X^2)\ge Y(1-Y^2)\) by factoring the difference. Replacing
the two base powers by \(3/4\) only enlarges their ratio.

**The exceptional slice.** If \(X\ge2/3+p/3\), put \(D=1-X\).
Disjoint supports cost at most \(7D^2/4\) by induction after
renormalization. Any other edge contains exactly one endpoint;
its replacement is centered in the *same* quotient by both pair
costs. Eliminating the omitted cost in a putative extra relation
leaves an internal relation on the original edge, so these are
distinct centered circuits of rank size-minus-one. Their joint
load is at most \(27D^2/4\), by the previously audited ordinary
elliptic theorem and \(D\le1/3\). Hence the rest is bounded by
\((17/2)D^2\le(3D)^{7/4}\le (1-p)^{7/4}\); the first comparison
at its worst \(D=1/3\) reduces to \(17/2\le9\).

**Integer comparison.** On \(X\le1-t\) the concavity bound for
\((1-p)^{3/4}\) yields \(f(p)\ge p(7-3p)/4\). The nearest
balanced heavy count gives \(4hbN\ge(1-b)^2-h^2\ge1-t\).
The two small-parameter polynomial bounds hold with their
endpoints. In the residual polygon all feasible counts have
sum at most ten. With \(M=\max(i-1)(j-1)\) constant per
open cell, \(zM\le(1-t)^2\le1\) and \(zN(7-3zM)\) increases
on its feasible range. The product \(z=4hb\) has its minimum at
a cell vertex by concavity of its logarithm. At an intersection,
decreasing both costs makes every formerly feasible count
strictly feasible; no strictly infeasible vector can join in a
sufficiently small neighborhood. The closed analytic cases
handle the bottom boundaries. A small second perturbation is
allowed at \(h=b\) after clearing the count equalities.

If \(X>1-t\), there is no disjoint alternative; every other
row replaces one endpoint. With omitted cost \(a\), multiplicity
\(k\), and \(u=D/a\ge1\), the quotient AM–GM bound leaves
\((u/(u+k))^2\). Adding \(\lfloor u\rfloor\) copies to the actual
pair bounds its load by \(k/(k+\lfloor u\rfloor)\).
\(u^2\le\lfloor u\rfloor(2u+k)\) follows already from
\(\lfloor u\rfloor\ge u/2\). Singleton removal grants the usual
floor slack: the smaller count in a pair optimizer on remaining
capacity is at most \(q-k\), so adding \(k\) copies of both
endpoints improves its product by at least \(q/(q-k)\).
Any original higher pair-lock excludes residual pairs, so the
upgrades do not collide.

**Independent arrangement.** The supplied exact clipper reproduced
65 full-dimensional cells, all tested. `vertex_proof.py` instead
intersects **every pair of rational boundary lines**, sorts tangent
rays at each feasible intersection, enumerates its incident open
cones, computes their exact feasible count signatures, and minimizes
over their adjoining vertices. It found 59 vertices, 220 incident
cones, 65 distinct interiors, and minimum \(2608/625>4\).
