# A backward decision need not presuppose its enhanced equilibrium

Suppose a finite-depth algorithm, evaluated backward from its
already computed continuation values, never weakens any old
coupon and adds log \(\epsilon>0\) to the marked tickets at the
sites where it qualifies. On disjoint marked windows its nominal
law has the form \(q_D=\pi_D \exp(\epsilon N)/G_D\), with
\(\pi_D\) the old complete Gibbs law, \(N\) the number of awarded
windows, and \(G_D\) the resulting partition ratio. The physical
part of this premise is conditional, not supplied by the identity.

If \(\log G_D=o(D)\) along a sequence, then
\[
 D(\pi_D\Vert q_D)=\log G_D-\epsilon\mathbb E_{\pi_D}N=o(D),
 \qquad \mathbb E_{\pi_D}N=o(D).
\]
The first claim follows from \(N\ge0\); the second from nonnegativity
of KL. The direction is **old to enhanced**. Chain-rule/Pinsker gives
predictive TV closeness in average over old-law histories, for any
fixed finite window. If a positive old mass at a positive density
of histories must qualify whenever the actual continuation prediction
is close there (including any necessary finite-lookahead conversion
to post-band weights), the second claim is contradicted. The
decision need not have known a priori which equilibrium it produces.
When a decision is made before adding its own bonus, it differs
from the final conditional by at most its one bounded factor;
at disabled windows this factor is one. Earlier resolved awards
cancel at a completed boundary.

This implication gives a uniform pressure gap only when the
physical local implication and its predictive tolerances are
uniform along the rank approximation, or are established directly
in the full Gibbs model. An \(O_K(1)\) upper on a pre/post weight
suffices for a **fixed** \(K\) but need not beat
\(P_\infty-P_K\). A bounded-distortion direct comparison for a
specified soft-state rule, as in `soft-memory.md`, is a different
way to avoid uncontrolled changes in all future weights. No
conditional proof here implies strict minimax separation on its own.
