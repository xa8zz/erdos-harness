# Virtual packet guards in a real affine-line reserve

**Scope.** A single-pivot physical guard construction for a fixed
transverse high block; it separates the number of *near price types*
from the number of *packet-protection* types. This is not a completed
macro Bellman inequality or a new opening exponent. Its purpose is to
let several adjacent contexts use a weight-chosen \(k\)-set of pivots
without requiring the pivots to belong to the same remote **skinny**
group. That distinction matters: partitioning pivots into disjoint
small groups alone cannot hit every dense adaptive pivot subset.

## Physical containers, not independent coupons

Fix a small tolerance \(\delta>0\), a finite maximum exact clone
size \(K\), and a pivot bin of \(m\) labels. Suppose the earlier
macro boundary allows arbitrary subsets within aligned pivot cells
of size at least \(L\). Choose a prime power \(q\) and partition each
old cell into \(q^2\)-squares, discarding its final \(<q^2\) labels.
One can use the largest power of 2 with \(q^2\le\epsilon L\) to
make this loss \(\le\epsilon\); aligned dyadic external cells can
instead be tiled exactly by a common power-of-four divisor. Identify
each square with \(\mathbb F_q^2\). Split its \(q+1\) directions
between \(k=2,\dots,K\) using \(\gg q/K\) directions of each kind.
In every direction partition into its \(q\) parallel lines. For a
\(k\)-line, permute its labels and partition into disjoint \(k\)-sets
\(H\), discarding a final \(<k\) labels on that line only.

* Any **two actual pivot factors** identify exactly one line in a
  square, hence at most one \(k\)-channel. P's joint requests use
  labels in one line. A spoiler across different squares cannot
  divide one of them. Within the line a single-packet request
  containing both factors also identifies at most one \(H\).
* There are \(M_k\gg_K mq\) \(k\)-packets in total. The permutations
  can be chosen so that every set containing \(\delta m\) labels
  contains \(\gg_{K,\delta} M_k\) whole \(k\)-packets. In one square
  of density at least \(\delta/2\), the mean intersection of a
  \(k\)-line with that set is at least \(\delta q/2\), since each
  chosen slope partitions the square. Convexity of
  \(\binom{x}{k}\) on the nonnegative integers bounds the expected
  internal packet fraction below by \((\delta/4)^k\) for large \(q\).
  A swap in one line permutation changes the count by at most two.
  Exposing the independent permutations gives a
  \(\exp[-c_{K,\delta} q^3]\) lower-tail bound by bounded differences
  for random permutations. Union-bound over \(2^{q^2}\) label sets
  and the finitely many channels; each equal-size square can reuse
  the same good template. A positive fraction of all squares has
  the required local density. The same argument by conditioning on
  high rows applies to a dense family of skinny row/pivot slots.

The high redundancy \(M_k/m\gg_Kq\), **and** uniqueness of the
line struck by a nonsingleton guard, are the useful features.
Neither holds automatically for an arbitrary overlapping pack list.

## Two capacity thresholds

At a fixed support \(f\) of distinct larger high labels let \(b_f\)
be the largest number of these pivots that physically fit with \(f\).
The physical decision can depend on this integer, **not** on an
individual target's first omitted index: a shared slot can have
different omission indices in different completions.

Use exact near-skinny service where \(b_f\le K\), and an existing
aligned skinny rule otherwise. After resolving skinny \(fx\),
process unscored \(fH\) slots of each feasible \(k\)-channel
(\(k\le b_f\)). Introduce a larger finite cutoff \(K_2\ge K\).
For \(b_f>K_2\), store *unions of packets* in aligned dyadic groups
along each line's packet list. The number of grouped packets fits
\(\lfloor b_f/k\rfloor\) (a one-ghost group is optional). For
\(b_f\le K_2\), take only individual packets in the discrepancy
rule below. A proper high subface of a far support has **larger**
capacity and is itself far; no near-to-far reverse transition is
required. A tested packet must have every required skinny \(fx\)
already down; a packet with a genuinely dead endpoint is not a
promised win.

For a far \(f\), any real S divisor of a proposed union involving
zero or one pivot divides an already-protected skinny. With two or
more pivots it belongs to one line. If it uses the full fixed support
\(f\), forbid one packet containing an attacking pivot in the relevant
dyadic line group. Reply at that unfinished group, covering the other
eligible packets, or cover a group when free. If its high support
is proper \(h\subsetneq f\), the later aligned line group lies inside
the earlier \(h\) group because the capacity only decreased. Every
one of its eligible participating packets was jointly in the prior
actual union; otherwise one of the earlier packet proxies already
excludes it. Thus later proper-support guards cannot spoil the
relevant union. These are actual integer carriers, not estimates
from their separate packet memberships.

There are at most \(O_K(1/b_f+1/q) M_k\) such groups per \(f\)
row (rounding, channel fractions and the line ends fit these constants).
This is a bound on **new** omitted packets *conditional* on all their
skinny endpoints and proper packet guards. An early same-row
single-packet prehit before the skinny phase closes must also be
counted. For a far skinny row with at most \(m\) service turns,
responding there to a premature packet threat adds at most \(m+1
=O_K(M_k/q)\) such proxies; previous completed lower physical
cost stages contribute their usual separate negligible direct
prehits in a fixed generic window. The other setup moves have
fixed multiplicative overhead at fixed cutoff and external scale:
\(q\) is finite before the arithmetic board tends to infinity.

## Why endpoint tests on redundant packets are cheap

For a near or intermediate \(fH\) slot require its skinny endpoints
and proper \(hH\)'s down. If \(h=f\), a legal nonsingleton pivot
generator attacks at most one such eligible packet slot (line and
packet uniqueness). If \(h\ne f\), a guard inside one prospective
packet would divide the earlier stored \(hH\). Hence the ordinary
single-slot exponential-price argument applies on the packet slots.

With \(N_f=\prod_i m_i\) labelled fixed rows, allow the usual
cylinder tests omitting one high coordinate, *plus* arbitrary tests
on **all the high coordinates and one exposed pivot endpoint**
\(\pi_j(H)\), \(1\le j\le k\). Glue all factors of each kind into
one arbitrary Boolean function. The logarithm of the number of
resulting conjunction tests, divided by \(N_f M_k\), is
\[
       O_K\left(\sum_{\text{high }i}1/m_i+k m/M_k\right)
       =o_N(1)+O_K(1/q).
\]
Consequently P's half-of-eligible discrepancy error is
\(o_N(1)+O_K(q^{-1/2})\), in normalized mass before other finite
peelings. A fixed row test is not an arbitrary subset of
packets with every high coordinate retained. Input tests seeing
one actual endpoint are affordable precisely because \(M_k\gg m\).

Consider a dense family \(V\) of desired live \(fx\) slots.
At positive density it has \(\gg_{K,\delta} N_f M_k\) packets whose
every skinny corner lies in \(V\). Insert the indicators for all
proper \(hH\) needed to legalize \(fH\). The **remote** indicators
can remain in place while peeling the nearer indicators in reverse
inclusion. Relative to a nearer face \(h'H\), any remaining remote
face has larger capacity \(>K_2\); it cannot contain \(h'\), so
it omits at least one high coordinate. Skinny-corner factors use
only \(\pi_j(H)\). Other incomparable/proper factors omit a high
coordinate as usual. Thus these are allowed tests. Substituting
half of eligible is legitimate because all needed proper \(hH\)
indicators and all required skinny corners are still present.
In particular the remote bad-packet union is subtracted from the
*raw positive packet density*, not from the tiny quantity obtained
after multiplying many halves. This order avoids a circular demand
that a geometric far tail beat \(2^{-2^D}\).

In a pure profile with residual digits bounded by \(U<1/2\), the
number of proper near/intermediate masks with \(b_h\le K_2\) is
bounded in terms of \(U,K_2\) alone: the first omitted index must
be within \(O_U(\log(2K_2))\) of the pivot. Peeling errors may
therefore use an immense but **fixed** \(q_0(K,K_2,\delta)\),
independent of the number of high levels in a later macro. Direct
full-\(f\) packet prehits during the actual \(fx\) stage again cost
at most \(O(N_f m)=O_K(N_f M_k/q)\) if a hit to this type services
its skinny phase. A full implementation over coincident physical
microtype stages needs to keep this attribution and the prior
mixed-window book; these clauses do not assert that attribution
for arbitrary overlapping schedules.

## Summing the far loss

For the \(i\)-th pivot after a macro begins, let its normalized log
be \(z_i/X\). Far packet loss has two parts. The sum of \(1/b_h\)
over masks with \(b_h>K_2\) tends to zero **pointwise uniformly**
as \(K_2\to\infty\) since at predecessor distance \(l\) it is at
most \(2^{l-1}\min(1/K_2,C_UU^l)\). This also explains why a
physical capacity cutoff can select the recent offers. The line-cap
part is at most \(O_K(2^i/q_i)\). A fixed entry separator \(R\)
can give external dyadic cells \(L_i\gg R X/z_i\), hence
\(q_i\gg\sqrt{R X/z_i}\) after fixed trimming constants.
Under the [Gibbs witness](round-04-single-pressure.md),
\(z_i/X\le\prod_{j<i}u_j\), and
\[
  \mathbb E\sum_i 2^i\sqrt{z_i/X}
       \le 2\sum_{l\ge0}(2\mathbb E\sqrt u)^l<\infty .
\]
At \(c=5/8,\ U=.495\), \(2\mathbb E\sqrt u=
2\sqrt{.495}(3/8)/(3/8+1/2)<.604\). Markov thus costs a fixed
probability per block for this *simultaneous* line-cap bound, not
one probability per high level. A sufficiently large fixed \(R\)
is compatible with the stopped static block-surplus lemma.

**Improved row guarantee.** The chronological test argument in
[the continuation](round-05-physical-socket.md) gives the
stronger positive-density offer in *each* concrete fixed high row,
not just on average over high labels. The remaining joint is the
signed completion ledger: a weighted near guarantee is not
simultaneous ideal density in every adaptive future cylinder.

`affine_packets.py` exactly checks unique pair ownership across all
channels and nested line-group containment on small affine planes.
The density claim is the probabilistic proof above, not a fit to
these finite examples.
