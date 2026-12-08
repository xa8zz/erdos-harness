# Hour 4: strict two-thirds audit and restart obstructions on real boards

**The shared liminf and limsup of the two original saving exponents
lie in \([0.59,\,2/3-\varepsilon]\) for some \(\varepsilon>0\).**
The interval width is strictly less than \(23/300\). Neither equality
of liminf and limsup nor the exact exponent follows.

* **Seventh blind audit, M3 `470630c`, PASS (`829fcff`).** The
  two-block lower reaches both original starter lengths; the extra
  joint ghost reserve is charged once, not once per old price.
  `audit-m3-two-block.md` reconstructs the endpoint strategy and
  strict tilt. All 100 archive rows reconstructed exactly; minimum
  \(1007679383749/10^{12}\) at row 94. Independent finer lower
  quadrature gives \(1010754876372347/10^{15}>1\); strictly
  interior clipped witnesses also pass. The advance is a theorem
  about actual play, not a fitted policy slope.
* **Clone costs and growing depth (`be69833`, `d899961`).** For the
  multi-pivot pure omitted-head suffix, \(K=Cd\) has uniformly
  bounded \(O(1/C)\) one-level log loss for fixed \(C>e\) (uniform
  away from \(e\)); at and below \(e\) the loss diverges. Full paths
  can lose \(\Theta(d/C)\). No transfer of this sharp threshold to
  M3's single-pivot rule. The regular labelled transverse formula
  now matches on a rank-capped real board at \(d=\lfloor\eta\log\log
  N\rfloor\), with directed bounds off the cap. Overlapping weighted
  local lower games were already available at fixed rank; no general
  matching upper. `clipped-window-realization.md` counts real prime
  strips and gives this growing strategy a positive, uncompetitive
  log saving over \(N/\log N\). Even ignoring all game losses, such
  clipped pure prefixes and bounded suffix rank have at most
  \(N/\log^{1-1/e-o(1)}N\) central targets, insufficient for \(5/8\).
* **Rough cutoff (`78a5c38`).** For \(B=(\log\log N)^{\theta+o(1)}\)
  the optimal-starter saving exponent on the full board is at least
  the rough exponent divided by \(\max(1,\theta)\), in either starter
  convention. This distortion is sharp as a downset-cardinality law,
  even on the squarefree central shell; the witnesses need not be
  reachable as terminal states. No evidence for a new minimax exponent.
* **A true integer joint-load class (`joint-load/`).** When supports
  exactly partition common nonnegative atoms and costs are their atom
  sums, disjoint exact-cover trajectories prove unit joint load even
  for finite donor counts. 9,519 test families, 131,109 supports,
  330 independent integer reoptimizations. A noncovered three-support
  example attains exact worst load \(111/112\) at counts \((1,1,1,1,6)\).
  Exact open-polygon arithmetic ruled out overload for **all** 3,003
  positive donor vectors totalling at most 15 on that family, for
  **all real costs**, not just grid points (750,538 terminal
  denominator branches). The generic all-multiplicity inequality
  is open; the atom representation is a sufficient hypothesis only.
* **Restriction prices (`restart-prices/`).** Three replayed pairs
  of actual legal histories have unequal projected target minimax.
  At \(N=907383479,B=2\) the *complete* three-context histogram
  agrees separately at every pivot: two `111`, seven `000`. The
  carrier graphs \(C_5\sqcup C_5\) and \(C_{10}\) give 17 vs 18;
  the same sixteen-ply restriction gives 5 vs 3. At \(N=58642669\)
  even every one/two-context marginal agrees, yet values are 6 vs 7
  (also at a saturated \(N=20894058923\)). No forceability or
  counterexample to a protected actual-domain invariant is claimed.

**Exclusive wall clock.** Evidence window 05:55:22–06:58:53 UTC,
63m31s: theory/reading/proof 38m27s; empirical implementation,
replay and verification 12m06s; assigned blind audit 12m58s; Lean
0m00s. Parallel worker time is not added. The reporting window
follows the coordinator's checkpoint schedule and exceeds 60 minutes.
