# Hour 2: a true nonnested bound, an optional pair, and a coatom obstruction

**Audited true minimax bound:** both starters satisfy
\(\displaystyle L,L_S\gg n/(\log n)^{24/35}\).
See the [overlapping-cover proof](round-02-overlap.md) and its
[first verification checkpoint](round-02-checkpoint.md).

**Paired openings now enter the same asymptotic family.**
The [optional-dimer construction](round-02-optional-dimer.md)
allows an ordinary one-high root or two near-square prime labels at
the same suffix. It guards mixed divisors in staggered one-label
subgames, uses a matching draft, and halves only once on the common
pool of ordinary and full-pair children. It does not fix a pattern
in advance or pay for choosing a mode at every node. The additional
positive kernel strictly increases the pressure above the
*optimized ordinary-only operator at the same parameters*.
No new rounded exponent is claimed. There is a real limitation:
the present fixed ordinary-plus-dimer menu has tilted mass
\(\le23800161/25600000+1/80000<1\) at gain \(1/3\), so this menu
cannot by itself reach exponent \(2/3\). This last conclusion is
about a lower-bound certificate, not an upper bound on the game.

**Independent finite results.** With arbitrary weighted edge scores,
two-label claims against one deletion force \(1/3\), sharp already
on a [three-prime integer board](round-02-edge-draft.md).
The [separate guarded vertex draft](round-02-paired-draft.md)
gives \(2/3\) on a complete cluster and \(5/8\) on a balanced matching.
Those are different payoffs.

**Flexible sparse packs:** [the reservoir audit](round-02-reservoir.md)
shows how a superlinear number of templates and adaptive matching can
preserve intersections across any fixed number of *clean* prior
contexts. It also gives actual arithmetic counterexamples to using
the result without that condition. On \(n=4{,}000{,}000\), each
prefix-only guard \(2Fpq\) at \(F=101\) can be answered by the legal
opposite-coatom blocker \(Gpq,\ G=103\); all 15 \(FGpq\) continuations
die. Merely increasing the number of templates does not defeat this
one-for-one response. It does not rule out direct joint guards.

**Verification boundary.** The \(24/35\) result passed a separate blind
audit. The optional-dimer proof and its strict pressure comparison
were checked independently within M3; no full-game exact exponent
or Lean formalization is asserted. `check_dimer_game.py` executed
eight one-dimer-node schedules on 940 actual prime-product targets,
including 62 real paired opener proposals, 480 full-pair and 26
ordinary child openings. `check_dimer.py` covered repeated dimers
on a separate modeled coprime-atom tree (not full prime-board minimax),
160 exact debt transitions and 5,184 matching/intersection cases.
`check_edge_draft.py` solved 1,093 finite graph games, checked 4,948
adversarial weighted states and all 1,599 first moves in the sharp
arithmetic triangle. `check_reservoir.py` checks three actual-board
obstructions and 11,259 two-matching witnesses.

**Hour 2 clock:** 03:58:49–04:46:21 UTC = 47m32s. Theory/design/proof
25m14s; empirical coding/replays 12m44s; audit/reporting 9m34s;
Lean 0m00s. After the earlier checkpoint at 04:16:52, the 29m29s
split was 15m46s theory, 6m56s empirical and 6m47s audit. Empirical
intervals: 04:21:20–04:22:00, 04:23:18–04:24:00, 04:25:57–04:26:46,
04:28:39–04:29:27, 04:35:25–04:37:20, 04:42:47–04:43:40,
04:44:33–04:45:42. Audit intervals: 04:16:52–04:18:35,
04:24:00–04:24:16, 04:32:17–04:34:18, 04:39:34–04:40:51,
04:41:56–04:42:47, 04:45:42–04:46:21. Concurrent runs are not
added as extra elapsed time.
