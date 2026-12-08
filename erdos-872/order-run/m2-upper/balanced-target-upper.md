# A true \(2/3\) upper on M3's designated family, not on the full game

Use the precise family of the [balanced-packet program at `011b014`](https://github.com/xa8zz/erdos-harness/blob/011b014/erdos-872/order-run/m3-lower/round-01-renewal.md).
For either starter and **any** Prolonger, Shortener can hold the number
of actual selections from that target family to \(O(n/\log^{2/3} n)\).
For M3's particular scheduler this also bounds the length *until its
prescribed program finishes*. It does not cap a subsequent unrestricted
fallback or say this is its sharp exponent.

## A single small-prime bank followed by a high-prime draft

A node fixes a suffix \(s\) with residual \(x=n/s\), with \(h\)
unfinished primes. The fixed separation \(G>2\) and the dyadic target
shell give a fixed \(\gamma<1/2\) such that the next prime is
\(>x^{1-\gamma}\) and the product of all lower primes is \(\le x^\gamma\)
at all sufficiently large nodes; at the root the small product is
\(n^{o(1)}\). Every unfinished prime is at least
\(Y=\exp((\log n)^\delta)\), except the still larger final prime.
For \(h=1\) charge *all* remaining targets: a Shortener selection of
the last prime would itself score a target. This costs only a constant
factor, not one per step.

For \(h\ge2\) sweep the union of all proposed lower primes of positive
targets, assigning resource \(a_p=\log p/\log x\). Weight a tag's
continuation by \(g_t/(1+\sum_{p\in E_t}a_p)\), with \(0\le g_t\le1\)
its already-computed deeper price, \(E_t\) its as-yet-live lower prime
slots. Start by billing the full initial set, handle at most two local
opening preemptions below. Play the live prime of largest discounted
incidence. On a harmful Prolonger multiple the relative price increase
of each surviving tag is at most the sum of its newly preempted
resources: \((1+A)/(1+A-v)\le1+v\). Since \(\sum_{p\mid y}a_p\le1\),
the preceding greedy choice pays the aggregate rise. An upset erasure
or an actual selected divisor kills its target entirely. Every
unpaired opening costs \(O(x/Y)\), bounding the incidence of each
prime by \(x/p\) and using the same unit budget.

Discard any high-child cone touched during these \(O(x^\gamma)\)
Shortener turns; each contains \(\le x^\gamma\) integers. Then
weighted-half-draft the virgin high-child primes (one P multiple can
enter only one such cone). Price a child by its *currently live* tags,
not its original full mass. No worker move here is itself a designated
target: a nonterminal child still has another factor at least \(Y\),
and all lower prime worker moves are smaller still. Every surviving
child gets its local strategy with at most two opening moves, projecting
external play to upset erasures as in R179/A2; the unmatched draft
cost is at most \(x^\gamma\). These steps are valid on every initial
local downset. Thus the factor at a nonleaf node is
\[
       \frac{1}{2(1+\sum_{i<h}\log p_i/\log x)} .
\]
All local errors, without *any* recursive discount, sum to
\(O(n(1+\log n)(Y^{-(1-2\gamma)}+Y^{-1}))=o(n/\log n)\).
Indeed use \(x\ge Y\), \(x^{2\gamma}\le x/Y^{1-2\gamma}\) and
\(\sum_s x\le n(1+\log n)\) over distinct positive suffix products.
M3 uses one fixed rank per \(n\); allowing all ranks for the final
arithmetic *upper count* does not duplicate nodes in this lemma.

The controlled M3 program itself has only \(o(n/\log n)\) **non-target
P moves**. At each positive nonterminal suffix it makes one opener
and at most \(O(x^\gamma)\) actual prephase proposals: each positive
cell has a distinct lower skinny projection integer \(\le x^\gamma\)
(unique prime bins, pivot block determined by the other factors and its
bin). Virtual claims take no turn. Sum this as above. Opposing turns
count at most one per Prolonger turn plus one. This is exactly where the
upper on target count transfers to those prescribed plies—and where it
stops.

## A positive one-variable transfer

Write \(s_i=\log A(p_i)\) in M3's fine bins, \(S_j=\sum_{i\le j}s_i\).
In its weight/debt coordinates the next step satisfies
\[
   t=z_j s_j/s_{j+1},\quad v(t)=1/2-Kt/4,\quad
   z_{j+1}=(1+t)/v(t),\quad a\le t\le T<1 .
\]
Use the new state \(A_j=S_j/(z_j s_j)\), \(A_1=1/2\). A step gives
\[
  A'=(1+At)v(t)/(1+t),\quad
  h(A,t)=(1+At)/(2+4At),\quad
  e^{-d(t)}=t v(t)/(1+t).
\]
Here \(S_j/s_{j+1}=At\), hence \(S_j/S_{j+1}=At/(1+At)\), which
gives exactly the joint sweep/draft factor \(h\). The actual residual
log differs from \(S_{j+1}\) by \(O(1+k\log(1+\eta))\) by the shell;
over \(k=O(\log\log n)\) levels the multiplicative rounding error is
\(1+o(1)\) since all \(s_i\ge\log Y\). The outermost large-prime and
bottom switches contribute at most fixed constants. All states lie in
\([0,1/2]\).

At \(b=1/3\) test \(f(A)=1-3A/20>0\) on
\[
    {\cal K}_b f(A)=\int_a^T h(A,t)\, e^{-bd(t)} f(A')\,dt/t .
\]
`target_renewal.py` certifies \(\max {\cal K}_b f/f\le
987836767/10^9<1\) on the whole state interval. Enlarge the integration
to \([0,1]\), upper-bound \(v\) by using \(K=7/5<1/\log 2\); this
upper substitution is legitimate **on the product** because
\(v^b[1-(3/20)Cv]\) increases for \(0\le C,v\le1,\ v\le1/2\).
Put \(u=t^{1/3}\). The factor \(h\) decreases in \(At\), and
\((1+At)v(t)/(1+t)\) decreases in \(t\) for fixed \(0\le A\le1/2\).
The 256-by-64 rational cells enclose the remaining positive factors
in the indicated directions, including an exact upward cube root.

For the actual *fixed* compact \([a,T]\), Mertens in the coordinate
\(\log\log A(p)\) gives a uniform \(o(1)\) discrepancy for these
translated bounded-variation kernels, exactly as in M3's lower proof;
upper bounds need not trim the discarded primes. For \(n\) large the
distance-discounted reciprocal sum thus contracts on \(f\) by a
uniform factor \(<1\). Sum a geometric series over all lengths. The
allowed coordinate \(\log(s_jz_j)\) is at most \((1-\delta)\log\log
n+O(1)\); cancelling distance discount costs at most \(O(\log^b n)\).
M3's first log-prime window has bounded harmonic mass (even the larger
full first interval is harmless with the retained initial-coordinate
discount by partial summation). Each resulting small product \(m=n^{o(1)}\)
admits \(O(n/(m\log n))\) final primes \(q\). This proves the claimed
upper. A numerical eigenvalue interpolation gives \(1-b\simeq.6711\)
for the *enlarged limiting bank* at \(K\to1/\log2,T\to1\); it is not a
certified critical exponent and not a lower bound.

**Why the family restriction cannot just be dropped.** On unrestricted
pure-prime paths the same bank is \(1/[2(1+u)]\) for quotient ratio
\(u\). Its unhalved one-step pressure is
\(\int_0^{1/2}u^{-c}/(1-u^2)\,du
=\sum_{j\ge0}2^{-(1-c+2j)}/(1-c+2j)\), equal to 2 already at
\(c\simeq.6021595\). At \(c=.63\) it is about 2.18634. The better
M3-family answer comes from **its admissibility/debt path law**,
not from accidentally strengthening the local price on every prime
profile. The [universal static wall](static-wall-5-8.md) goes further.
