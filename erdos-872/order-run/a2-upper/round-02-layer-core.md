# A2 Round 2 · repricing descendants before each draft

**Target (true minimax).** A root-only recursion treats each quotient as
a new full board. But a proper divisor played in the parent also deletes
many *child* roots before the local game even starts. This note gives
the finite block allowing those deletions to be counted, and the analytic
limit for any fixed block depth. It is used by `round-02-half-log.md`.

## Finite load transfer: one step with arbitrary terminal prices

Fix a depth \(d\). Draw the canonical boundary recursively: a child of
board size \(n\) is \(r\in\mathcal B(n)\) with size \(\lfloor n/r\rfloor\).
A depth-\(j\) node has global tag \(v=r_1\cdots r_j\) and quotient
\(q_v=\lfloor N/v\rfloor\), exactly despite intermediate floors. At each
fixed depth the cones \(v[1,q_v]\) are disjoint; this follows inductively
from the one-level result. A terminal tag will mean a tag at the last
level of the fixed block.

Suppose for each top root \(r\) the remaining local policy, starting on
*any* local downset \(D_r\) with up to two opening selections, guarantees
\[
                   e(q_r)+\sum_{t/r\in D_r} g_t ,
\]
where \(t\) indexes fixed terminal tags below \(r\), and \(0\le g_t\le Cq_t\).
These prices do not depend on \(D_r\). At depth zero use the induction
hypothesis \(V_2(q)\le Cw_c(q)\): price the one tag \(1\) by \(Cw_c(q)\)
(zero contribution on an empty downset). Constants in \(g_t\ll Cq_t\)
below may depend on fixed depth and \(c\).

At a parent, assign each terminal tag \(t\) a set of eligible prime
factors \(p\mid t\), in bands \((N^{a_i},N^{a_{i+1}}]\) forming a
partition of \((N^\alpha,N^\beta]\), \(0<\alpha<\beta<1/2\). Only assign
discounts to a *regular* tag: no repeated macroscopic prime and no two
primes in a single band. Others retain full price. The bands include every
reciprocal integer in \([\alpha,\beta]\); each opposing selection can be
a multiple of at most \(s_i=\lceil1/a_i\rceil-1\) distinct band primes.
Set \(\lambda_i=s_i/(s_i+1)\). For a prime in the band,
\(\lambda_i=\lfloor1/\log_N p\rfloor/(1+\lfloor1/\log_N p\rfloor)\)
away from endpoints, which are null in the limit.

Process the finitely many bands **in increasing order**. Within a band,
on every Shortener turn play the still-live band prime of largest total
incident terminal price, pricing a terminal tag by \(g_t\) times its
coupons \(\lambda_j\) for the *later* bands. Include only tags still
available; it suffices to drop those killed by a chosen or erased prime
or whose top cone has been entered by Prolonger. Distinct band-prime
groups are disjoint, as a regular tag has at most one prime in this band.
With all groups initially live, the total group price surviving the sweep
is at most \(\lambda_i\) times the total group price: every Prolonger
move after a greedy choice can preempt at most \(s_i\) groups of at
most that choice's weight each. A pass cannot hurt this inequality.
If Prolonger selects 1 the game ends. An eligible prime absent from the
initial downset or erased costs no group that can survive. A prime dead
because it was previously selected by Prolonger kills its multiples too;
the only harmful way it was disabled earlier is by a Prolonger multiple.

**Earlier-band preemptions cost \(o(Cw_c(N))\) per band.** Before the
current band the number of Prolonger selections is at most
\(O(1+\pi(N^{a_i}))\), including its two opening selections. Each preempts
at most \(s_i\) of the current primes and each has terminal price incidence
\(\ll C N/N^{a_i}\) by disjointness (its incident leaf cones consist of
multiples of it). Hence this error is \(O_{\alpha,d}(CN/\log N)\). Same-band
unavailability due to a Prolonger multiple is exactly what the draft
counts. Telescope the band inequalities, using the later coupons as
prices before each band. The total price of still usable terminal
tags in untouched top cones is at most
\[
 \sum_{t\in D} g_t h(t)+o(Cw_c(N)),\qquad
 h(t)=\prod_{\substack{p\mid t\\N^\alpha<p\le N^\beta}}\lambda(p)
\]
for regular tags, \(h=1\) otherwise. Here \(D\) is the original global
downset. Missing or removed tracked tags can only reduce these upper bounds.

Discard every top cone touched by a Prolonger selection during the prime
phases, for \(O((N^\beta+1)\sqrt N)=o(w_c(N))\) *actual* selections;
all Shortener prime moves are outside the top cones. Every untouched
cone still has a local downset \(D'_r\). In the restarted root draft
price it by \(\sum_{t/r\in D'_r} g_t\), not by the price of a full board.
This is \(\ll Cq_r\) by disjointness. The usual half-draft bounds the
active sum by half the whole surviving sum plus \(O(C\sqrt N)\). Each
active local trace has at most two opening moves and uses its stated
local policy; collect the additive errors in \(\sum_r e(q_r)\). Global
uncovered selections and root firings are \(o(w_c(N))\) as in Round 1.
This proves a *uniform-in-\(D\)* parent bound with new terminal prices
\(\tfrac12 h(t)g_t\) and a board-only additive error.

At each fixed level, local \(o(Cw_c(q))\) errors sum to \(o(Cw_c(N))\):
the one-level \(c\)-moment is bounded, and the weight in any bounded
quotient range is \(o(w_c(N))\) by the uniform tail bound for any fixed
\(c'\in(c,1)\). Iterate this observation finitely many times. Thus at
the top of a depth-\(d\) block it suffices to prove
\[
 \limsup_{N\to\infty}\frac1{w_c(N)}
   \sum_{\text{depth-}d\ t} w_c(q_t)
     \prod_{j=1}^d h_j(t)<2^d. \tag{B}
\]
Here \(h_j\) uses only the **relative terminal tag** inside the current
parent board. Bounded \(N\) gives the base, and every terminal quotient
is strictly smaller than \(N\). The strict margin in (B) absorbs the
uniform errors in the induction \(V_2(N)\le Cw_c(N)\).

## Limiting block arithmetic

Under the normalized undiscounted depth-\(d\) measure \(w_c(q_t)/w_c(N)\),
the elementary one-step quotient ratio \(u=\log(2q_r)/\log(2n)\) has
the weighted limiting distribution from Round 1, of total mass \(M(c)\).
The limiting coordinates at successive depths factor as a product of
these finite measures: the prelimit weight telescopes into the ratios
\(w_c(q_r)/w_c(n)\), and the next kernel acts only on \(q_r\).
For bounded continuous one-step tests this follows by induction, uniformly
as \(q_r\to\infty\), since bounded \(q_r\) contributes \(o(1)\). The same
holds for bounded tests with null discontinuity sets under the relevant
one-step limit, also when the prime-factor profile of the current root is
recorded, provided the stated one-step limits are established.

**Negligible irregularities, for fixed depth first.** The \(c'\)-moment
of the leaf relative to the parent is bounded by \(K_{c'}^d\) because each
one-step \(c'\)-moment is uniformly bounded. Thus small final normalized
quotients \(<\delta\) have normalized \(c\)-weight \(O_d(\delta^{c'-c})\);
outside this tail, every prime of each relative tag exceeds a fixed power
of its parent board, by self-roughness at its own level. Take \(\alpha\)
sufficiently small. The *only* macro-prime outside the upper cutoff that
cannot be discarded at negligible cost is a prime top root \(p>\sqrt n\):
all prime factors of a composite top root are \(\le\sqrt n\), and all
descendant factors are \(\le q_r<\sqrt n\). A factor in \((n^\beta,\sqrt n]\)
costs raw mass at most \(n(\log((1/2)/\beta)+o(1))\); a repeated prime
\(>n^\alpha\) costs \(O(n^{1-\alpha})\). Two distinct prime factors in
one band cost at most
\[
 n\sum_i\left(\sum_{n^{a_i}<p\le n^{a_{i+1}}}1/p\right)^2.
\]
After \(n\to\infty\), this tends to zero with the band mesh for fixed
\(\alpha,\beta\), by Mertens. Hölder with the bounded \(c'\)-moment
converts small raw masses to small normalized \(c\)-weight. These estimates
hold at each fixed depth by disjointness and the same kernel argument.
Thus, for a strict limiting margin, first fix depth, then choose the
cutoffs/bands once; only then take \(N\to\infty\) in the game. No cost
claim is uniform in depth or mesh.

If \(k\) levels remain, the log-size of the terminal quotient relative
to its parent is \(z\le2^{-k}+o(1)\) off the small-board tail. With
squarefree regular tags the sum of the eligible log-prime costs is
\(1-z+o(1)\) for a composite top root or \(u-z+o(1)\) for a prime top
root; the latter's missing factor is that root itself. The factorization
along the path is coprime across levels since \(P^-(r)>q_r\).

For orientation, even ignoring the discrete coupons one has
\(\prod\lambda(p)\le1/(1+\sum\log_n p)\) in the limit. Consequently a
simple per-level limiting upper multiplier, apart from \((1-2^{-k})^{-1}\),
is \(\tfrac12(M(c)-I(c))+\int_0^{1/2}u^{-c}/(1-u^2)du\); numerically it
is \(1.99242\) at \(c=.48\). The product of the finite-depth error factors
\(\prod_{k\ge1}(1-2^{-k})^{-1}<\infty\), so any strict per-level margin
below 2 suffices in a sufficiently deep **fixed** block.

**Finite audit.** `layer_audit.py` checks exact nesting, disjointness and
integer floor telescoping, and exhausts all group preemptions (including
passes, biased batches and arbitrary prehits) on the stated finite suites.
