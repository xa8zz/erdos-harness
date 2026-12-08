# All exact integer pairs coexist with all higher smooth offers

Normalize the donor capacity to one. Labels are distinct positive costs; eligible
supports are tied at cost \(t\) and internally rationally independent. A label
with \(k_i\) copies contributes donor mass \(x_i=k_i a_i\). Give **every pair**
\(\{h,b\}\) price \(1/N\), where \(N=\max\{kl:kh+lb\le1,\ k,l\ge1\text{
 integers}\}\); give every support of size \(r\ge3\) price \(r^r\prod a_i\).
The joint donor load is at most one. Exact singletons may also be included.

## 1. A nonlinear homogeneous inequality

For arbitrary nonnegative masses \(x_i\) summing to at most one, set
\[
 f(p)=1-(1-p)^{7/4},\qquad
 P(x)=\sum_{\{i,j\}\text{ pair}}f(4x_ix_j)
       +\sum_{|E|\ge3}|E|^{|E|}x^E .
\]
Then \(P(x)\le1\) (for the family with no singleton). All pairs are
disjoint, since one endpoint determines the cost of the other. If there
are only pairs, put \(G(X)=f(X^2)\). This is superadditive for
\(X+Y\le1\): for \(X\ge Y\), \(G'(X)\ge G'(Y)\), because
\(X(1-X^2)\ge Y(1-Y^2)\) (subtract and factor), and replacing exponent
one on the smaller base \(1-X^2\) and the larger base \(1-Y^2\) by
\(3/4\) only helps the ratio. Holding \(X+Y\) fixed and moving mass
to the larger argument proves superadditivity. Thus
\(\sum f(4x_ix_j)\le G(1)=1\).

Induct on the number of pairs, with the ordinary homogeneous theorem
as base. Consider a pair with \(X=x_i+x_j,\ p=4x_ix_j,\ D=1-X\).
If \(X\ge 2/3+p/3\), then \(D\le(1-p)/3\le1/3\).
For \(D=0\) only the pair can contribute. Otherwise all supports
disjoint from the pair together contribute at most
\(\tfrac74 D^2\), by induction at normalized outside mass: smooth
terms scale by \(D^r\le D^2\), and
\(f(D^2u)\le\tfrac74 D^2u\le\tfrac74 D^2 f(u)\).

Every other support uses exactly one endpoint, since it cannot
contain the pair. Delete its endpoint and quotient the formal
rational cost space by the span of both pair costs. All the
replacement sets are distinct centered circuits in this same
quotient. Indeed the replacement cost sum is the omitted endpoint
cost, which identifies the omitted endpoint; lift any hypothetical
extra relation to a relation modulo the two endpoint costs, use
the replacement sum to eliminate the omitted cost, and apply
independence on the original support. The ordinary homogeneous
theorem on the quotient bounds the total of these endpoint-using
supports by
\[
 \max_{r\ge3}\frac{r^r}{(r-1)^{r-1}}D^{r-1}
 \le \frac{27}4D^2.
\]
Here the retained mass is at most one, and for \(r\ge4\) the
coefficient is at most \(3r\), with
\(3r(1/3)^{r-3}\le4\). Combining the two parts,
\[
 P-f(p)\le\tfrac{17}2D^2\le(3D)^{7/4}
 \le(1-p)^{7/4}.
\]
This handles every exceptional large pair.

Otherwise take a hypothetical global maximum \(P>1\) and restrict
to its positive face. Some pair and some edge of size at least
three must survive by the homogeneous and pure-pair results.
Write \(v_i\) for the formal costs modulo the common sum and
\(d=\dim\operatorname{span}(v_i)\ge2\). At the positive maximum,
the partial derivatives of \(P\) are a common positive \(\lambda\).
Since every edge is centered, \(\sum x_iP_i v_i=0\), also for the
nonlinear pair terms: both endpoints have the same weighted
derivative \(p f'(p)\). Hence \(\sum x_i v_i=0\) and the maximum
lies in the relative interior of the centered simplex slice.

Use the tangent elliptic operator \(\mathcal L\) from the harmonic
budget proof. Its diffusion matrix is
\(D_{ij}=x_i\delta_{ij}-x_ix_j(1+v_i^T\Sigma^{-1}v_j)\),
where \(\Sigma=\sum_i x_i v_i v_i^T\). For an ordinary centered
squarefree monomial of size \(r\), \(\mathcal L x^E/x^E=r(d+1-r)\ge0\).
In particular \(\mathcal Lp=2(d-1)p\) for a pair. Since
\(v_i+v_j=0\), the squared diffusion norm of its gradient is
\(4p(X-p)\). The chain rule gives
\[
 \mathcal L f(p)=2p f'(p)
   \left[d-1-\frac{3(X-p)}{2(1-p)}\right]>0
\]
at this maximum, because every surviving pair satisfies
\(X<2/3+p/3\). Thus \(\mathcal LP>0\), contradicting the tangent
second-derivative condition \(\mathcal LP\le0\). This proves the
nonlinear inequality.

## 2. Integer rounding where a disjoint tied support could fit

Write \(h\ge b>0,\ t=h+b\le1/2\). For all positive integers \(k,l\)
with \(X=kh+lb\le1-t\), put \(p=4hbkl\). We claim \(kl/N\le f(p)\).
Since \(f(p)\ge p(7-3p)/4\) by concavity of \((1-p)^{3/4}\), it
suffices that
\[
 (4hbN)(7-3p)\ \ge\ 4. \tag{*}
\]
Take \(j\) nearest to \((1-b)/(2h)\) and fill the remaining
capacity with \(b\) copies. This yields
\[
 4hbN\ge(1-b)^2-h^2=1-t^2-2b(1-t)\ge1-t.
\]
To verify: \(u=jh\) is within \(h/2\) of \((1-b)/2\);
\(j,\lfloor(1-u)/b\rfloor\ge1\) because \(h+b\le1/2\); and
\(4ub\lfloor(1-u)/b\rfloor\ge4u(1-b-u)\).

Put \(s=1-t\), so \(p\le s^2\). If \(t\le6/25\), use
\(s(7-3s^2)-4=(1-s)(3s^2+3s-4)\ge0\). If \(t\ge6/25\)
and \(b\le1/10\), use \(4hbN\ge(9/5)s-s^2\). The polynomial
\(((9/5)s-s^2)(7-3s^2)\) is concave on \([1/2,19/25]\)
(its second derivative is \(36s^2-(162/5)s-14<0\))
and is at least four at both endpoints.

The remaining compact polygon has \(h\ge b\ge1/10\) and
\(6/25\le h+b\le1/2\). All feasible positive counts \((i,j)\)
have \(i+j\le10\). The attached exact-rational checker splits this
polygon by all lines \(ih+jb=1\). On the interior of each cell,
\(N=\max ij\) over feasible counts and
\(M=\max(i-1)(j-1)\) over the same list. The latter is the maximum
\(kl\) with \(kh+lb\le1-t\). Set \(z=4hb\); checking
\(zN(7-3zM)\ge4\) at the minimum \(z\) suffices: its derivative in
\(z\) is \(N(7-6zM)>0\), and the minimum of \(hb\) lies at a vertex
by concavity of \(\log h+\log b\). The 65 full-dimensional cells
all pass. Boundaries are included by decreasing both costs
slightly (every feasible count stays feasible, and no strictly
infeasible count joins in a sufficiently small neighborhood), or
by the analytic cases on their closed boundaries. The proof needs
no floating-point scan and no generic perturbation of the
arithmetic: it is an inequality for all positive costs in the
polygon. Genericity enters only in the nonlinear budget above.

## 3. A pair too large for a disjoint support, and singletons

If a class has \(X>1-t\), including every supported pair when
\(t>1/2\), let \(D=1-X<t\). It is the only pair class and all
other supports replace exactly one of its endpoints by outside
labels. Use the same quotient budget on those replacement
sets. For a replacement of price \(a\) whose donor count is \(k\),
its coefficient in the outside quotient budget is at most
\((D/(D+ka))^2\): with retained endpoint mass \(A\),
\(r^r A(D+ka)^{r-1}/(r-1)^{r-1}\le1\) by AM–GM. Pick the
replacement type giving the largest bound. Its \(u=D/a\) is
at least one. The exact pair load is at most
\(k/(k+\lfloor u\rfloor)\), by using the full outside budget
to add that many copies of \(a\). The two loads sum to at most
one, since \(u^2\le\lfloor u\rfloor(2u+k)\).
If no other support occurs, the exact pair budget is immediate.
If no pair class has \(X>1-t\), Section 2 and the nonlinear
theorem give the simultaneous budget directly.

For an exact singleton of cost \(t\) with \(k\) copies, put
\(q=\lfloor1/t\rfloor\) and \(D=1-kt\). If \(k=q\), no
other support fits. Otherwise remove its copies and reapply the
proved pair-plus-smooth budget at capacity \(D\). In a pair
optimum for capacity \(D\), the smaller count is at most
\(\lfloor D/t\rfloor=q-k\). Adding \(k\) copies of both
endpoints under capacity one grows the product by at least
\(q/(q-k)\). Thus the original exact pair offer is at most
\(1-k/q\) times its capacity-\(D\) offer. The smooth offer
ratio is \(D^r\le D^2\le1-k/q\), since
\(D<1-k/(q+1)\) and \(k\le q-1\). This leaves exactly
the needed singleton slack.

Compulsory locks can be removed first. If a higher-rank
pair-locked signature is present, its competitors all have
strictly larger rank by the existing quotient-pair-locks
argument; hence no pair bonus interacts with its existing upgrade.
