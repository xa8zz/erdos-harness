# M3 Sprint 1 — true minimax lower exponent \(9/13\)

**Result.** The [targetwise renewal proof](round-01-renewal.md) gives
\[
  \min\{L(n),L_S(n)\}\gg_b n/(\log n)^{1-b}
  \qquad (0<b<b_*=0.30848188\ldots).
\]
In particular both lengths are \(\gg n/(\log n)^{9/13}\). The first
checkpoint broke the obligatory-band ceiling with exponent .79. The
second no longer discards all the information about gaps when assigning
blocker prices. Accumulated debt and the actual remaining carrier budget
give a one-dimensional renewal integral. Its root is exact **for the
certificate**, not for the whole game. No existence of the game's
critical exponent is asserted.

**Why this is not parameter tuning.** The next separation depends on
all prior certified weights, through the normalized debt. In its new
coordinate both the weight and the displacement of a step depend on
a single scalar. Separately, the proof prices a *whole fine bin* of
projections, so many balanced packet phases can cooperate. Uniform
mean inverse block size attains constant \(1/\log2\) in the limit;
the entropy increase under refinements proves no universal nested
partition hierarchy can beat that uniform constant on all wide
capacity intervals. This does not rule out a history-dependent or
nonuniform cost, or a strategy that protects multiple children.

**Verification.** From this folder:

```
uv run --with sympy python check_rankfree.py
uv run --with sympy python check_renewal.py
```

The latter checks the 128-phase telescoping certificate, an exact
integer lower integral \(13120901865992427/13107200000000000>1\)
at \(b=4/13\), 10,240 rational debt/time-change transitions, and the
finite entropy-area identity on 68 arbitrary trees. On actual integers:
18 single-grid weighted schedules (48 targets), 18 two-sector schedules
(294 targets), six balanced-packet schedules (864 targets). The final
six registered 72 mixed-rank cells, 750 fat proposals, 11 compound
prohibitions and four virtual claims, and used all three toy packet
types. They test legal routing and capacity; the finite schedules do
not establish a minimax exponent or implement all 128 asymptotic phases.
The previous 108 dense and eight sparse schedules also passed. No Lean
claim. Separate read-only audits examined the induction, root debt,
real-integer capacity, whole-bin exchange and uniform Mertens extraction,
and independently reproduced a strict final integral bound.

**Falsification results.** Simply clipping negative local discounts is
invalid; small gaps at consecutive ranks can produce a negative right
side in the weighted induction. A finite replay also found negative
root retention when the final prime was not large enough relative to
the *normalized* debt. The actual construction admits only positive
state transitions and uses the explicit \(n^{o(1)}\) small-product
cutoff to bound that last relative debt. The `.002/.998` endpoints
from the .79 proof cannot be recycled for the final \(4/13\) claim:
strict integral slack is spent on a smaller fixed endpoint loss.

**Wall clock.** Second checkpoint 03:29:40–03:53:32 UTC = 23m52s:
theory/design/proof 10m51s, empirical implementation and replay
7m26s, independent-audit handling and checking 5m35s, Lean 0m00s.
Empirical intervals: 03:33:11–03:34:10, 03:36:16–03:36:38,
03:37:46–03:38:21, 03:38:36–03:41:15, 03:44:00–03:45:41,
03:50:14–03:51:24. Audit/checking intervals: 03:31:10–03:32:27,
03:35:14–03:36:16, 03:38:21–03:38:36, 03:43:09–03:44:00,
03:47:39–03:48:44, 03:52:27–03:53:32. Including the first
checkpoint, 03:12:02–03:53:32 = 41m30s: theory 20m47s, empirical
11m29s, audit/checking 9m14s, Lean zero. Concurrent auditor CPU
times are not added.
