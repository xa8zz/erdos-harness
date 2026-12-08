# A2 · shared-prime pre-sweep breaks the half-draft ceiling

**Result (true minimax; proof and integer certificate, not Lean-verified).**
\[
                         L(N)\ll N/(\log(2N))^{0.431}.
\]
The .3434 bound survives independently. This improvement does not contradict
its \(c_*\): it clears **shared proper divisors** of composite roots before
the old half-draft begins.

## 1. Shortener's extra phase

Work in R179's robust envelope, starting with at most **two** Prolonger
opening selections. Put \(q_r=\lfloor N/r\rfloor\),
\(w_r=q_r/\log(2q_r)^c\), \(w(N)=N/\log(2N)^c\).
Fix \(0<\alpha<\beta<1/2\). Eligible primes lie in
\([N^\alpha,N^\beta]\); give each the resource cost \(a_p=\log p/\log N\).
A *good* root is a squarefree composite \(r\in\mathcal B(N)\) all of
whose primes are eligible. Write \(e=\{p:p\mid r\}\), \(S=\sum_e a_p\),
\(m=\min_e a_p\). We track only good roots initially in the given downset.

Throughout the pre-sweep, mark an eligible prime preempted when a
Prolonger move is its multiple. An erasure of a live eligible prime removes
every still-live multiple; drop its incident roots from tracking. A Shortener
selection of an eligible prime drops its incident roots too. Drop every
root *touched* by a Prolonger selection inside its cone. Ignoring additional
incidental root deaths is harmless. If Prolonger selects 1 the game ends.
For any still-tracked \(r\), let \(E\subseteq e\) consist of unpreempted
primes. Its price, divided by \(w_r\), is
\[
  h_e(E)=
  \begin{cases}
     [(1+m)(1+S-m)]^{-1},& E=e,\\
     [1+\sum_{p\in E} a_p]^{-1},& E\ne e .
  \end{cases}
\]
Stop at a Shortener turn when no eligible prime is live. Otherwise she
plays a live eligible prime with largest incident price (summing
\(w_r h_e(E)\) over still-tracked roots containing that live prime).
There are at most \(N^\beta\) such selections.

**Per-round inequality.** If Prolonger plays \(y>1\), it newly preempts
some primes \(D\) with \(\sum_{p\in D}a_p\le1\), since \(\prod_{p\in D}p\mid y\).
For a surviving root, put \(s=\sum_{p\in D\cap E}a_p\). Its price increases
by a factor at most \(1+s\). For \(E\ne e\) this is
\((1+a(E))/(1+a(E)-s)\le1+s\). For \(E=e\), if \(D\) contains the
whole edge, squarefreeness implies \(r\mid y\), so the root is touched and
removed, **not** a price increase. A nonempty proper preemption has
\(m\le s\le S-m\), hence
\((1+s)(1+S-s)\ge(1+m)(1+S-m)\). Empty preemption changes nothing.
Thus the aggregate increase is at most the maximum price incidence of
a newly preempted prime immediately before that Prolonger move. Every
such prime was live before the preceding Shortener selection, when prices
were at least as high (Shortener and erasures only remove terms). Therefore
each post-opening increase is paid by its preceding greedy selection.
The at most two unpaired opening increases each cost
\(O(N^{1-\alpha})\): cones incident to \(p\) are disjoint subsets of the
multiples of \(p\), and \(w_r\ll q_r\).

No still-tracked root at phase end with a usable cone can have a prime in
\(E\): an unpreempted prime factor was initially present by down-closure,
and could die only from an erasure or an actual comparable selection.
An erasure or Shortener selection of it kills the root, and a Prolonger
multiple preempts it (the only other comparable Prolonger move is 1).
Therefore the full price \(w_r\) of each untouched, usable good root at
phase end is charged to the initial sum \(\sum_{\rm good}w_r h_e(e)\)
and the \(O(N^{1-\alpha})\) opening error.

**Restart, not a long local opening.** The two opening moves and the
\(O(N^\beta)\) pre-sweep moves touched at most \(O(1+N^\beta)\) canonical
cones. Discard the *whole* of each touched cone, including any future
selections in it: the cost is \(O((1+N^\beta)\sqrt N)=o(w(N))\).
Shortener's prime moves are outside all root cones because their roots
exceed \(\sqrt N\). In an untouched cone every prior external selection
only erased an upward-closed set, as did all erasures, so its local live
board is still a downset. Resume the R179 root sweep on just the usable
untouched cones, starting at this Shortener turn with **no** previously
active cones. The usual scheduling proof gives at most two Prolonger
opening selections per activated cone; subsequent outside play acts by
local upset erasures. The weight of active cones is at most half the
usable weight plus \(O(\sqrt N)\). Root firings and moves outside all
canonical cones are \(o(w(N))\) by the previous note. This closes the
induction using only \(V_2(q)\le Cw(q)\), with \(q<N\): no unbounded-\(b\)
hypothesis, multiplier \(d^b\), or uncharged moves during the prime phase.

## 2. Available discount

Put \(u=\log(N/r)/\log N\). For a good root, \(S=1-u,\ m>u\) by
self-roughness; \(m\le S/2\). Thus \(u<1/3\) and
\[
 h_e(e)\le [2(1-u^2)]^{-1}.
\]
In fact every composite canonical root has \(u<1/3\), and every prime
factor is \(\le\sqrt N\), since it is a proper divisor with \(F(p)=p^2\le N\).
We can lose arbitrarily little *normalized* weight by restricting to the
good roots among composite roots. First omit \(u<\delta\), costing
\(O_c(\delta^{1-c})+o(1)\) by the uniform tail (2) of
`round-01-exponent.md`. Choose \(0<\alpha<\delta\). The remaining roots
have no small prime factor; repeats cost \(o(1)\) since the mass on
multiples of prime squares \(p^2,\ p\ge N^\alpha\), is
\(\ll N\sum_{j\ge N^\alpha}j^{-2}\), and the log factor is \(O_c(\delta^{-c})\).
Those with a factor \(N^\beta<p\le\sqrt N\) cost
\(O_c(\delta^{-c})(\log((1/2)/\beta)+o(1))\) by Mertens.
After choosing \(\delta\) small, take \(\beta<1/2\) close enough to
\(1/2\). **Both cutoffs are fixed before \(N\to\infty\).**

Let \(M(s)\) be the full limiting moment from (3) in the exponent note;
the same layer-cake identity holds for all real \(s<1\), including
negative \(s\). The prime-root contribution has limiting moment
\[
 I(s)=\int_0^{1/2}\frac{u^{-s}}{1-u}\,du
     =2^{s-1}\sum_{j\ge0}\frac{2^{-j}}{j+1-s}.
\]
Indeed the prime roots are exactly \(p>\sqrt N\). On any fixed interval
\(\delta\le u\le1/2\) the relative floor error tends to zero and Mertens
gives the reciprocal measure \(du/(1-u)\); the lower tail is uniformly
integrable as above. Real \(u\) and the earlier normalized rounded \(U_N\)
have the same limit on such intervals. Write \(\mu\) for the resulting
limiting composite-root measure, of moments \(M(s)-I(s)\).

The normalized usable weight before the half-draft is consequently at
most, up to an arbitrarily small error,
\[
 I(c)+\tfrac12\int_0^{1/3}\frac{u^{-c}}{1-u^2}\,d\mu(u)
 \ \le\ \frac{M(c)+I(c)}2+
 \frac{M(c-2)-I(c-2)}2+\frac9{16}[M(c-4)-I(c-4)] .
\]
The last inequality uses \(1/(1-u^2)=1+u^2+u^4/(1-u^2)\) and \(u\le1/3\).
For **\(c=0.431\)**, the right side is rigorously \(<1.999555\).
Fix cutoffs so the omitted mass error is smaller than the strict slack,
then take \(N\) sufficiently large. The half-draft in §1 has coefficient
strictly below 1 and all its additive costs are \(o(w(N))\). Enlarging
the induction constant on the finite base proves \(V_2(N)\ll w(N)\),
hence the claimed upper bound.

## Verification

`python3 prime_phase_audit.py` exhausts 44,020 rational weighted
proper-subset price transitions. `python3 buchstab_certificate.py
--prime-phase .431` proves the analytic sign using rational enclosures;
the available-weight bound printed is \(1.999554251713\) rounded up.
The script uses \(1-a x\le(1+x)^{-a}\le1-a x+a(a+1)x^2/2\) for \(a>0\)
to include negative exponents \(s\), and a geometric error bound on the
positive prime-moment series. The baseline game audit exercises ordinary
weighted root scheduling, separately from this new shared-prime layer.
