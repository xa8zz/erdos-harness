# A 0.48 upper bound by pricing terminal cones before each draft

**Result (true minimax; mathematical proof with exact numerical endpoint).**
\[
                         L(N)\ll N/\log(2N)^{0.48}.
\]
This route uses only the original one-band prime presweep with \(\beta<1/2\). It needs **no** limiting joint distribution of prime-factor profiles, bias-stratified coupons, or quadrature. The change is to price the descendants a shared prime disables, rather than only the first root it divides. The same idea independently appears in A2's deeper band construction.

### Finite block

Recurse on the canonical root family. A path \(r_1,\dots,r_d\) at fixed depth \(d\) has terminal tag \(t=\prod r_i\) and \(q_t=\lfloor N/t\rfloor\); the divisions telescope **exactly**. Terminal cones are disjoint at any fixed depth. A factor of \(r_i\) exceeds the entire next board size \(q_{r_1\cdots r_i}\), so different levels are coprime.

Write \(w(x)=x/\log(2x)^c\) for \(x\ge1\), \(w(0)=0\). At any parent board size \(n\) with \(\ell\) levels remaining, use the following finite reduction. Suppose each child with initial downset \(D_r\) and two opening selections has cost at most
\[
 e(q_r)+\sum_{\substack{t\text{ below }r\\t/r\in D_r}}g_t,\qquad 0\le g_t\le C' q_t .
\]
Here \(g_t\) is determined in advance, independent of \(D_r\). Run the shared-prime sweep of A2 `afc662a` **on the terminal tags in the initial downset**, assigning them these prices. Track each tag until it is killed or its outer root is touched. Charge at most two unpaired Prolonger openings; prime plays outside the top cones; arbitrary upset erasures are allowed. There are two types of discount:

* If \(r\) is composite, require \(t\) squarefree with all its primes in the eligible band \((n^\alpha,n^\beta]\). Let \(S=\log_n t,\ m=\min_{p\mid t}\log_n p\). Use initial factor \(h=[(1+m)(1+S-m)]^{-1}\). Preempting all its prime factors in a single move would touch its outer cone, since \(t\) is squarefree.
* If \(r\) is prime, ignore \(r>\sqrt n\) and use the primes of \(t/r\). Require \(t/r\) squarefree and all these primes eligible. Use \(h=1/(1+\log_n(t/r))\); no inference that preempting these primes touches \(r\) is made. This includes the empty suffix \(t/r=1\). Irregular tags simply have \(h=1\).

After the first preemption in the first case, or throughout in the second, the price factor is \(1/(1+\sum_{p\ {\rm unpreempted}}\log_n p)\). The proper-subset increase factor is at most \(1+\sum_{\rm new}\log_n p\) by `PrimePhase.first_preemption` and `partial_preemption`. Swapping the two finite sums and using \(\sum_{p\mid y}\log_n p\le1\), `PrimePhase.aggregate` pays the increase by the preceding greedy prime. Two opening increases cost \(O(C'n^{1-\alpha})\) by terminal cone disjointness. Thus the surviving sum of \(g_t\) in untouched cones is at most the initial \(\sum h(t)g_t\) plus this error.

Discard each touched **outer** cone, cost \(O((2+n^\beta)\sqrt n)\). Each retained projection starts with an actual downset \(D'_r\), possibly with many holes left by the shared primes. At the Shortener-turn restart, the exact local budget is \(\operatorname{robustVal}(D'_r,\mathrm{openP}\ 2)\), **not** \(V_2(q_r)\). `Weighted.restart_sifted` verifies this on the real robust game for arbitrary input projections, including their later erasures. Summing the child hypothesis gives parent prices \(h(t)g_t/2\); the unweighted costs are the touched cones, outside set, root count, and at most \(\sum_r e(q_r)\). All bounds are uniform over the initial downset, which is essential for recursion.

At depth zero, price the unique relative tag \(1\) by \(Cw(q)\), using the strong induction hypothesis for \(V_2(q)\) on every terminal board. If \(D=\varnothing\), there is no local cost. Iterating the reduction \(d\) times leaves a coefficient
\[
\frac1{2^d w(N)}\sum_{t\in T_d(N)} w(q_t)\prod_{i=1}^{d}h_i(t),
\]
where \(h_i\) is computed on the relative suffix and parent board. Each fixed-level error is \(o((1+C)w(n))\): \(n^{1-\alpha}\) and \(n^{\beta+1/2}\) save a positive power of \(n\), and outside and firing costs are as in A2's first round. If \(e=o(w)\), then \(\sum_r e(q_r)=o(w(n))\), by boundedness of \(\sum_r w(q_r)/w(n)\) and negligible mass at bounded quotients. Thus this holds after any **fixed finite** number of levels, with no claimed uniformity in depth. The arithmetic induction closes if the displayed coefficient has limsup strictly below one.

### Limiting coefficient without a multi-prime density theorem

At a current board \(n\), write \(u=\log_n(n/r)\), \(z=\log_n(n/t)\). With \(\ell\) levels remaining, \(z\le 2^{1-\ell}u+O(1/\log n)\) because remaining integral board sizes square-root at each step, and \(n/t<q_t+1\). Also \(z\le 2^{-\ell}+O(1/\log n)\). For a regular composite first root, every terminal prime is \(>q_t\), hence \(m>z\), \(S=1-z\), \(m\le S/2\). Therefore
\[
h_{\ell,\mathrm c}\le\frac{1}{2(1-z^2)},\qquad
h_{\ell,\mathrm p}=\frac1{1+u-z}.
\]
These bounds depend only on the outer quotient and how many levels remain, up to a vanishing floor error. For \(\ell\ge K\), put \(a=1-2^{1-K}\). We can bound the *one-step* normalized weighted moment by
\[
\Gamma_K(c)=
\int_0^{1/2}\frac{u^{-c}}{(1-u)(1+a u)}\,du
+\frac{M(c)-I(c)}{2(1-4^{-K})}.
\]
Here \(M\) is A2's full one-step moment, \(I\) its prime-root part (density \(du/(1-u)\) before weighting). There is no independence premise: to multiply step bounds, condition on the current quotient board, apply the inner bound uniform for all sufficiently large board sizes, and discard bounded quotients using the uniform \(c'\)-moment for \(c<c'<1\). For the last \(K-1\) levels simply use \(h\le1\), moment \(M(c)\).

**Cutoff order.** Fix \(d\) first. For every remaining finite depth \(\ell\), the unweighted terminal \(c'\)-moment is \(O_{c',\ell}(w_{c'}(n))\) by iteration of the bounded one-step moment. Thus \(z<\delta\) costs \(O_{\ell,c'}(\delta^{c'-c})\) in normalized \(c\)-weight. Otherwise all prime factors in the suffix exceed \(n^\alpha\) for fixed \(\alpha<\delta\) and large \(n\). Apart from a prime first root, every such factor is \(\le\sqrt n\): a composite first root has no proper divisor \(p\) with \(p^2>n\), and every descendant divides a board \(<\sqrt n\). Any repeated prime or prime in \((n^\beta,\sqrt n]\) costs at most
\[
 \ll_{\delta,c} n^{-\alpha}
  + O_{\delta,c}\!\left(\log((1/2)/\beta)+o(1)\right)
\]
in normalized weight by disjointness and the ordinary reciprocal prime estimate. Choose \(\delta\) small, then \(\alpha,\beta\) fixed to make the error as small as desired for this fixed \(d\). These errors sum at finitely many levels: write the product difference as a telescoping sum (all prices \(\le1\)), sum the deeper unweighted mass first, then apply boundedness of the one-step transfer up the earlier levels. No limit interchanging a growing depth and \(N\) is needed.

**Rational certificate.** For \(c=0.48,\ K=12\), bound the prime integral by
\[
2^{c-1}\sum_{j\ge0}\frac{4^{-j}}{2j+1-c}+2^{1-K}I(c-1),
\]
using \(1/(1+a u)-1/(1+u)\le(1-a)u\). `descendant_certificate.py` uses the pinned integer Buchstab interval routine and exact rational comparisons. It verifies \(M(c)<3,\ \Gamma_K(c)<1.994\) (computed upper endpoint \(1.992603515\), rounded outward). With \(d=2500\), the remaining coefficient is \(<(3/2)^{11}(0.997)^{2489}<1/5\) before arbitrarily small fixed-cutoff errors. On bounded boards enlarge the induction constant once; consequently \(V_2(N)\ll w(N)\), hence the claimed bound on \(L\).

**Verification boundary.** `audit_descendants.py`: 83,297 terminal paths, 140,110 cone occupancies through \(N=500,d=4\); exact nesting, coprimality, separation and quotient sizes. `Weighted.restart_sifted` is a Lean theorem on actual `SWin`, not an abstract draft. The multidepth arithmetic estimates and complete chronological presweep lemma are mathematical, not a formalized decimal exponent.
