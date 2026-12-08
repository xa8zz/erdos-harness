# Logarithmic-spread Hamming service on a prepared weighted band

An auxiliary shadow potential removes the need for a small *number*
of expensive target prehits. This is a finite-band lemma with a
conditional interface to the actual empty-board exponent; the
full-game hypothesis about frozen signed stakes is not assumed proved.

**Band hypotheses.** Use the ordinary vertices and genuine exposures
from `outside-switchback.md`, \(p_x=w_x/(1+B_x)\) for P and
\(s_x=B_xp_x\) for S. The separate benchmark is their signed
balance. There is an initially prepared positive-density family
\(G\) of joint donors inside the original product stock \(\Omega\).
Each carries \(Q\) distinct still-live marked vertices. Any one
such vertex has degree at most \(\Delta_1\le C|\Omega|/M\);
distinct ones have codegree at most \(\Delta_2\).
At most \(J=O(1)\) marked vertices are acquired per physical P
turn, and at most one relevant active ordinary vertex per S turn.
All total stage turns \(T\) satisfy \(T\Delta_2=o(|\Omega|)\).
Other ways of blocking a candidate, including strictly higher
cost dividers, have total incidence \(o(|\Omega|)\). The latter
two conditions hold in the fixed independent-bin stock whenever
\(T=N^{t+o(1)}\): \(\Delta_2\ll|\Omega|/(Mm_{\min})\) and every
strictly higher modeled projection has a fixed exponent gap.
Lower subfaces were already protected when \(G\) was selected.

The old specified-slot rule may be run at a *chosen* vertex \(v\),
not just the maximum original weight: its designated own-type box
through \(v\) has exposure at least \(s_v-e\). Its B corners
belong to a sufficiently fine value bucket of \(v\) (within factor
\(9/8\) suffices for the separation below), or one takes \(v\) and
charges the entire raw deficiency as an exception. Over the
adaptive sequence, all these ordinary bucket and raw errors sum
to \(o(M)\) in normalized exposure units. Arbitrarily small fixed
relative errors compared with the final constant also suffice.
This is the boxed-or-specified-singleton property, not the weaker
assertion that some globally good dedicated box always exists.
The original signed worker must pay its own frontier and pending
bans. When the chosen type is outside the marked family, its
designated box contains no marked vertex, by distinct-bin support
and equality of ordinary costs. Opportunistic extra marked wins of
the actual maximal multiple are allowed and scored separately.

Suppose throughout this frozen stage \(a\le p_x\le A\) on all marked
vertices carried by \(G\), and \(B_x\le B\) for marked types. No
upper bound on other vertices is required. If
\[
 K=1+\lceil\log_2(A/a)\rceil,\qquad Q\ge 4BK ,
\]
there is a strictly positive improvement over the entire original
weighted benchmark, of order \(M\) at fixed parameters.

**Proof.** In each candidate at least \(q=\lceil Q/K\rceil\)
vertices have \(p_x\) in one dyadic tier. Keep a fixed tier
\([\tau,2\tau)\) and a subfamily \(G_0\) of at least \(|G|/K\)
with this property, breaking ties deterministically. Denote all
marked vertices in this tier by \(R\), *globally*, not separately
per candidate. Reserve their live status. All other projected
vertices are guards: they may be P-owned or live, but never S-hit.
Say a candidate is viable until S hits any of its vertices or P
takes one of its reserved ones. Give a viable candidate value
\(2^{-k}\) for its \(k\) as-yet-unclaimed guards, zero otherwise.
Let \(\Phi\) be the sum of values. Initially
\(\Phi_0\ge2^{-Q}|G|/K\). For a live \(x\), let \(g_x\) be the
sum of current values of viable candidates containing it, zero for
nonprojections. An S hit on \(x\) loses \(g_x\); a P hit gains
\(g_x\) on a guard and loses \(g_x\) on a reserved vertex. Each
\(g_x\le\Delta_1\); the upward change in a distinct live \(g_y\)
per newly protected guard is at most \(\Delta_2\).

Set \(\lambda=\tau M/(8C|\Omega|)\). Play for the combined balance
\[
  \sum_{\rm P}p_x-\sum_{\rm S}s_x+\lambda\Phi .
\]
Before each pair choose a currently live maximizer \(v\) of
\(s_v+\lambda g_v\), across all ordinary types.

* If the maximum exceeds \(3B\tau\), \(v\) is not reserved. Request
  its original dedicated box through \(v\). Its own-type exposure
  pays \(s_v-e\). A marked own-type box chosen this far above
  the tier has no reserved corners: \(s_v>3B\tau-\tau/8\)
  implies \(p_v>(3-1/8)\tau\) when \(B_v\le B\), and the entire
  narrow bucket is above \(2\tau\). An outside own-type box contains
  no marked projection. In a singleton exception, \(v\) is still
  taken. Put \(v\) first in the order of simultaneous P updates:
  it earns \(\lambda g_v\) if it is a guard, and \(g_v=0\) if not
  projected. Other guard updates are nonnegative. Each accidental
  reserved hit of the actual multiple loses at most
  \(\lambda\Delta_1\le\tau/8\) but earns at least \(\tau\), **on
  top of** the designated own-type box. Thus the combined P
  increment pays the previous maximum minus \(e\).
* Otherwise choose any viable joint donor. A guard already P-down
  does not block its request; all its reserved vertices remain
  live. It wins at least \(q\) reserved vertices. Every new such
  win nets at least \(7\tau/8\) in the combined balance, all
  other P contributions being nonnegative. Hence this P move pays
  at least \(7q\tau/8>3B\tau\).

The following S move pays at most the pre-P maximum plus
\(\lambda J\Delta_2\), since a previously P-acquired vertex is not
live and only distinct guard hits can increase its marginal.
Deleting candidates for the separately bounded physical higher
blocks costs \(o(\lambda|\Omega|)\) altogether. At the exhaustion
of this viable stock, or at the end of the ordinary stage when R
has been disposed of, \(\Phi=0\). After exhaustion return to the
ordinary strategy. Thus the actual exposure gain is at least
\[
    \lambda\Phi_0-o(M)
       \ \ge\ \frac{\tau M}{8C K}\,2^{-Q}
                    \frac{|G|}{|\Omega|}-o(M)>0 .
\]
The first or last unmatched turn is charged to the existing raw
endpoint error; it must be negligible at the asserted scale.

The huge constant loss \(2^{-Q}\) is on the **size of the bonus**,
not in the condition on \(A/a\). In particular, \(Q/B\) exponential
in rank can overcome any polynomial-in-rank *log spread*. No
unconditional comparability follows from the original empty-board
unit payoff, and no promise of an arbitrarily large bonus is made.
