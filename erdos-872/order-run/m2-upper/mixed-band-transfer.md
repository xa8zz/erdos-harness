# Merge the exterior sieve with the root draft

**Finite minimax transfer, not a numerical exponent.** A2 stopped its global
sieve below \(N^{1/2}\), then restarted a root draft. This is not necessary.
One may offer squarefree, macroscopic **exterior** divisors all the way up
to \(N^{1-\eta}\), with no majority factor, while retaining the entire old
root half-draft. Root and exterior slots must be processed *together*, not
in two successive sweeps. In particular the enlarged set of offers can
retain A2's original costs below \(N^{1/2}\).

## Noninterference is arithmetic, not a sparsity assumption on the opponent

Write \(r\) for a canonical minimal self-rough root, \(P^-(r)>N/r\).
An exterior integer belongs to none of the disjoint root cones. Suppose
exterior \(d\) and \(r\) divide a common \(Y\le N\). Put
\(g=(r,d)\), \(m=r/g>1\). Then \(m>N/r\), \(dm\le N\), so **\(d<r\)**.
This observation holds for every move and integer, including repeated
prime powers. There is a stronger same-band statement. If \(r^2<Nd\),
then \(m\) is a single prime: two prime factors would give
\(m>(N/r)^2>N/d\). The divisor \(z=d/g\mid d\) satisfies
\[
              N(d/r)^2 < dz \le Nd/r \le N.                 \tag{1}
\]
Consequently in a band \((L,H]\) with \(H^2<NL\), omit **only** exterior
slots with \(N(L/H)^2 < dz\le N\) for some \(z\mid d\). No move in a
root of this band can preempt any remaining exterior slot in this band.
Moves in earlier roots cannot preempt later exterior slots at all.
Unlike an assertion about a typical move, this covers an adversary
deliberately engineering nearly coincident factors.

In a fixed-depth kernel take fixed \(\alpha,\eta>0\), offer only
squarefree divisors with prime factors \(\ge N^\alpha\), and use bands
of normalized log-width \(\delta<\min(\alpha,\eta)\) up to \(N^{1-\eta}\).
The omitted incidences (1) have negligible *relative terminal price* as
the mesh tends to zero: for each fixed finite list of macroscopic
factors a forbidden equality is
\(\sum_i e_i\log_Np_i=1\), \(e_i\in\{0,1,2\}\). These are finitely many
Lebesgue-null hyperplanes. The fixed-depth prime-profile law is
absolutely continuous away from the small-quotient cutoff; use A2's
uniform \(c'>c\) moment to remove that tail. Likewise omit discounts on
tags with two distinct exterior subset sums in the same band. Only the
discount is omitted: such a tag still participates in its root draft.
As in A2, choose the mesh *before* taking \(N\) large, not adaptively
with \(N\).

## The worker and the cone service

Use A2's [terminal-price induction](../a2-upper/round-02-layer-core.md):
a still-virgin root \(r\) has, on its current downset, a local two-opening
bound \(e(q_r)+\sum g_t\) over its present terminal tags,
\(q_r=\lfloor N/r\rfloor\), \(0\le g_t\ll Cq_t\). There is a separate
constant in \(\ll\) for each fixed depth. The adversary may erase upsets.
The following policy works in the same robust two-opening envelope.

* The **worker** sweeps increasing bands. Its slots in a band are every
  canonical root there, plus selected exterior divisors after the
  filter (1). The exterior offers in that band must satisfy the ordinary
  unit budget \(\sum_{d\mid Y}\gamma_d\le1\) over exterior slots for
  every \(Y\le N\). A root has cost \(1\). If a move preempts a root in
  this band, it preempts no other root and no exterior slot by (1), so
  the **combined** harmful-preemption budget is also \(1\). Past the
  exterior cutoff use one final band consisting only of all larger
  roots, with no upper-end restriction.
* A positive terminal tag has at most one assigned slot in any band.
  For a root, all its assigned exterior factors precede its root band:
  apply the preceding lemma to the tag itself. The worker selects a
  live slot with greatest discounted incident mass. Discount later
  bands at their assigned \(1/(1+\gamma)\). Within the current band a
  live slot's mass is also discounted at \(1/(1+\gamma)\); once a
  Prolonger multiple preempts it, release that discount on surviving
  tags. A direct selection of the slot or a proper divisor of it kills
  its groups and is no adverse price change. Sweep even zero-price
  slots if necessary. No worker Shortener choice can inadvertently
  preempt another slot of this or a later band: exterior offers in a
  band are an antichain, and (1) separates them from the roots. Earlier
  removed/unavailable slots are accounted below. Newly dead terminal
  tags may always be dropped.
* If Prolonger enters a virgin cone **before its root band**, call the
  cone premature. Charge its *entire cardinality* \(q_r\) once, drop its
  tags, and do **not** service it. Later moves in it are ordinary
  Prolonger actions opposite the worker. Mark all opening-hit cones
  premature; this adds \(O(\sqrt N)\).
* If he enters a virgin root of the **current** band, bank its live
  terminal mass just before the move as an ordinary unit-cost
  preemption. On this first entry Shortener still uses the worker. On
  each repeat entry into a normally activated cone, serve its local
  policy if any local vertex remains. If none remains, use the worker.
  When the worker is exhausted, finish the active games as in R179
  and play elsewhere if necessary. Erasures and all outside selections
  project to local upsets in a virgin or active cone, except a
  Prolonger multiple inside the cone, which is exactly a local move.
  The first visit plus one return gives at most two opening moves for
  each normal cone. A worker selection of an exterior divisor never
  enters a cone, and a worker selection of a virgin root clears it.

**Compressed clock.** Delete each Prolonger repeat and its local response
from the worker's clock. Such a pair cannot harm current/future exterior
slots: its root is earlier or current, and (1) protects the current
band. It also cannot touch another cone and has already been charged
locally. A broad erasure only reduces tracked mass. Thus between worker
turns there is at most one remaining adverse Prolonger action, although
the actual number of intervening local moves can be arbitrarily large.
Within one band, a preempted group's increase is at most \(\gamma_d\)
times its pre-move discounted mass; a normally activated root is the
same assertion with \(\gamma=1\). After the previous greedy worker move
every such mass is at most that move's mass. Their cost sum is at most
one, so this preceding choice pays the increase. The first unmatched
action of a band costs at most one maximal slot mass (or is charged as
an earlier prehit); a pass adds none.

**Two errors that a sweep-then-restart argument cannot afford.**
Before a band with lower end \(L\le N^{1-\eta}\), the number of **worker**
choices is \(O_{\alpha,\eta}(L/\log N+1)\); roots up to the cutoff are
\(N^\eta\)-rough, and other slots are \(N^\alpha\)-rough. This is the
usual rough-number upper sieve. Add two opening and \(O(1)\) boundary
actions. An earlier ordinary Prolonger action preempts only
\(O_\alpha(1)\) current exterior slots, each with incident mass
\(\ll CN/L\) by disjoint leaf cones. Deleted local-clock pairs (in roots
of an earlier band) cannot create any of these prehits. The error is
\(O_{\alpha,\eta}(CN/\log N+CN/L)\).

For the same reason the number of distinct **prematurely entered**
roots belonging to this band is \(O_{\alpha,\eta}(L/\log N+1)\):
every such action is an ordinary worker-clock action, not a repeat in a
different serviced cone. Its full cost is at most \(N/L\), **not**
\(\sqrt N\). This gives the same error. Apply the argument with
\(L=N^{1-\eta}\) also to premature entries into the final roots-only
band. The smallest worker band begins at \(N^\alpha\) (choose
\(\alpha<1/2\)); \(CN/L\) is harmless. Sum over finitely many bands.
All errors are \(o(CN/\log^c N)\), \(c<1\); the original costs for
uncovered selections, root firings, and \(\sum_r e(q_r)\) are unchanged.

This proves the A2 one-step bound with each terminal price multiplied
by \(1/2\) and by its assigned *all-range* exterior coupons. No
independence between hits or randomness of the adversary is used.
It is **not** a claim that a corresponding numerical pressure contracts
at \(0.63\).

## One explicit offer for every support

In the new bands above one half, use
\(\gamma_d=k!\prod_{p\mid d}\log_N p\) for each eligible squarefree
exterior divisor of rank \(k\). For a fixed donor \(Y\), repeatedly draw
from its distinct prime factors with masses \(\log_Np\), adding a dummy
outcome to make total mass one. The chance that the first \(k\) draws
are the factors of \(d\) in some order is exactly \(\gamma_d\). Supports
in one band form an inclusion antichain (width \(<\alpha\)); these events
are pairwise disjoint even at different ranks. This proves the unit
budget without a majority assumption. Below one half one can keep
A2's better existing offers, or use the same elementary one.

The gain is on sets of positive limiting measure, not just on an
integer-boundary example. At a four-prime root take decreasing log
sizes near \((.272,.217,.190,.180)\). The first three crossings fail
and the fourth succeeds: in particular \(.272+.217+2(.190)=.869<1\)
but \(.272+.217+.190+2(.180)=1.039>1\). The product of the first
three factors has size exponent \(.679\), is exterior, has no majority
factor, and no subproduct log sum equals \(1-.679=.321\). It therefore
receives the new three-factor coupon on an open set, while the original
root half-coupon remains. The prime-chain obstruction is separate.

`mixed_band_audit.py` checks the noninterference inequalities over all
root–exterior/common-multiple triples on 503 boards and explicitly
enumerates a separate set of finite support budgets. `mixed_schedule.py`
replays 64 legal interleaved worker/service games with rational price
ledgers after every pair, including premature entries, normal entries,
compressed local pairs, and actual exterior choices above the square root.
