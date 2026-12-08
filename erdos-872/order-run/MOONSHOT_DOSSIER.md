# Erdős #872 — 12-Hour Exact-Order Moonshot Dossier

**Window:** 2026-12-08 03:12 UTC → 15:12 UTC (12 hours, hourly Slack updates)
**Consolidated branch:** `erdos-872-order` (all Wave 1 artifacts live under `erdos-872/order-run/a1-lower`, `a2-upper`, `a3-empirical`, `a4-verify`)

## Strict Mandate From Om (Read Before Doing Anything!)
> **"Frick tightening unless actually useful for exact. Go for ALL of it."**
- **DO NOT** grind incremental decimal tweaks inside Wave 1's already-saturated methods (e.g., `0.551 → 0.56` or `0.85 → 0.84`).
- **ONLY** pursue ideas that genuinely advance toward the **EXACT asymptotic order** of $L(n)$ and $L_S(n)$:
  1. Determining the **exact critical exponent** $\alpha^* \in [0.551, 0.85]$ such that $L(n) = n / (\log n)^{\alpha^* + o(1)}$ (and whether $L_S(n)$ shares $\alpha^*$ or differs), AND/OR
  2. Finding the **exact asymptotic order** $\Theta(\cdot)$ (including any secondary $(\log\log n)^\gamma$ or constant factors), AND/OR
  3. Discovering the **exact limiting continuous/log-scale game** whose dual upper/lower strategies converge to the same $\alpha^*$.

## Starting Position (Audited Wave 1 Results)
- **Audited True Minimax Sandwich (BOTH starting players):**
  $$\frac{n}{(\log n)^{0.85}} \;\ll\; L(n),\, L_S(n) \;\ll\; \frac{n}{(\log n)^{0.551}}$$
  - Lower bound (`a1-lower/round-02-summary.md`): tagged lower-half composite batch carriers + recursive suffix half-draft; gain `0.15194`, **hard method ceiling `1/(2e) ≈ 0.18394` (i.e. exponent `0.816`)**.
  - Upper bound (`a2-upper/round-02-summary.md`): ascending prime-band + majority-prime composite coupons + 97-type transfer matrix + `V_2(N)` induction; **hard method ceiling `< 0.63`** (prime-only ceiling `< 0.542`).
  - Lean 4 (`a4-verify/FINAL.md`): 41 axiom-clean theorems (`57.13s` clean build, strictly `[propext, Classical.choice, Quot.sound]`) covering official both-starter bridges and all finite combinatorial/matrix joints.
  - Exact minimax (`a3-empirical/round-02-microscope.md`): EVERY `n = 2..191` plus `n = 200` (`(L_P(200), L_S(200)) = (69, 57)`) for both turn orders; optimal P openers on `n=60..180` are always multiples of 30; after S plays `2`, P's unique optimal reply is `105` for every `n=105..180`.
  - Large-$n$ empirical (`a3-empirical/`): at `n = 10^6`, `topkill` (immediate upper-target deletion, `156,767`) beats A2's prime-presweep (`160,608`) against `burn-squared`; in turns 101–1,000, 75.5% of Prolonger's squared-threat removal hits **composite blocking slots whose constituent primes are already ALL dead**; interior `360360` beats both `720720` and squarefree `510510`.

## Core Mathematical Clue: Why $\alpha^* \in [0.551, 0.85]$ Is Non-Trivial
- If Schinzel–Szekeres cones were truly independent (only roots could kill them), scoring-game thermography / exact half-draft gives $\alpha = c_* \approx 0.3434$.
- The true exponent $\alpha^* \in [0.551, 0.85]$ is strictly higher than `0.3434` AND strictly lower than `1`: it is governed by the **equilibrium between Shortener's shared-divisor preemption (killing multiple cones/targets across scales) and Prolonger's lower-half composite carrier vaccination (disarming composite blocking slots in batches)** over the log-prime simplex $\{(t_1, \dots, t_k) : \sum t_i \le 1\}$.
- Key open structural questions:
  1. **What IS the exact limiting continuous (or $M$-bin log-scale) game**, and what is its numerical minimax value $\alpha^*(M)$ as $M \to \infty$?
  2. **Is there a single minimax dual functional / thermograph / continuous DDE** whose primal = Prolonger lower bound and dual = Shortener upper bound converge to the SAME $\alpha^*$?
  3. **Can Shortener shatter the `0.63` ceiling** (e.g., via adaptive `topkill` / non-root composite blocking / full-lattice coupons / direct divisor-poset potential)?
  4. **Can Prolonger shatter the `0.816` ceiling** (e.g., via multi-prime-per-level batches, prime-power interior carriers, or non-half-draft coupled subgames)? Or is the true $\alpha^*$ actually around `0.80–0.85` (or `0.70–0.80`)?

## Operating Discipline (12-Hour Marathon)
- **Maximize idea throughput; keep verification FAST:** Test every conjecture/potential/limiting-game model on a 10-second Python/Rust script BEFORE writing long proofs. Do NOT spend hours in Lean on minor tweaks—only Lean-verify genuinely major structural or ceiling-breaking theorems!
- **Always label minimax vs. heuristic/toy model.**
- **Log wall-clock time split** (minutes on theory/exploration vs. empirical/oracle vs. blind audit vs. Lean 4) in every report and checkpoint.
- **Check in every ~45–55 minutes** (or immediately on a major breakthrough or named obstruction) so Neoman can cross-pollinate across all 4 tracks and send accurate hourly updates to Om!