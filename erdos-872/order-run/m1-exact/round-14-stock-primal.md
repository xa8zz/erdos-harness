# A constructive fractional P dual, with uniformly bounded integer loss

Let \(u_I(x)=\min_{p\in E_I}p\cdot x\) be the finite recursive
book of [the dual note](round-14-stock-dual.md), \(E_I\) its
vertices. In fact for every finite complete menu,
\[
                  u_I(x)-K_{C,w}\le V_I(x)\le u_I(x)         \tag{1}
\]
with a constant **independent of every stock count**. The following
elementary proof constructs both strategies and needs neither
differentiability of the value nor a pre-existing fluid limit.

Induct on \(|I|\); empty stock has zero value. Every lifted book
upper-prices the finite game by exhausting its indicated type, then
using the induction upper on its face. In particular *every* full
book dominates *every* face value, not only its own designated
continuation: start on that face at integer multiples of rational
stock, use the established finite upper, and the inductive lower
there within a constant. Divide by the scale and use continuity.
Therefore \(p_{-i}\in D_{-i}\) for any \(i\) and any
\(p\in\operatorname{conv}E_I\).

**One fractional reply.** Let \(y\) be fractional stock with
\(y_j\ge b_j+1\) for all \(j\), \(b_j=\max_C c_j\), and fix S's
announced hit \(i\). For arbitrary \(p\in\operatorname{conv}E_I\)
put \(h(p)=\max_C(w-p)\cdot c\). If \(d=p_i-h(p)>0\), decrease
only \(p_i\) by \(d/(b_i+1)\) to obtain \(p'\). It stays in
\([0,w]\), its face price has not changed, and for every \(c\)
\[
 (w-p')\cdot c
 \le p_i-d+b_i d/(b_i+1)=p'_i.
\]
So \(p'\) is a valid \(i\)-exhaustion book. Testing it at \(y\)
gives \(p\cdot y-u(y)\ge y_i d/(b_i+1)\ge d\).
For \(d\le0\) already \(p\cdot y\ge u(y)\). In either case
\[
     \max_{c\in C}[w\cdot c+p\cdot(y-e_i-c)-u(y)]\ge0.
\]
This holds against *every mixture* of the finite dual books.
Finite matrix-game minimax now gives a single distribution \(\mu\)
on pickups such that, for \(q=\sum_c\mu_c c\),
\[
   w\cdot q + p\cdot(y-e_i-q)\ge u(y)\quad(p\in E_I),
   \qquad
   w\cdot q+u(y-e_i-q)\ge u(y).                              \tag{2}
\]
Find it by a feasibility LP with the displayed inequalities,
\(\mu\ge0,\sum\mu=1\). The next fractional stock is nonnegative.

**One actual reply.** Initialize \(y=x\) and a deficit of zero
for each possible pickup. On a real S hit \(i\), compute (2),
add \(\mu_c\) to each action's deficit, choose one largest new
deficit, play that integer action and subtract one there. For
\(m=|C|\), the post-round deficits sum to zero and lie in
\([-1,m-1]\) at every step: before subtraction their sum was
one and a largest was nonnegative; the other lower bounds were
preserved. Since deficits are fractional cumulative use minus
integer cumulative use, each true coordinate differs from its
fractional inventory by at most \(D_j=m\sum_{c\in C}c_j\) and
the two accumulated rewards differ by at most \(\sum_j w_jD_j\),
through arbitrarily many adaptive S turns. Progress fractionally
using \(q\), not the rounded pickup.

Continue while every \(y_j>b_j+1+D_j\). The proposed real pickup
is always available even after the real S hit. When this fails
choose a small coordinate \(j\); ignore it and continue on the
other real coordinates by induction. An actual S turn on ignored
inventory can be simulated as one phantom hit on the restricted
game, never harming the real lower. This phase ends because the
total fractional stock falls at least one per round. The terminal
\(u(y)\) differs from the remaining face value by at most
\[
        w_j(b_j+1+D_j)+\sum_{k\ne j} w_k D_k.
\]
For this comparison take an optimal vertex \(p\) on face \(I-j\)
designated to first exhaust \(k\ne j\), and insert \(p_j=w_j\).
Its per-round constraint survives since dropping \(j\) from \(c\)
preserves membership. Its inherited book on \(I-j-k\) dominates
that face. The already solved smaller game \(I-k\) obeys
\(u_{I-k}(z)\le u_{I-j-k}(z_{-j})+w_j z_j\): this follows
from the ordinary finite-stock Lipschitz lemma by scaling and
using the inductive \(O(1)\) error. Hence the extended book on
\(I-k\) dominates the entire \(k\)-exit, so the proposed insertion
is a valid lifted \(k\)-book on \(I\). For \(I=\{j\}\) just use
the valid full price \(w_j\). Thus
\[
         u_I(y)\le u_{I-j}(y_{-j})+ w_j y_j .
\]
This argument keeps the *old first type* \(k\). Merely declaring a
full-value missing-type-first book need not satisfy its constraints.

Summing (2), paying the bounded rounding and boundary costs once
per phase, and inducting on the remaining dimension proves (1).
For any fixed coefficients the two players now have constructive
strategies matching to \(O(1)\), not just in the fluid limit. P's
single initial bounded pickup changes the result by \(O(1)\).
The lower needs all admitted pickups physically available. The upper
requires only one requested S hit and a conservative P pickup menu.
