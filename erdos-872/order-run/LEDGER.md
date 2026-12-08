# Erdős #872 Order Run — Final Sprint Ledger (1h 35m Checkpoint)

**Sprint window:** 2026-12-08 01:08 UTC → 02:43 UTC (A1, A2, A4 complete; A3 wrapping final `n=200` opening spectrum)
**Consolidated branch:** `erdos-872-order` (all 4 tracks merged cleanly under `erdos-872/order-run/`)

## Headline Result (True Minimax, BOTH Starting Players)

$$\frac{n}{(\log n)^{0.85}} \;\ll\; L(n),\, L_S(n) \;\ll\; \frac{n}{(\log n)^{0.551}}$$

- **Before this sprint:** $c_\delta n (\log\log n)^2 / \log n \le L(n) = o(n)$ (qualitative upper bound; rank-3 lower draft).
- **After ~90 minutes:** Erdős #872 is now pinned inside the **polynomial-in-log class $n / (\log n)^{\Theta(1)}$** for **both** Prolonger-first $L(n)$ and Shortener-first $L_S(n)$, with a 0.30-wide exponent window `[0.551, 0.85]` (A3's 10M empirical saddle sits right inside at $\alpha \approx 0.82$). The exact exponent remains open.

## Track-by-Track Summary

1. **A1 — Lower Bounds (`erdos-872/order-run/a1-lower/`, `06ac1b4`, 81m total: 63m theory, 18m empirical, 0m Lean):**
   - Round 1: Closed-form $L(n) \ge \sum_{n/2 < t \le n} 2^{-(\tau(t)-2)} \ge \frac{n}{\log n} \exp(\frac{\log H \log\log H}{\log 2} - O(\log H))$ (100% Lean-verified finite core by A4) + sharp twin-star optimality obstruction for separable Boolean-ideal banks.
   - Round 2: Proved **$L(n), L_S(n) \gg n / (\log n)^{17/20}$** (gain `0.15194157 > 0.15`) using lower-half composite carriers tagged by $2^{k-|I|}$ (or $\ell^{k-|I|}$ with $\ell \nmid y$ for Shortener-first) + per-target bin-label gaps + recursive suffix half-draft. Proved method ceiling $1/(2e) \approx 0.18394$ for this one-prime-per-level half-draft. Passed **triple independent audit** (A4, A2 358k checks, A3 337k actual-integer replies).
2. **A2 — Upper Bounds (`erdos-872/order-run/a2-upper/`, `35a1ea3`, 90.8m total: 56.3m theory, 27.2m empirical/cert, 7.3m A1 audit, 0m Lean):**
   - Quantified baseline ladder: Mira literal `N·2^{-θ log* N}` → R179 `N/(log log N)^{0.5867}` → sharp single cutoff `N exp(-μ √log log N)`.
   - Broke into polynomial-in-log and climbed steadily: **`0.3434`** (all-scale Schinzel–Szekeres cones + finite dilation + Weingartner/Buchstab) → **`0.431`** (adaptive prime presweep + `V_2(N)`-only induction) → **`0.5019`** (bias-stratified multiplicative prime-band coupons + large-prime bijection) → **`0.53`** (majority-prime composite coupons, `4 R_L R_S ≤ R^2`) → **`0.545`** (13-type transfer matrix) → **`0.55`** (49-type transfer matrix, independently rerun by A4: `1.997069 < 2`) → **`0.551`** (97-type certificate `< 1.999408114`, both starters).
   - Characterized exact certificate pressure ceiling: rules out `0.542` (prime-only coupons) and `0.63` (majority-divisor coupons).
3. **A3 — Empirical Microscope & Fast Falsifier (`erdos-872/order-run/a3-empirical/`, `07068e4` + finishing `n=200` spectrum):**
   - Exact minimax for BOTH turn orders pushed from $n \le 48$ ($L_P$ only, 11 legacy CSV bugs caught) to **every $n \le 177$ plus $n = 180, 190, 200$** (`(L_P(200), L_S(200)) = (69, 57)`).
   - 648-game policy matrix + stress matches through $n = 10^7$ (`burn-squared` vs. `topkill` at `2.17 × n/log n`, effective $\alpha \approx 0.82$), discovered superior highly composite openers (`30/60/90/120`, `5040/55440/720720`, `360360`), and produced instant falsifiers killing naive prime-only banks (`n=66`), `1/(1+slots)` (`n=161`), and coatom-only banks.
4. **A4 — Blind Adversarial Referee & Lean 4 Verifier (`erdos-872/order-run/a4-verify/`, `fdf53bc`, 87.6m total: 35.1m theory/audit, 9.5m empirical, 37.1m Lean, 5.8m infra):**
   - Invented the initial 1-phase bounded-slot selector (min 5), rigorous `0.48` single-band depth-$d$ fallback, and prime+semiprime combined coupon mechanism (`1ad4fff`).
   - Audited every single major claim from A1 and A2 with zero defects.
   - **Clean Lean 4 build in 57.13s; ALL 41 checked theorem closures use strictly `[propext, Classical.choice, Quot.sound]`** (covering official both-starter bridges `upper_half_target_sum` & `shortFirst_le_V_two`, `Weighted.envelope/restart_sifted/L_le_of_moment`, `Roots.cutoff/large_prime_bijection`, `BandDraft.coupon_prehit`, `MajorityCost`, `TaggedBatches`, and both exact integer matrix witnesses `Matrix545` & `Matrix550`).
