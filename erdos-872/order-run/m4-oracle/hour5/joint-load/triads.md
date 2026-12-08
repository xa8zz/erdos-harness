# Exact integer unit-load theorem for every triad of tied internally independent supports

## Statement and reduction

Let positive label costs be \(v_i\), positive integer donor multiplicities \(k_i\), and donor capacity \(C\ge\sum_i k_i v_i\). For each distinct support \(E\), let
\[
b_E(C)=\max\left\{\prod_{i\in E} n_i: n_i\in\mathbb{Z}_{\ge1},\ \sum_{i\in E}n_i v_i\le C\right\}.
\]
If three distinct supports \(E_1,E_2,E_3\) have equal sums of their label costs, and each is internally rationally independent, then
\[
\sum_{j=1}^3 \frac{\prod_{i\in E_j} k_i}{b_{E_j}(C)}\le1.
\]
In fact the proof uses only cancellativity (no third support contains the symmetric difference of two others). Every clone allocation constructed below is **augment-only**: it keeps all the donor counts on the support, redistributing only omitted donor mass. Ignore labels outside the union and any capacity slack. Write \(C_0\) for the common intersection (these labels can be kept at their donor counts throughout), \(A_i\) for the labels belonging only to \(E_i\), and \(B_i\) for those belonging to the other two supports but not \(E_i\). Thus \(E_i=C_0\cup A_i\cup B_j\cup B_k\), where \(\{i,j,k\}=\{1,2,3\}\). Set \(a_i=v(A_i)=\sum_{l\in A_i}v_l\), \(b_i=v(B_i)\). Tied sums imply \(a_i-b_i=\delta\) common to all three indices.

## 1. Nonnegative difference: exact transversal decomposition

If \(\delta\ge0\), decompose label costs as a nonnegative sum of atom weights: each atom is associated to a transversal of the three supports, i.e. meets each exactly once. Use singleton common labels; use pairs comprising one label of \(B_i\) and one of \(A_i\), matching all of \(B_i\)'s cost into \(A_i\) by fractional transportation; and distribute the residual private mass \(\delta\) in each \(A_i\) across triples of labels, one from each private group (for example their normalized product distribution times \(\delta\)). Each label's original cost is precisely the sum of positive weights of the atoms associated to transversals containing it. Equivalently, each label denotes a subset of the atom universe, and each tied support is a set partition of that universe.

For any family of such atom partitions, define \(d_x=\sum_{i:\,x\in i}k_i\) (writing \(x\in i\) for membership of atom \(x\) in label \(i\)). Allocate \(n_i=\min_{x\in i}d_x\). On every partition \(E\), this is feasible: \(\sum_{i\in E} v_i n_i\le\sum_x w_x d_x=\sum_i v_i k_i\), and \(n_i\ge k_i\). Process the first uncovered atom in ascending order of \(d_x\) (fixed ties); choose its incident label \(i\) with probability \(k_i/d_x\); reject if it overlaps any earlier chosen label, otherwise mark its atoms covered. A specified partition \(E\) is the outcome with probability exactly \(\prod_{i\in E}k_i/n_i\), since each of its blocks is chosen at its earliest atom. Distinct outcomes disjointly sum to at most 1. Each load is bounded by its outcome probability. This proves the claimed region.

## 2. Negative difference with three nonempty private groups

If \(\delta=-h<0\), all \(B_i\) are nonempty and \(b_i=a_i+h\). If two private groups \(A_i,A_j\) were empty, the nonempty groups \(B_i,B_j\) would constitute the symmetric difference of \(E_i,E_j\), lying inside the third support, a nonzero rational relation there. Hence at most one private group is empty.

Suppose all three private groups are nonempty. Let donor masses \(R_i=\sum_{l\in A_i}k_l v_l\), \(P_i=\sum_{l\in B_i}k_l v_l\), and \(R=\sum_i R_i\). For support \(E_i\), pick any \(l\in A_i\). Retain all its donor counts and use the omitted mass \(R-R_i+P_i\) to increase the count on \(l\) by \(\lfloor(R-R_i+P_i)/v_l\rfloor\). Since \(P_i\ge b_i=a_i+h\ge v_l\), this increment is at least \((R-R_i)/v_l\). The load is therefore at most
\[
\frac{k_l v_l}{k_l v_l+R-R_i}\le\frac{R_i}{R}.
\]
Summing proves this region.

## 3. Exactly one empty private group: five-aggregate reduction

Without loss \(A_1=\varnothing\). Let \(a=a_2>0,b=a_3>0\). The costs of \((B_1,B_2,B_3,A_2,A_3)\) are
\[
(h,A,B,a,b),\qquad A=h+a,\quad B=h+b.
\]
Their minimum coordinate donor multiplicities are respectively \((x,y,z,p,q)\), all positive integers. The three aggregate supports are \((y,z),(x,z,p),(x,y,q)\), where these symbols denote counts on the corresponding labels. Ignore common labels as above. Put \(R=ap+bq\) and \(D=h x+R\).

It suffices to exhibit augment-only allocations on these five aggregate labels with budget \(hx+Ay+Bz+ap+bq\). Indeed keep every actual donor count on the original support, and in each Venn group whose aggregate minimum count is augmented, apply that increment to a coordinate attaining its minimum. Its actual added cost is no larger than the aggregate increment cost. Actual omitted donor mass is at least the sum of the omitted group's aggregate costs times their minima. The aggregate load bound is exactly the bound obtained in the full instance: unchanged other coordinates cancel from its product ratio. Write \(r_1,r_2,r_3\) for the true loads bounded in this way. Swap indices 2 and 3 if necessary to assume \(y\le z\).

### 3a. If \(R\ge a x\)

On support 1, add \(x\) copies of \(y\), spending \(Ax\le D\). On support 2, the omitted \(Ay\) packet finances \(y\) copies of both \(x,p\), while the omitted \(bq\) adds \(\lfloor bq/a\rfloor\) further copies of \(p\). Symmetrically for support 3. Thus
\[
r_1\le\frac{y}{x+y},\quad r_2\le\frac{x}{x+y}\frac{p}{p+y+\lfloor bq/a\rfloor},\quad r_3\le\frac{x}{x+z}\frac{q}{q+z+\lfloor ap/b\rfloor}.
\]
The two private fractions sum to at most 1: \((y+\lfloor bq/a\rfloor)(z+\lfloor ap/b\rfloor)\ge(bq/a)(ap/b)=pq\), using \(y,z\ge1\); cross multiply. Since \(y\le z\), the sum of all three displayed bounds is at most 1.

### 3b. If \(x\ge p+q\)

On support 1 add \(p\) copies of \(y\) and \(q\) copies of \(z\); these cost \(Ap+Bq\le D\). Consequently
\[
r_1\le\frac{y}{y+p}\frac{z}{z+q}.
\]
If \(z\ge p\), for support 2 add \(y\) copies to both \(x,p\) (cost \(Ay\)), so \(r_2\le p/(p+y)\). For support 3 add \(p\) copies to \(y\), \(z-p\) to \(x\), and \(z\) to \(q\), costing \(Ap+h(z-p)+bz=Bz+ap\), exactly the omitted mass. Thus \(r_3\le[y/(y+p)][q/(q+z)]\); the three upper bounds sum to 1.

Otherwise \(z<p\), so support 3 can add \(z\) to both \(y,q\), costing \((A+b)z\le Bz+ap\), giving \(r_3\le[y/(y+z)][q/(q+z)]\). For support 2, with \(m=\min(y,q)\), add \(m\) to \(z\), \(y-m\) to \(x\), and \(y\) to \(p\). This costs \(Ay+bm\le Ay+bq\), giving \(r_2\le[z/(z+m)][p/(p+y)]\). If \(q<y\), then \(r_1+r_2\le z/(z+q)\) and \(r_3\le q/(q+z)\). If \(q\ge y\), put \(U=p/(p+y),\ V=q/(q+z),\ t=z/(y+z)\); the load is at most \((1-U)(1-V)+tU+(1-t)V\le1\), because \(\max(U,V)\le U+V-UV\).

### 3c. Remaining case: \(R<a x\) and \(x<p+q\)

Set \(K=x-p\). The assumptions imply \(K>0\) is integer, \(q>K\), and \(bq<aK\).

* On support 1 add \(p\) to \(y\) and \(K\) to \(z\). Cost \(Ap+BK=hx+ap+bK\le D\), so
  \[
  r_1\le\frac{yz}{(y+p)(z+K)}.
  \]
* On support 2 choose \(m=\min(y,K)\), add \(m\) to \(z\), \(y-m\) to \(x\), and \(y\) to \(p\). Cost \(Ay+bm\le Ay+bq\), so
  \[
  r_2\le\frac{xpz}{(x+y-m)(p+y)(z+m)}.
  \]
* On support 3 choose any integer \(0\le j\le\min(p,z)\). Add \(j\) to \(y\), \(z-j\) to \(x\), and \(z+\lfloor a(p-j)/b\rfloor\) to \(q\). Cost \(Bz+aj+b\lfloor a(p-j)/b\rfloor\le Bz+ap\). Since \(z\ge1\) and \(a/b>q/K\), the new \(q\) multiplicity is at least \(q+q(p-j)/K=q(x-j)/K\). Thus
  \[
  r_3\le\frac{xKy}{(x+z-j)(y+j)(x-j)}.
  \]

Now choose \(j\) by three exhaustive cases:

1. If \(y\ge K\), then \(m=K\). As \(x=p+K\),
   \[
   r_1+r_2\le\frac{z}{z+K}\left[\frac{y}{p+y}+\frac{xp}{(p+y)^2}\right]
   =\frac{z}{z+K}\left[1-\frac{p(y-K)}{(p+y)^2}\right]\le\frac{z}{z+K}.
   \]
   Choose \(j=0\); then \(r_3\le K/(x+z)\le K/(z+K)\).
2. If \(y<K\) and \(z\ge p\), then \(m=y,j=p\). Therefore
   \[
   r_1+r_3\le\frac{y}{p+y}\frac{z+x}{z+K}
   =\frac{y}{p+y}\left(1+\frac{p}{z+K}\right),\qquad
   r_2\le\frac{p}{p+y}\frac{z}{z+y}.
   \]
   Adding gives \(1+\frac{py}{p+y}(\frac1{z+K}-\frac1{z+y})\le1\).
3. If \(y<K\) and \(z<p\), then \(m=y,j=z\). The two bounds for \(r_1,r_2\) are a convex combination of \(z/(z+K)\) and \(z/(z+y)\), so \(r_1+r_2\le z/(z+y)\). The third bound gives \(r_3\le Ky/[(y+z)(x-z)]\le y/(y+z)\) because \(x-z>K\).

All cases give \(r_1+r_2+r_3\le1\), completing the triad theorem for arbitrary positive real costs and positive integer donor counts.

## Verification

The constructive allocations in this proof can be verified with the independent exact-rational script `triad_certificate.py`. The argument is algebraic; finite tests do not establish the theorem. Earlier exploratory programs (`augment_search.py`, `packet_plus.py`, `shift_test.py`) are not needed in the proof.

## General corollary: private labels on every support

Let a finite tied family have common cost \(T\), and write \(a_i\) for the combined cost of labels private to support \(i\). Write \(S\) for the total cost of all nonprivate labels in the family's union. The cost of nonprivate labels omitted by support \(i\) is \(S-T+a_i\).

If \(S\ge T\) and every support has a private label, this omitted cost is at least \(a_i\). Therefore the private-label augmentation in §2 applies verbatim, with \(R\) the sum of all private donor masses and \(P_i\) the omitted nonprivate donor mass. It yields unit load regardless of independence or number of supports.

If \(S\le T\), there is an exact-transversal decomposition regardless of private-group nonemptiness. For each nonprivate label \(l\), construct atoms of total weight \(v_l\) whose associated transversal comprises \(l\) and one private label from every support not containing \(l\). Support \(i\)'s required private mass is precisely the omitted nonprivate cost \(S-T+a_i\le a_i\); assign those costs by fractional transportation over its private labels, combining assignments across supports by product distributions. The residual private label mass at every support is \(T-S\), which can be realized by private-only transversal atoms (unless it vanishes). The atom-partition theorem of §1 then proves unit load. In particular any tied family in which **each support has a private label** satisfies the exact integer unit budget, without a genericity assumption. Every still-unresolved family must have a support with no private label and \(S>T\).
