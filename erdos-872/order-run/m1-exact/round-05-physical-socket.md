# The fixed-cutoff two-channel prephase: a rowwise weighted near primitive

This gives the physical near service for a proposed extension of
[the audited triangular engine](https://github.com/xa8zz/erdos-harness/blob/a5b45a1/erdos-872/order-run/m3-lower/round-05-cutoff-game.md).
It uses the preceding [affine packet construction](round-05-affine-packets.md).
The distinction between its finite game statement and a complete
opening-exponent theorem, which also needs signed recursive
accounting, is important.

Fix a macro entry with local log budget \(X\), residual digits
\(u\le U<1/2\) and an outer interface separator \(R\). At each
omission prephase let \(Y\) be the residual log budget after its
already chosen genuine high prefix. Given a candidate support
with smallest bin of log \(z\), larger fixed labels \(f\) and
single-pivot capacity \(b_f\), use these two classifications:

* **Scored skinny:** request the exact \(b_f\)-clone rule when
  \(Y/z\le C\), and the globally aligned ordinary dyadic group rule
  when \(Y/z>C\). Thus a scored near clone has size at most
  \(K=\lceil C\rceil\).
* **Unscored packet guards** after those skinny decisions: for
  each feasible \(k=2,\ldots,K\), use single-packet discrepancy
  when \(Y/z\le C_2\), and aligned dyadic groups of \(k\)-packets
  on their affine line when \(Y/z>C_2\). Take \(C_2\gg C\).

This is a *physical* classification, not a private rank assigned
by each supported terminal. The actual high support determines
the omission node: any remaining prime above half the current log
budget names the unique next high; otherwise the requested
support omits it. A proper subrow containing the same pivot is
at a node with at least the current \(Y\). Consequently the far
rows are downward closed for each channel. In every row omitting
the next genuine high, \(b_f\gg_U Y/z\) when \(Y/z\) is large.
Capacities and classifications use conservative fine-bin endpoints,
excluding prescribed jump surfaces as in the audited engine.

All subnodes of this macro use the **same** affine system for
each pivot bin, chosen at its entry, not different systems for
different high contexts. Earlier macros need ordinary dyadic
mixed windows on low pivots. Every previously omitted high is at
least \(R X\) in size. Hence its old low cell can have width
\(\gg R X/z\) irrespective of its other fixed labels. Use a
common aligned power-of-four external subcell \(q_z^2\) there,
with \(q_z\gg\sqrt{R X/z}\), choosing powers of 2 to define the
affine fields. Actual requests use one square. An earlier macro
generator missing a chosen high cannot newly interdict such a
request: all its attacking pivots in a viable packet lie together
in the old physical cell, or one of its skinny witnesses carries
the previously recorded ban. Requests with a smaller low pivot
use at most one label of any high bin as in the original engine.

## Physical stages and per-labelled-row discrepancy

The cardinality priority of \(fH\) is that of \(fx\), **not**
that of an arbitrary arithmetic \(k\)-set. Its packet channel
has \(M_k\gg_K m q_z\) slots per row of \(m\) pivot labels. A
full-support S move with at least two pivot labels names one
affine line and so one possible \(k\)-channel; inside that line
it names at most one individual packet if it divides one. A
single-pivot S move on a not-yet-resolved skinny is a genuine
skinny hit; it cannot interdict an eligible \(fH\) after the
required \(fx\)'s are down. S with a still-lower prime cannot
divide a pure packet request. Conversely a repeated *high*
generator cannot divide any mixed low-window request, whose
high coordinates are all skinny. Earlier projections that omit
a high are paid by their recorded skinny holes or protected-packet
test, not charged anew to each active descendant.

On a premature packet-channel hit before its own \(f\) skinny
row closes, advance that particular row's skinny policy. Thus
at most \(m+1\) such early packet hits can accrue per labelled
row after its activation, even if S concentrates there. Wins
of several skinnies can start several mixed queues, but only one
S action follows a real move; a repeated-high attack does not
also need a low-queue reply. Once skinnies are resolved, answer
in the addressed packet channel, and serve unstarted work when
free. A far line-group hit charges its own packet proxy and
closes the relevant group. Its deterministic *new* per-row
missing fraction, conditional on endpoint and proper packet
eligibility, is bounded by
\[
                   O_K(1/b_f+1/q_z).
\]
Indeed \(\lfloor q_z/k\rfloor\) packets per line give the usual
dyadic width price at most \(4k/b_f\), plus at most \(2k/q_z\)
for the last group. The \(m+1\) prehits give \(O_K(1/q_z)\).
Downward closure means that every proper full-line union it needs
was stored on an earlier **far** row, in a dyadic refinement
compatible with this one. This guards pairs that cross packet
boundaries, not only the individual constituent packets.

Before activation an early-direct hit can instead record one
actual attacking skinny, as in the audited rolling frontier.
Future endpoint-viable packets do not contain that prohibition.
All new packet steps add only a fixed factor \(O_{\tau,R,K}(1)\)
to the census of each supported skinny microtype at fixed cutoff,
since \(q_z=O_{\tau,R}(1)\). The existing proper-coatom and
first-differing-majority gaps still separate the dependencies.
Equivalently let a job of log cost \(s\) be ready once every job
of cost at most \(s-G\) is done, for \(0<G<c_U\tau X\) below
the gap between two distinct skinny subset sums of a supported
target. On an inactive hit consume a distinct outstanding
predecessor/frontier item of cost at most \(s-G\) and record a
skinny. At fixed cutoff the \(O_{\tau,R,K}(1)\) packet multiplier
does not affect the strict raw-mass gap. In particular an early
concentrated hit to one row is *not* assumed negligible separately
in that row for all future live tests: it is a paid skinny no
viable test may use.

For an intermediate concrete labelled row \(h\), run the one-slot
half-discrepancy strategy on its \(M_k\) packet positions, with
the following tests chosen **after** all its relevant earlier-cost
rows have closed. Test \(H\subseteq V\) for every \(V\) of the
original \(m\) pivot labels. Intersect with the frozen packet
status sets of any list of earlier concrete high rows that could
occur in one full target. This includes unrelated *labelled*
rows, not just a projection determined by \(h\). Their values
are known at this stage, so their number of choices, not the
number of possible counterfactual histories, enters the log test
count. It is at most
\[
                O(m)+O_\tau(\log N).
\]
At fixed \(\tau\) there are only finitely many subsets per
completion and at most \(N^{O_\tau(1)}\) labelled choices per
subset. The same holds after intersecting any of them. For
relevant distinct masks of a common target the earlier-cost row
has already finished, by majority separation and the frontier;
an unavailable unprocessed coatom is not presumed protected.
After its skinny phase, a full admitted hit loses at most one
eligible \(hH\), and P can claim one in this **same concrete row**.
The exponential-price proof therefore guarantees in every such
test at least half its eligible packet count, up to
\((o_N(1)+O_K(q_z^{-1/2}))M_k\), including same-row prehits.
No ideal discrepancy on an arbitrary adaptive cylinder is claimed.

## Every viable large set in each future near row has a real clone

Fix a scored near row \(f\) and *any* set \(V\) of \(\ge\delta m\)
live, target-viable \(fx\)'s in it. Require the usual proper
skinny projections down and a supporting original completion
avoiding paid prohibitions for each proposed skinny. These
completions need not agree. Let \(k=b_f\). First collect packets
all of whose \(k\) endpoints belong to \(V\): a positive fraction
\(c(K,\delta)\) of the \(k\)-channel by the affine construction.
Intersect with the proper remote \(hH\) guards for the intended
fixed higher tuple. Whenever \(H\subset V\), its relevant
individual \(hx\) endpoints were down. Loss of an otherwise
eligible remote packet can be assigned to the first omitted
proper row at which a **new** proxy was recorded. The preceding
per-row bound and the cutoff summation make the combined remote
loss less than \(c(K,\delta)/4\) on the admitted profiles.

Now impose the proper intermediate rows *in increasing cost*.
At each row the set to be tested is \(H\subset V\) intersected
with the actual previously settled row sets, exactly one of
its discrepancy tests. Although \(V\) was chosen later, the
estimate was simultaneous in all \(V\). The eligible condition
is 1 on this set: all proper packet projections occurred earlier
and all skinny endpoints come from \(V\). At most
\(s_2=O_{C_2,U}(1)\) intermediates need be imposed, since
\(Y/z\le C_2\) permits only a constant number of canonical
digits before the pivot. The remaining fraction is
\[
       \ge 2^{-s_2}(3c(K,\delta)/4)-O_{K,s_2}(q_z^{-1/2})-o_N(1).
\]
Choose the entry separator AFTER \(C_2\) so the latter errors
and the \(O_K(1/q_z)\) direct full-\(f\) packet losses during
this row's skinny phase leave it positive. Every surviving
packet is a genuine legal \(fH\): a proper high S support with
two of its pivot labels would divide a stored \(hH\); one
pivot is covered by the live skinny test; full-row hostile
packet hits were excluded. P can take \(k\) slots from any such
\(V\). The critical order of parameters is
\(C,K,\delta\), then \(C_2\), then \(R\), then \(\tau\), then
the arithmetic cutoff. Remote loss is paid *before* the
intermediate halvings. No parameter is chosen in a circle.

Thus with fixed nonnegative stakes on current skinnies of this
specific row, greedy top-\(\lceil\delta m\rceil\) service yields
\(k/(k+1)\) of its initial viable stake up to
\(O((\delta m+k+1)\max w)\), by threshold integration. An S
threat to an unopened mixed continuation can be treated as a
single lost skinny; signed row stakes must be clipped/priced in
the outer ledger, not declared bin-stable here. The prephase
works for every row; it does not assert that the resultant
winner set has ideal intersection with *every* possible future
test.

## Deterministic hybrid sign and simultaneous physical tail

`hybrid_pivot_sign.py` gives a rational all-rank sign for both
the distance and scale versions of the hybrid. With \(U=.495\),
retain exact prices for first omissions in the last \(L=2000\)
predecessors and cap their clone sizes at \(C=2^{2030}\).
For more distant masks the total dyadic price at one pivot is
bounded by
\[
             t_L=(2U)^{L+1}/[(1-U)(1-2U)] .
\]
There are \(2^{l-1}\) masks at distance \(l\), each with dyadic
price at most \(2U^l/(1-U)\). The capped recent product loses at
most a further factor \(1-(2^L-1)/(C+1)\). Hence replacing the
remote product by **one minus the sum of its dyadic prices**
preserves at least \((1-t_L)(1-(2^L-1)/(C+1))\) times the full
single-pivot price at every level. In the physical scale rule
above, a distant-by-scale mask in the first \(L\) positions
costs at most \(2/[(1-U)C]\); add at most
\(2(2^L-1)/[(1-U)C]\) to \(t_L\) and all actually scored
near capacities already fit \(C\). Both signs multiply the
certified \(2.008921267435\) from
[the Gibbs proof](round-04-single-pressure.md) by these
directed rational factors. Neither requires a particle estimate.

For packet loss with \(k\le K\), first choose \(C_2\) so
the remote \(O_K(\sum_h1/b_h)\) is arbitrarily small by the
same summable-tail argument. The remaining per-pivot \(q_z\)
cost is \(O_K(2^i/q_z)\). Under the two-sided stationary iid
Gibbs law \(\mathbb E\sum_i2^i\sqrt{z_i/X}<5.1\). Restrict
that sum by a sufficiently large fixed constant, costing
arbitrarily small probability by Markov, then pay it with a
large fixed \(\sqrt R\). This controls **every** tested pivot's
remote-packet fraction in one block.

The effective stationary log pivot factor differs from the
all-single-pivot one by at most the fixed tail budget in the
unfavorable direction. In particular
\(\mathbb E\log(2u/g_{\rm eff})<-2\): use
\(\log(2U)<0,\ \mathbb E\log(u/U)=-8/3\); the script bounds
\(\mathbb E[-\log g_{\rm eff}]<2/3\). Products at finite
starting boundaries only omit unfavorable older masks.
Negative ergodic log drift makes the forward price series
finite almost surely; the reverse-end series is tight at each
fixed length by stationarity of the two-sided history. Combine
fixed high-probability quantiles for both with the simultaneous
packet-tail event and the positive path surplus. On a suitably
large fixed length retain one of \(O(D)\) fixed-width residual
slabs, then append one sufficiently small digit to secure a
common high/low separator and kill the end debt, as in the
audited sewing. These are analytic/physical inputs to the
proposed hybrid; the full weighted completion recursion must
track its finite recent masks and its low prebook consistently
before inferring a new integer-game exponent.
