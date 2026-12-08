# A2 · all-scale weighted cone sweep

**Claim (true minimax, new proof for audit).** There is an absolute \(c>0\)
such that \(L(N)\ll N/(\log(2N))^c\). This is an upper bound against
every Prolonger, not a simulation or a proposed order of magnitude.

Use all minimal self-rough roots simultaneously: the divisibility-minimal
\(t>1\) with \(tP^-(t)>N\). These are exactly the classical
Schinzel–Szekeres set \(\mathcal B(N)\). They have pairwise disjoint cones
\(t[1,q_t]\), \(q_t=\lfloor N/t\rfloor<\sqrt N\). If a tag divides \(x\),
so does a minimal root, with at least as large a quotient. Put \(Q(x)=q_t\)
on its cone and \(Q(x)=0\) on the uncovered set.

1. **Uniform lower tail.** For \(2\le A\le N\),
   \[
   \#\{x\le N: Q(x)<A\}/N \ll \sqrt{\log(2A)/\log(2N)}.
   \]
   Take \(\log K=\sqrt{\log(2A)\log(2N)}\) and discard \(x\le N/K\).
   Write \(x=at\) using R179's first \(K\)-dense prefix, so \(P^-(t)>Ka\)
   if \(t>1\). Then \(t>1,\ a\ge A\) implies \(tP^-(t)>N\)
   and \(Q(x)\ge a\). The case \(a<A\) costs
   \(O(N\log(2A)/\log K+A)\) by the rough-number upper sieve.
   The only other case is \(t=1\): \(x\) itself is \(K\)-dense. By
   [Saias, Theorem 1](https://doi.org/10.1006/jnth.1997.2057) this costs
   \(O(N\log K/\log(2N))\), uniformly in \(K\). For \(A>\sqrt N\)
   the tail bound is trivial. Crucially, no upper cutoff on \(a\) is needed.
2. **Negative log moment.** For \(U(x)=\log(2\max(1,Q(x)))/\log(2N)\),
   the tail gives \(\Pr(U\le u)\le C u^{1/2}\) for \(0<u<1\):
   below \(\log2/\log(2N)\) the event is empty, and rounding the
   corresponding threshold \(A\) only changes the absolute constant.
   Thus for \(0<c<1/2\),
   \[
   N^{-1}\sum_x U(x)^{-c}\le 1+Cc/(1/2-c).
   \]
   This tends to 1 uniformly as \(c\downarrow0\). In particular the sum
   of \(w(q_t)=q_t/\log(2q_t)^c\) is at most \((1+o_{c\to0}(1))w(N)\).
3. **Keep the weights inside the drafting sum.** In R179 §4, sweep in
   descending \(w(q_t)\) order. Its injection pairs all but at most
   \(b+1\) activations with an earlier, at-least-as-expensive fired root.
   Therefore \(2\sum_{\rm active}w(q_t)\le
   \sum_t w(q_t)+(b+1)\max_t w(q_t)\). Its scheduling proof applies verbatim:
   each active cone gets at most \(V_{b+1}(q_t)\) selections; outside moves
   erase only local upsets; a dead virgin root has a dead cone. Fired roots
   cost one each. The uncovered set and all fired-root costs together are
   \(o(w(N))\), by part 1 at \(A=\lceil(\log(2N))^2\rceil\), bounding the
   small-root count by the low-tail mass and the remaining count by \(N/A\).
4. **Close by induction in \(N\), simultaneously for every \(b\ge1\).**
   Bound \(V_b(N)\le C_0 d^b w(N)\), \(d=4/3\), taking
   \(c>0\) small enough that \(d[1+Cc/(1/2-c)]/2<1\).
   If \(d^b\ge \log(2N)^c\), the trivial bound suffices. Otherwise
   \(b=O(\log\log(2N))\), so \((b+1)\max w(q_t)=O((b+1)\sqrt N)=o(w(N))\).
   Apply induction to the strictly smaller active quotients and use parts
   2–3. The strict inequality absorbs both errors uniformly; enlarge \(C_0\)
   for bounded \(N\). This proves the claim with \(b=1\).

The actual scale bottleneck in the old argument is the supremum over
*all* quotient sizes after throwing away small quotients. On the full
partition the total mass of smaller quotients satisfies a usable distribution
bound; the supremum destroys this information. A primorial is not inherent.

**Verification (in progress).** `python3 cones.py --audit` checks the
partition, largest-quotient property and negative moments up to \(10^6\).
At \(N=10^6\) it finds 154436 roots, 109768 uncovered, and the covered
normalized moment is 1.032 at \(c=.1\), 1.407 at \(c=.3\), 1.963 at \(c=.5\).
These numbers do not establish admissible exponents. No new Lean proof.
The published uniform arithmetic input is separate from R179's verified
finite-game core. Time breakdown and further audits to be recorded at sync.
