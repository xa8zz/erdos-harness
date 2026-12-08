# Blind audit: M1 `792fdb0` passes, at fixed generic rank

**Verdict: PASS for both starters on the stated labelled, transverse
target family.** P and S respectively force the same limiting density
\(\prod_{\varnothing\ne S\subseteq[d]}b_S/(1+b_S)\). P may face arbitrary
S claims, including repeated-pool guards, and the upper bound lets
P choose arbitrary carriers. This is not a numerical improvement to
the unrestricted exponent. The dimension, costs, carrier shapes and
all strict cost gaps are fixed before \(N\to\infty\).

* **Actual-board stages.** An arbitrary legal (not necessarily maximal)
  P claim of one nontransverse face is allowed in the one-sided game.
  It takes just that face at its type; its other divisors are cheaper.
  The endpoint equivalence is required here, not an assumption that one
  can shrink a maximal move in the original comparable-deletion game.
  The enforcing player consumes at least one live current face per own
  turn, including a single arbitrary cleanup claim below the box-density
  threshold. Distinct costs then make the number of prior moves
  \(o(M_j)\). Every live current slot has all proper faces in D after
  the cheaper stages; no lower faces remain live. Thus S can take at
  most one eligible slot per turn. Slots already taken earlier cost
  \(o(M_j)\), not necessarily zero.
* **Uniform repeated-face protection.** For the ordered-cylinder count,
  the logarithm of the class size is
  \(O_j(M_j/\min_{i:j_i>0}m_i)=o(M_j)\). The unordered cost of any
  test is its average over the constant number of within-pool
  orderings; using only one fixed representative *would* be wrong.
  A maximum-incidence unit P claim decreases total price by
  \(\lambda\max_x\sum W_X g_X(x)\). After all prices decrease S's next
  single-hit increase cannot exceed this. Misses and one possible
  unmatched leading S hit are harmless. Every eligible slot before
  the stage ends is either down or a direct S hit; the log-potential
  bound is additive \(o(M_j)\) and holds simultaneously on all tests.
* **Reverse peeling.** Condition on the coordinates outside one
  repeated face \(f\). A remaining inserted factor either misses a
  coordinate of \(f\) or is the very factor being replaced; every
  strict superset was peeled first by inclusion. No H-corner can
  contain \(f\), since H-corners take one label per pool. Therefore
  the *product*, despite depending on the entire adaptive play, is
  an admissible cylinder. When replacing D by half eligibility,
  every proper repeated subface is still a guard factor; every
  proper transverse subface is a strict subface of some live
  H-corner and is already settled down. Hence eligibility is 1 on
  the surviving terms, without a spurious new independence assumption.
  Label diagonals are discarded at \(o(1)\) absolute cost; one must
  not condition the game itself on being collision-free. Successive
  Jensen cloning gives the initial \(\delta^{b_S}\) box density.
* **All of the actual U accounted for.** An S generator contained
  in the carrier either has lower cost (excluded by the preceding
  factors), is an equal-cost H-corner (live), or has higher cost.
  A prescribed higher-type face \(j'\) occurs in an injectively
  sampled carrier of type \(\beta\) with probability exactly
  \(\prod_i\binom{\beta_i}{j'_i}/M_{j'}\), zero for incompatible
  shapes. There are \(O(M_S)\) prior direct generators and finitely
  many types, so the union excludes \(o(1)\) of **all** boxes, even
  with adaptive guards. Subtract this only after the lower density
  bound, not as a conditional probability. The carrier cannot be
  in D either: it contains live corners. Exterior prime or power
  projection 1 is a no-credit move; the ordinary weighted downset
  coupling admits an arbitrary virtual substitute.
* **Price both ways.** The tracked set is frozen *at stage entry*:
  all prior transverse projections of a tracked target are down.
  A positive-weight present-type projection is consequently eligible
  unless already assigned. The latter exception carries at most
  \(o(M_S)\cdot M_*/M_S=o(M_*)\) weight. Lower quantiles: while the
  number above a threshold is at least \(\lceil\delta M_S\rceil\),
  every batch of \(b_S\) P captures lies above it, against at most
  one hit by S. Integrating the final threshold-count inequality
  loses \(O(\delta M_*)+o(M_*)\), since weights are at most
  \(M_*/M_S\). Upper: pair each P turn with the *previous* greatest
  still-live weight taken by S. The \(b_S\) current-type slots in
  any carrier cost at most \(b_S\) such weights; one unmatched first
  sweep costs \(o(M_*)\). S need not resolve repeated types in the
  upper: they cannot divide a transverse slot. Compose across a
  fixed number of stages, then send \(\delta\) to zero.

**Independent executable adversaries, `python hour3/audit_transverse.py`.**
518,554 labelled DP states, including arbitrary one-sided offstage
moves vs extreme-only moves on 2×2, 3×2 and 2×3 boards; the 3×3
extreme check returns (4,3) in 41,218 states. 744 nested-face box
tests peel \(2A+B,\ 2A+C,\ 2A\) with arbitrary masks and an explicit
supremum over all relevant ordered cylinder tests; 38,640 labelled
guard/box incidences check the exact dilution factor. All 2,711
adversarial paired-price updates on a four-label, 75-distinct-weight
test family passed, allowing misses, all initial eligibility sets and
both starters. Finally 10,472 threshold-count DPs include hostile
choice within the top quantile and unmatched starts. M1's own
executable also reproduced its stated sample and 500 weight checks.
