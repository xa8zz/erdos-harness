# M3 Hour 2: breaking the laminar barrier; guarded two-thirds

**True minimax.** The [overlap proof](round-02-overlap.md) gives both
starters \(L,L_S\gg n/(\log n)^{24/35}\). Its \(11/35\) gain exceeds
the previous certificate supremum: at this gain the new tilted row
minimum is at least \(482390727/482099200>1\), while the old limiting
integral is at most \(1372301794003/1408000000000<1\). Unlike nested
blocks, overlapping, alternately tagged windows need only contain some
future batch backwards. A suffix child consumes a known amount of
capacity. This purchases real width for the overlaps; a second small
tag prime prevents accidental same-support divisibility. No matching
upper bound or exact exponent is claimed.

**Conditional paired draft, independently useful.** The
[weighted pair lemma](round-02-paired-draft.md) gives \(2/3\) on a
fully compatible guarded label cluster, even if future two-label
composites can forbid individual pairs; a balanced matching gives
\(5/8\). The proof charges forbidden edges and handles forced turns in
already-open subgames. Its n=300 and 330 counterexamples show why a
common untreated divisor or already-forbidden pair cannot be ignored.
No unproved cluster guard is used in the \(24/35\) theorem.

**Checks.** `uv run --with sympy python check_overlap.py` verifies both
dual inequalities with integer comparisons, 5,120 exact state
transitions, 699,720 backward-containment cases, and six actual
two-tag integer schedules (1,536 targets; 5,330 two-window assignments,
18 compound bans, both colors played). These schedules are legality
probes, not numerical evidence for the actual exponent.
`python check_paired_draft.py` verifies 254,253 weighted complete and
45,516 matching states, plus all legal first Prolonger moves in the
two counterexamples. The single-tag regression suites and full-board
square-root hinge checks also passed. An independent audit checked
same-node and strict-descendant coverage separately and reproduced the
strict compact dual lower sum. No Lean result for the new theorem.

**Timing to this checkpoint:** 03:58:49–04:16:52 UTC = 18m03s.
Theory and proof 9m28s; empirical development/replays 5m48s; audit and
reporting 2m47s; Lean zero. Empirical intervals: 04:01:24–04:02:25,
04:04:06–04:05:36, 04:06:21–04:09:21, 04:09:43–04:10:00.
Audit intervals: 03:58:49–03:59:22, 04:03:09–04:03:24,
04:05:58–04:06:21, 04:09:21–04:09:43, 04:13:42–04:14:41,
04:16:37–04:16:52. Parallel test and auditor time is not added.
