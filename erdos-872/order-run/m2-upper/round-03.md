# Hour 3 — audited full-board 0.59 and the finite-block interface

**True minimax:** for either starter,
\[
                L(N),L_S(N)\ll N/(\log(2N))^{59/100}.
\]
The [first global \(7/12\) proof](round-03-seven-twelfths.md) and
[rank-four cap credit for \(59/100\)](round-03-59.md) were
[independently audited](https://github.com/xa8zz/erdos-harness/blob/4efce28/erdos-872/order-run/m4-oracle/hour3/audit-m2-global.md):
the independent final rational matrix ratio was
\(3707536614738769898401/1861070663139054321664<2\).
Combined with the independently reported \(24/35\) lower strategy,
the target logarithmic exponent is in \([0.59,24/35]\) if it exists.
This is not the exact exponent.

**After that certificate the question was whether the static product
really controls the endpoint mean.** Four different results bear on
this; their hypotheses are different.

* [Fixed-depth continuum](continuum-transverse.md): a single P strategy
  obtains the full integer-clone product on the weighted union of all
  locally regular target profiles from polylogarithmically many
  multiplicative prime bins, up to the given flatness-envelope error.
  An unrelated equally expensive type cannot interdict a donor built
  only out of the current type's own prime bins. One common discounted
  potential pays for the union without summing unrelated minimaxes.
  Full-product boundary tuples are not removed as a null set.
* [Conditional pair-guard layer](rectangle-guards.md): in one seeded
  context with \(O_B(m)\) prior generators, P can protect
  \(1-O(\log^2 B/B^2)-o_m(1)\) of all anchored pairs. A weighted table
  with \(e\) projected holes has a legal rectangle of weight
  \(\gg W/\sqrt{e+1}\). The projection explicitly includes larger
  obstructions and may add holes at already-claimed entries.
* [Pure-path cut price](pure-block-boundary.md): the complete ideal
  product across a cut differs from the outer product times the
  rescaled child product by a factor between \(e^{-C}\) and 1, with
  \(C<84.926\), **uniformly in both block lengths**. The complete ideal
  pure pressure therefore exists, has a unique critical root, and can
  be enclosed by its \(d\)-block integrals to \(C/d\) in log pressure.
  This is price-level reinitialization, not game-level reinitialization.
* [Simultaneous ideal pricing](generic-load.md): the all-literal
  \(89/84\) overload is not an obstruction after generic tag
  regularization. The rank test excludes all 60,546 overweight
  subfamilies in nine tested integer capacities. Any sunflower of
  tied supports, even at mixed ranks, satisfies the exact integer
  budget by transferring complete petals. General internally
  independent support families remain open.

**Macro-restart diagnosis.** Neither a two- nor a three-prime block
currently proves a true bound past \(2/3\). Won prefix count, live
single extensions, and one good coatom do not guarantee joint
extendability. Earlier generators on one proper context can spoil
many new target contexts, even when their number is negligible
compared to the number of terminal prefixes. One must maintain
hereditary regularity on *every* relevant mixed context or bound
the loss by its individual completion weight. The cut-price theorem
shows the obstruction is not a linearly diverging static coupon
bill on pure paths. None of these fixed-window results proves a
nonproduct gain past \(0.60\) in the full endpoint mean.

**Reproduction** (stock Python and the existing C++ compiler):

```sh
python3 global_triples.py 7/12 --require
python3 global_triples.py .59 --grid 1440 --bins 40 --cap-grid 12000 --require
python3 triple_budget_check.py
python3 continuum_draft_check.py
python3 rectangle_guards.py
python3 pure_block_boundary.py
python3 independent_budget.py 26 30 34 36 40 43 46 48 50
```

The new finite checks include 33,040 exact adversarial threshold
states, 90 cross-type discounted schedules, 1,944 weighted rectangle
checks, and 1,073 exact pure block factorizations. They are separate
from the limiting proofs. No Lean result is claimed.

**Clock.** Research cutoff 04:55:45–05:59:57 UTC, **64m12s**.
Exclusive dominant activity: **35m23s theory/proofs**, **19m15s
empirical implementation/testing**, **9m34s audit/scope**, **0m00s
Lean**. Empirical UTC intervals: 04:58:34–04:58:59,
05:02:24–05:03:16, 05:08:03–05:13:39, 05:14:00–05:15:10,
05:15:55–05:17:39, 05:18:25–05:19:33, 05:20:36–05:21:36,
05:22:28–05:22:53, 05:25:50–05:27:11, 05:37:17–05:38:51,
05:42:53–05:43:18, 05:50:19–05:52:06, 05:55:16–05:55:35,
05:56:15–05:57:44. Audit: 04:55:45–04:58:34, 05:13:39–05:14:00,
05:17:39–05:18:25, 05:21:36–05:22:28, 05:23:59–05:24:35,
05:27:11–05:27:55, 05:35:44–05:37:17, 05:44:01–05:45:08,
05:57:44–05:58:30. The remaining intervals were theory. Parallel
CPU is not double-counted; checkpoint assembly follows this cutoff.
