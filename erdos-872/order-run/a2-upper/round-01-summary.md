# A2 Round 1 · quantitative upper bounds

**Best result.** \(L(N)\ll N/(\log N)^{0.431}\) against **all** Prolonger
strategies, also in the robust \(V_2\) envelope. This does not give a
matching lower bound or determine the true exponent of the game.

| Result | Mechanism / obstruction | Proof |
|---|---|---|
| \(2^{-\theta\log^*N}N,\ \theta<1\) | Literal primorial witness loses one logarithm at each cutoff | `round-01-baseline.md` |
| \(N/(\log\log N)^s,\ s<0.58672\) | R179's elementary moment, with \(z\) optimized, avoids primorials | same |
| \(Ne^{-\mu\sqrt{\log\log N}},\ \mu<\sqrt{2\log2}\) | Sharp single-cutoff arithmetic, but still takes a supremum over quotient sizes | same |
| \(N/(\log N)^c,\ c<c_*=0.34341\ldots\) | Exact weighted quotient distribution under all minimal self-rough roots and root-only halving | `round-01-exponent.md` |
| \(N/(\log N)^{0.431}\) | Adaptive shared-prime pre-sweep discounts composite roots, then restarts the untouched cones | `round-01-prime-presweep.md` |

**Verification.** `cones.py --audit --dilation 500` verified disjointness
and maximal quotient vertex-by-vertex to \(10^6\) and (1) for every integer
\(2\le A\le N\le500\). `game_audit.py --max-n 21 --focused` traversed
13,049,002 fixed-policy states in 136 tests against all Prolonger moves,
passes and principal-upset erasures (allowing successive erasures obtains
every legal upset, including all initial downsets). Focused downsets at
\(N=64,77,95\) also separately maximized each cone's move count. The
prefix half-draft inequality, legality of every Shortener move, and the
robust minimax comparison were checked. `prime_phase_audit.py` checked
44,020 exact rational price updates. `buchstab_certificate.py` certified
\(.3434<c_*<.3435\); with `--prime-phase .431` it certified the improved
contraction coefficient \(<1.999555/2\).

**Independent verification.** The parent reports A4's blind source and
arithmetic audits passed, along with its Lean weighted envelope, minimax
bridge, prime-phase price transitions and restart. These are not claims
that the full new analytic theorem is formalized.

**Wall clock, UTC (dominant activity per interval, not CPU time):** Round 1
from 01:08:00 to the \(0.431\) push at 01:36:39, **28m39s total**.
Theory/proof: **18m39s** (01:10:00–01:19:00 and 01:27:00–01:36:39).
Empirical checks, source intake and rigorous numerical certificates:
**10m00s** (01:08:00–01:10:00 and 01:19:00–01:27:00). A2 Lean work:
**0m**; A4's separate Lean time is excluded. Long exhaustive tests ran in
parallel with theory; their runtime is not double counted.
