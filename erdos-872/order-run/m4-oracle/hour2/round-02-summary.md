# Hour 2: a common starter exponent and the limits of core pricing

**Unconditional, not an exact order.** The true lengths with P and S
starting have ratio \((\log n)^{o(1)}\). Their normalized saving
exponents have identical liminf and limsup, and both reduce to
the one unweighted rooted Hanner mean. No limit or critical value
has been established. The exact optimal opening \(2\) applies to
the all-unit endpoint game, not to the original finite length.
See `round-02-starter-bridge.md`, commit `56a79a9` (independently
cross-audited by M1). `rough-retraction.md` extends the shadow to
any set of primes and permits stripping \(p\le(\log\log n)^{1+o(1)}\)
at exponent scale.

**Blind audits.** Both PASS, at `c7aea2d`: M1 `a508d66` (endpoint
monotonicity, initiative and the Hölder length bridge; independent
90,692 states and 133,184 extremal-history checks), and M3 `30c8136`
(both-starter \(n/\log^{24/35} n\) length lower bound, all 64
rational inequalities independently rebuilt; smallest sum
482390727/482099200, row 63). The favorable two-color guarded
draft figures are conditional, not globally charged.

**Exact finite data.**

* `endpoint-exact/`: exact threshold game for all \(2\le n\le216\)
  and 11 more boards through 245, 226 rows. At 240: (93,50); at
  245: (94,51). These are true endpoint minimax, not lengths.
  Replayed raw recursion on 187 boards / 230,834 states, the M1
  unrestricted recursion on 21, and the integer threshold on every
  stored row. Runs at 250 and 264 did not finish.
* `../poly-exact/minimal/`: forcing S always to choose a minimum
  leaves both full-board values unchanged through \(M=6\);
  \(M=7\) S-first is 52, P-first lies in [52,89]. A reachable
  \(M=4\) residual with prior minimal S moves has S-to-move values
  4 unrestricted and 6 minimal. Completed independent option
  replay: 295. Unresolved \(M=7\) P-searches and a supplemental
  3,400-second full certificate rerun timed out; no stronger result.
* `check_structural.py`, `frontier-*.csv`: in true raw boards the
  top two distinct degree tiers of non-clique S minima (plus free
  clique moves) fail first at 115, three tiers first at 145.
  At 30 even a locally optimal S minimum can lead to an optimal
  line needing a later nonminimum. Finite full-board agreement of
  min-only S is not local dominance.
* `means-and-freeze.md`: exact \(m_{24}=31/4,m_{36}=167/16,
  m_{48}=213/16\) on rooted arithmetic boards and all 252 core
  downsets through 12. 1,420 independent sum checks; 448 two-start
  equalities pin exact means. \(\Phi\) is not submodular (explicit
  positive mixed difference \(1/8\)). Hanner need not equal the
  fair random-turn value even on the entire all-unit squarefree
  knapsack for \(p>100,n=12317\): \(m=1459/4,\ R=11671/32\),
  gap \(1/32\). This excludes an exact shortcut, not common
  asymptotics.

**Empirical mechanisms, not minimax.**

* `core-freeze/`, `phi-*.csv`: 72 matched force/control pairs at
  the nominal positive \(Y\) (2,5,12) changed no move. Across the
  nine sizes raw/raw endpoint slopes .774 P and .692 S are exactly
  the control slopes, not independent evidence for freezing. The
  only sensitivity intervention at \(Y=48,n=10^7\) cost S 4,010
  full points. Frozen untouched-root prices *are* exact: at \(10^7\)
  raw P-first gives \(\Phi=2478241/4\), standalone S-start
  [619557,619560], versus 690735 actual interleaved raw/raw captures.
  Other rows include tail P-first \(2448191/4\), raw S-first
  \(856341/2\), tail S-first \(836223/2\). Primary small-game
  replay: 752 games, 29,337 plies.
* `exterior-vs-packets/`: for literal M3 \(q>n^{2/3}\), an
  above-\(\sqrt n\) exterior move cannot kill a target \(mq>n/2\)
  or any in-board carrier containing \(q\): a \(q\)-free divisor
  is at most \(n/q\), and a divisor containing \(q\) is not
  exterior. A real 675-bit board shows the prephase exception.
  The 48 physical policy matches use explicit finite projections
  (literal \(M=128\) empty at these scales); the relaxed positive
  control records 592 direct high kills on 76 moves, yet a whole
  board change of at most 0.513%. Primary replay: 80 independent
  worker traces plus the exact sparse witness.

**Wall accounting:** 04:07:00–05:02:21 UTC = 55m21s evidence window:
16m38s theory/proof, 7m24s assigned blind audit, 31m19s
empirical/coding/verification, 0 Lean. Parallel worker CPU is not
added. The gap from the Hour 1 cutoff to 04:07 was handoff. Next
priority: independent audit of M1's radical reduction once published;
do not substitute fair-R or an extrapolated finite slope for \(\alpha\).
