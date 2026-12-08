# All-rank exact integer split-star load theorem

Let \(m\ge2\), with positive real costs \(h,a_1,\ldots,a_m\). Distinct labels \(w,V_i,A_i\) have respective costs \(h,h+a_i,a_i\). Consider the tied split-star supports
\[
E_0=\{V_1,\dots,V_m\},\qquad E_i=\{w,A_i\}\cup(E_0\setminus\{V_i\})\quad(1\le i\le m).
\]
For arbitrary positive integer donor counts \(x\) on \(w\), \(y_i\) on \(V_i\), and \(p_i\) on \(A_i\), and capacity at least their total cost, the sum of integer joint loads is at most 1. Here a support's load is the product of its donor counts divided by the maximum product of positive integer clone counts on that support under capacity. In fact all estimates use augment-only allocations (retaining all original donor counts on the support), so the result transfers to positive Venn groups having these aggregate label costs and minimum counts.

Write \(r_i\) for the load of \(E_i\), \(R=\sum_i a_i p_i\). Choose a minimum-count composite side, relabel it 1, and set \(a=a_1,y=y_1,p=p_1\). Then \(y\le y_i\) for every \(i\).

## 1. Easy region \(R\ge ax\)

On \(E_0\) add \(x\) copies of \(V_1\), financed by omitted donor mass \(hx+R\ge(h+a)x\). Thus \(r_0\le y/(y+x)\). On \(E_i\) exchange the omitted \(y_i\) copies of \(V_i\) for \(y_i\) copies of each of \(w,A_i\), and use the omitted private mass \(R-a_i p_i\) to add \(\lfloor(R-a_i p_i)/a_i\rfloor\) more of \(A_i\). Then
\[
r_i\le \frac{x}{x+y_i}\frac{p_i}{y_i+\lfloor R/a_i\rfloor}
\le \frac{x}{x+y}\frac{a_i p_i}{R},
\]
using \(y_i\ge1\). Summing proves the claim.

## 2. Hard region: convex combination of virtual triads

Assume \(R<ax\), set \(Q=R-ap>0\), and \(K=x-p\in\mathbb{Z}_{\ge1}\). Thus \(Q<aK\). Fix any \(i>1\). In this section write \(b=a_i,z=y_i,q_0=p_i\) and define the *real virtual count* \(q=Q/b\ge q_0\ge1\). In all allocations keep untouched other composite labels at their donor counts (these occur in \(E_0,E_1,E_i\)), and ignore them in product ratios. Put \(A=h+a,B=h+b\).

For the three reduced supports \((V_1,V_i),(w,V_i,A_1),(w,V_1,A_i)\), the omitted masses available to augment their included donor counts are respectively
\[
D=hx+ap+Q,\qquad Ay+Q,\qquad Bz+ap+Q-bq_0.
\]
The last term includes the other omitted private donors besides \(A_1\). We prove the following scaled inequality for each \(i\):
\[
r_0+r_1+\frac q{q_0}r_i\le1.\tag{*}
\]
This is enough: multiply (*) by \(q_0/q=bq_0/Q\) and sum over \(i>1\). Those weights sum to 1, yielding the joint budget. Different virtual triads are allowed different allocations for \(E_0,E_1\), because the true loads there are bounded by each feasible allocation's product ratio independently.

For convenience write \(s_i=(q/q_0)r_i\), \(\lambda=y/(y+p)\), and \(U=p/(p+y)=1-\lambda\). Always \(y\le z\).

### 2a. Virtual count \(q>K\)

The integer triad proof's case 3c extends directly; here are the details, including the only rounding issue.

* On \(E_0\) add \(p\) to \(V_1\) and \(K\) to \(V_i\); cost \(Ap+BK=hx+ap+bK\le D\). Thus \(r_0\le yz/[(y+p)(z+K)]\).
* On \(E_1\) let \(m=\min(y,K)\). Add \(m\) to \(V_i\), \(y-m\) to \(w\), and \(y\) to \(A_1\). Cost \(Ay+bm\le Ay+Q\). Thus \(r_1\le xpz/[(x+y-m)(p+y)(z+m)]\).
* On \(E_i\) choose an integer \(0\le j\le\min(p,z)\). Add \(j\) to \(V_1\), \(z-j\) to \(w\), and enlarge the \(A_i\) clone count to
  \[
  N=\left\lfloor q+z+\frac{a(p-j)}b\right\rfloor\ge q+\frac{q(p-j)}K=\frac{q(x-j)}K.
  \]
  This follows from \(z\ge1\) and \(a/b>q/K\) (because \(Q<aK\)); the allocation is feasible by the displayed omitted mass for \(E_i\). Consequently \(s_i\le xKy/[(x+z-j)(y+j)(x-j)]\).

If \(y\ge K\), choose \(j=0\); then \(r_0+r_1\le\frac{z}{z+K}[\lambda+xp/(p+y)^2]\le z/(z+K)\) since the bracket is \(1-p(y-K)/(p+y)^2\), and \(s_i\le K/(x+z)\le K/(z+K)\).

If \(y<K,z\ge p\), choose \(j=p\); then \(r_0+s_i\le\lambda(z+x)/(z+K)=\lambda(1+p/(z+K))\), while \(r_1\le U z/(z+y)\). Their sum is at most \(1+\frac{py}{p+y}(1/(z+K)-1/(z+y))\le1\).

If \(y<K,z<p\), choose \(j=z\); then \(r_0+r_1\le\lambda z/(z+K)+U z/(z+y)\le z/(z+y)\), and \(s_i\le Ky/[(y+z)(x-z)]\le y/(y+z)\) since \(x-z>K\). Thus (*) holds in all cases \(q>K\).

### 2b. Virtual count \(q\le K\), including fractional counts

Write \(t=\lfloor q\rfloor\ge1\), \(f=q-t\in[0,1)\), and
\[
c=h/b>0,\qquad d=\left\lfloor\frac{hK+Q}{h+b}\right\rfloor\ge t,\qquad k=\lfloor f/c\rfloor.
\]
On \(E_0\) add \(p\) to \(V_1\) and \(d\) to \(V_i\), cost at most \(Ap+hK+Q=D\). On \(E_1\), with \(m=\min(y,t)\), add \(m\) to \(V_i\), \(y-m\) to \(w\), and \(y\) to \(A_1\), cost \(Ay+bm\le Ay+Q\). Thus
\[
r_0\le\lambda\frac z{z+d},\qquad r_1\le U\frac z{z+m}.
\]
The latter bound drops the beneficial common \(w\) growth.

If \(z<p\), on \(E_i\) add \(z\) to \(V_1\) and enlarge \(A_i\) to \(N=\lfloor q+z+a(p-z)/b\rfloor\ge t+z\ge q\), without changing \(w\). Feasible under its omitted mass, this gives \(s_i\le[y/(y+z)]q/N\).

* If \(y\le t\), then \(r_0+r_1\le z/(z+y)\), \(s_i\le y/(y+z)\).
* If \(y>t\), then \(r_0+r_1\le z/(z+t)\); also \(s_i\le t/(z+t)\) because \(yq\le t(y+z)\), equivalent to \(yf\le tz\) (true since \(f<1\le t\) and \(y\le z\)).

It remains \(z\ge p\). On \(E_i\) add \(p\) to \(V_1\), \(z-p+k\) to \(w\), and enlarge \(A_i\) to \(t+z\). The added cost equals
\[
Ap+h(z-p+k)+b(t+z-q_0)\le Bz+ap+b(t+f-q_0)=Bz+ap+Q-bq_0,
\]
using \(hk\le bf\). Therefore
\[
s_i\le \lambda\frac q{z+t}\frac{x}{x+z-p+k}.\tag{1}
\]

If \(y\le t\), drop the common growth factor in (1): \(r_0+s_i\le\lambda(1+f/(z+t))\) and \(r_1\le U z/(z+y)\). The total is at most 1 since \(p/(z+y)\ge f/(z+t)\) (\(p\ge1\), \(f<1\), \(y\le t\)).

For the remaining \(y>t,z\ge p\), put \(\ell=d-t\ge0\) and \(g=z\ell/(z+t+\ell)\), so
\[
r_0+r_1\le\frac z{z+t}-\frac{\lambda g}{z+t}.
\]
Together with (1) this proves (*) provided
\[
\frac{\lambda q x}{x+z-p+k}\le t+\lambda g.
\]
Set \(\delta=\lambda q/(t+\lambda g)-1\). If \(\delta\le0\) the inequality holds immediately. Otherwise it suffices to prove
\[
x\delta\le z-p+k.\tag{2}
\]
We handle three possible ranges of \(\ell\).

**Case \(\ell=0\).** Here \(\delta=\eta=(yf-pt)/(t(y+p))>0\); in particular \(f>0\), \(L=K-t\ge1\), and \(y>p\). From \(d=t\) we have \(c(L-1)<1-f\); hence for \(n=L-1\ge0\),
\[
k\ge\left\lfloor\frac{fn}{1-f}\right\rfloor.
\]
Since \(\eta\le(y-p)/(y+p)\) and \(p+t+1\le p+y\), the margin \(M=y-p-(p+t+1)\eta\) is nonnegative. If \(f\ge1/2\), then \(k\ge n\ge n\eta\). If \(f<1/2\), then \(\eta\le(y/2-p)/(y+p)\), so \(M\ge y/2\ge1\), and \(k\ge n\eta-1\) (since \(f/(1-f)\ge f/t\ge\eta\)). In either subcase, using \(x=p+t+1+n\),
\[
x\eta=y-p-M+n\eta\le y-p+k\le z-p+k.
\]
This proves (2).

**Case \(\ell=1\).** Then \(g=z/(z+t+1)\ge1/2\) because \(z\ge y\ge t+1\). Positive \(\delta\) implies \(y(f-g)>pt\), hence \(f>1/2\) and \(y>2pt\ge2t\); in particular \(y\ge t+2\). Also \(L=K-t\ge2\) (otherwise the weighted average defining \(d\) would be strictly below \(t+1\)). Since \(d=t+1\), we have \(c(L-2)<2-f\), and for \(n=L-2\ge0\),
\[
k\ge\left\lfloor\frac{fn}{2-f}\right\rfloor.
\]
As \(\delta>0\),
\[
\delta=\frac{\lambda(q-g)-t}{t+\lambda g}\le\frac{y(f-g)-pt}{t(y+p)}\le\frac{y/2-p}{y+p},\qquad \delta\le f-1/2\le f/(2-f).
\]
Consequently \(M=y-p-(p+t+2)\delta\ge y/2\ge1\), using \(y\ge t+2\). Since \(k\ge n\delta-1\) and \(x=p+t+2+n\), again \(x\delta=y-p-M+n\delta\le y-p+k\le z-p+k\). This proves (2).

**Case \(\ell\ge2\).** This cannot have \(\delta>0\). Indeed \(g\ge2z/(z+t+2)\). If \(z\ge t+2\), this is at least 1 and exceeds \(f\). Otherwise \(z=y=t+1\), so \(f-g\le1/(2t+3)\le pt/y\). In both cases \(\lambda(q-g)\le t\), hence \(\delta\le0\).

We have proved (*) in every case. Averaging gives the all-rank split-star theorem.

## Verification

`split_certificate.py` constructs all displayed augment-only allocations and checks their exact rational feasibility and scaled load inequalities before averaging. Finite tests supplement, not replace, the algebraic proof.
