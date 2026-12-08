# M3 checkpoint 04 — strictly below two thirds

**The true-game bound crossed `2/3`, for both starters.**
`470630c` proves `L_i(n) ≫ n/(log n)^(2/3−ε)` for an absolute
`ε>0`; this is not an exact critical exponent. Independent blind
audit passed (`829fcff`, M4). The jointly audited interval is
`[.59, 2/3−ε]`.

* [Game strategy and proof](round-04-two-block.md): optional ordinary
  or two-high blocks; strict physical role windows; one shared low
  queue and one common final draft. Two-high grouping needs the
  correct `k+1` old-window span. Gross cardinal caps on both selected
  high bins control the mixed debts without falsely transporting a
  `χ` fraction of arbitrary net weights.
* [Integer pressure certificate](check_two_block.cpp): 100 state rows
  have tilted ratio at least `1007679383749/10^12` at gain `1/3`.
  It uses corrected geometry `K=2.01`, `J=1.35`. A positive compact
  margin gives strict gain above one third. C++17 with warnings as
  errors passed; the worst row starts at `u=.47`.
* [Actual divisibility checks](check_two_block_game.py): 39 maximal
  requests and 39 neutral minimal replies on a 1,896-bit integer
  board realize the prior shadows. All 1,512 tested missing-high
  divisors of 72 next-macro pure groups and 234 arbitrary later
  window placements were covered. Another 600 randomized signed row
  and Cartesian-cap tests passed. These are finite contracts, not
  the proof of the full asymptotic result.
* [Post-barrier route](round-04-triangular.md): a variable-length
  high block cut at a fixed residual fraction, with globally
  disjoint high/low roles, and nested one-pivot groups. The
  prospective fresh factor is a product of **per-pivot union**
  bounds. Its physical orientation is not the first-omission
  orientation: their products can differ in either direction.
  [Midpoint experiment](triangle_pressure.cpp), e.g.
  `12 5 .475 .65 -1 1 0`, prints unhalved pressure `2.0233927077`
  using a pointwise tail bill. This is numerical, not a new
  minimax theorem. A fixed boundary-cost strategy remains unproved.

**Wall:** `06:00:16–06:49:46 UTC`, `49m30s`: theory/proof `28m30s`,
empirical `10m56s`, independent audit/comparison and handoff `10m04s`,
Lean `0`. Dominant work attributed between timestamped actions; no
parallel CPU sums. The next cycle targets a real `.65` crossing,
not tuning the audited result's small margin.
