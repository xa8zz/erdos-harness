# Hour 3: the true upper reaches .59; the squarefree oracle does not settle 5/8

**The two true starter exponents share liminf and limsup, both in
\([59/100,24/35]\); width \(67/700=0.095714\ldots\).** Existence and
the exact exponent remain open. Empirical local slopes above .625
are not a decision about either endpoint of this interval.

## Three blind audits

1. M1 `c02956a`, PASS at `71e985c`: exact weighted radical
   retraction, integrable prime-power excess, uniform Rankin–Hölder
   for both starters on the actual board. Their common lower/upper
   exponents really are those of the *rooted, unweighted squarefree
   rough* Hanner mean. 792 raw starter comparisons, 121,581 fiber counts.
2. M1 `792fdb0`, PASS at `31d2fa3`: exact limiting clone product
   for a fixed generic labelled transverse target family. Arbitrary
   offstage guards survive neither the ordered-cylinder protection
   nor the reverse face-peeling argument; the upper charges frozen
   completion weights in the correct direction. 518,554 labelled
   states, 744 nested-face tests, 10,472 threshold tests. No
   growing-rank or global-exponent claim.
3. M2 `7c21e20` **and** `f84efdf`, PASS at `4efce28`: both original
   lengths are \(O(N/\log^{59/100}(2N))\). Additive Steiner loads,
   engineered donor ties, mixed worker clock, both starters and the
   rank-four subtraction pass. Independently rebuilt the raw Buchstab
   moment, capped table and rational matrix without the original code:
   \(1.986664<2\) at \(7/12\); the \(59/100\) fine-grid sign is
   \(3707536614738769898401/1861070663139054321664<1.992153<2\).

## Actual minimax and Hanner data

* `squarefree-means/`: 304 exact rooted rows (255 settings after
  identifying \(B\le1\)). Dynamic cutoff reaches \(N=180\),
  \(m=415/16\), 92 interacting vertices and rank 3. \(m(350,2)=
  1071/32,\ m(600,3)=677/16,\ m(800,5)=5975/128\).
  \(N=210,B=0\) has only a lower certificate \(m\ge32\), not a
  solved mean. Dynamic cutoffs before 1619 still remove no prime;
  1619 already has 501 interacting vertices. The \(10^{12},B=999907\)
  value \(601725336953/64\) is exact but has only 57 interacting
  vertices; the remainder is pendant. Do not call it a large
  microscopic-cutoff solve. Primary verification: 168 independent
  Fraction DPs, 180 full-curve checks, 206 exact row replays.
* `squarefree-exact/`: 941 exact rootless pairs and witnessed
  openings, actual dynamic cutoff dense through 250 and sampled
  through 425, where \((E_P,E_S)=(110,75)\). Fixed \(B=2\) dense
  through 515 and sampled through 850. With genuine triangle
  overlaps, \((3600,7)\mapsto(334,311)\); the sparse rank-two
  \((10000,43)\mapsto(651,642)\). Independent raw verification on
  217 boards, geometry on all 941, 361 cross-cut identities.
  The least eligible prime is an optimal S opener; after any P
  opening facet the least prime outside it is an optimal S reply.
  This does **not** extend to later composite minima. On \(B=2\)
  forcing nonisolated primes when available (allowing singleton
  waits) first costs S a point at 239: P-start \(46\to47\).
  Through 515 it hurts 191 P-start rows, with gap at most two.
* `policy-calibration.md`: 1,250 exhaustive best-response brackets
  to frozen `block` P and `weighted` S; 1,079 pin the true finite
  value and the widest bracket is 2. In 354 overlapping separately
  solved positions, the full policy pair gives true \(E\) on 314
  and scores one below it on 40. Coupon/weighted S have identical
  worst-case P response scores throughout this *small* grid.

## What really changes the large-board policy games

`squarefree-policy/`, published in `2378640`: the same training-
selected pair is a pure saddle within the tested \(4\times4\) menu
in every held-out matrix. P/S scores at \(10^6,3\cdot10^6,10^7\):
105698/83236, 299778/237798, 950460/749437. Live repricing improves
over static coupons by 56099/28201 points at \(10^7\), mostly in
the 50–75% assigned window by denying more rank-\(\ge3\) targets.
Same-cutoff slopes .668/.641; held-out .689/.681. Fixing .625 still
leaves only .43%/.38% RMS log residual after an intercept fit.
The cutoff step can spuriously raise fitted slopes. This is policy
evidence, not a minimax or asymptotic certificate. Replayed 40,212
physical moves and the censuses/accounting of 438 large runs.

`squarefree-replies/`: same-history counterfactuals make timing and
policy dependence visible. At \(10^7,B=2\), S opening on 3 leaves
exactly the \(B=3\) board, P next. A fresh ledger restores 347,398 of
1,948,381 tickets and lowers the complete score \(745294\to739645\),
exactly matching a fresh \(B=3\) start. At the 20-S-turn snapshot,
adding new tickets alone saves 5,512, repricing surviving tickets
alone saves 11,138, doing both saves 7,587; blindly repeated renewal
can instead give away 47,475. At \(3\cdot10^6\) after eight common
plies, 89 instead of 79 kills 1,169 fewer vertices but lowers the
full coupon-continuation score \(237901\to237859\), 41 of the 42
points in the isolated tail. The alternative *loses* under the
two other downstream policies (−8 and −1831 benefit). There are
578 matched options and 42,525 exhaustive one-deviation branches
at 100k. Producer replay: 181 full traces, 8,693,794 interacting
plies. Primary independently reproduced the exact 10M cutoff match,
all three 3M fork continuations, and 832 independently scored branches.

## One exact large-scale control

`satellite-exact.md`, `satellite-asymptotic.md`, `2378640`: on the
full \(10^7,B=2\) physical board, scoring the 901,586 vertices
containing \(p>N/12\) gives true partial-payoff minimax
**418111/352390**. Opening vaccination is forced by the minimum
lost-star-price gap \(2767/2\), not assumed. The maximal one-layer
satellite cutoff \(T=p_0p_1\) yields 509,057,624,437 scored vertices
at \(N=10^{13}\), exact P/S **226467576354/205889299521**. More
generally its two true values are
\((1/2+\log2/4+o(1))N/\log N\) for microscopic \(B\). This genuine
growing but shallow target family has exponent 1, not the full-game
exponent: deeper overlaps carry the unsolved burden.

**Wall accounting through final numbers.** 05:03:53–05:53:58 UTC =
**50m05s**: **10m29s theory/proof, 21m31s empirical/coding/verification,
18m05s assigned audit, 0m Lean**. Theory intervals were
05:06:08–05:08:12, 05:17:32–05:21:47, 05:23:15–05:24:49,
05:38:47–05:40:29 and 05:41:48–05:42:42. Audit intervals were
05:03:53–05:06:08, 05:12:23–05:17:09, 05:24:49–05:31:56,
05:33:41–05:34:52 and 05:35:26–05:38:12; the remaining wall is
the empirical lane. No parallel worker CPU is added. The gap from
the previous cutoff to 05:03:53 was publication/handoff.
