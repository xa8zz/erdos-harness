# Erdős #872 Order Run — Live Ledger

**Sprint window:** 2026-12-08 01:08 UTC → 03:08 UTC (2 hours)
**Main branch:** `erdos-872-order`
**Subagent branches:** `erdos-872-order-a1-lower`, `erdos-872-order-a2-upper`, `erdos-872-order-a3-empirical`, `erdos-872-order-a4-verify`

## Round 1 Complete (01:08–01:44 UTC, 36 min elapsed)

### Scoreboard

| Side | Baseline (Dec 7) | Round 1 Best (True Minimax) | Verification Status |
|---|---|---|---|
| **Lower bound** $L(n) \ge$ | $c_\delta n (\log\log n)^2 / \log n$ (rank-3 draft; T1 rank-2 Lean) | $\sum_{n/2 < t \le n} 2^{-(\tau(t)-2)} \ge \frac{n}{\log n} \exp\!\left(\frac{\log H \log\log H}{\log 2} - O(\log H)\right)$ ($H = \log\log n$, both turn orders!) | **Finite theorem 100% Lean 4 kernel-verified** against official `Erdos872.L` (`OrderAudit.upper_half_target_sum`, 3 standard axioms only, `a4-verify@274ac71`); elementary dyadic PNT/Mertens asymptotic (`a1-lower@d20cc20`). |
| **Upper bound** $L(n) \le$ | $o(n)$ qualitative (R179 + Mira PR #8872 axiom-free Lean) | **$L(N) \ll N / (\log N)^{0.431}$** (adaptive prime presweep + `V_2(N)`-only induction; fallback `0.3434` via all-scale `B(N)` weighted sweep) | **Finite game + induction + canonical root dilation 100% Lean 4 kernel-verified** (`Weighted.envelope`, `Weighted.L_le_of_moment`, `Roots.cutoff`, `PrimePhase.restart`, 3 standard axioms, 44.95s full build, `a4-verify@274ac71`). Blind audit passed zero defects; rational Buchstab/Weingartner certificate independently rerun (`1.999554251713 < 2`). |
| **Exact minimax** $(L_P, L_S)$ | $n \le 48$ in repo ($L_P$ only, 11 legacy CSV bugs) | **Every $n \le 177$ plus $n = 180$** for BOTH turn orders: $(L_P(180), L_S(180)) = (62, 52)$ | Matched unpruned recursion through $n = 38$, Fable through $n = 80$ (`a3-empirical@ed0888d`). |
| **Large-$n$ empirical saddle** | — | 648 games ($10^4$–$10^6$) + stress to $10^7$: `burn-squared` vs. `divkill` at `2.01 / 2.14 / 2.17 × n/log n` (effective $\alpha \approx 0.821$; not true minimax) | 112 independent replays pass (`a3-empirical@ed0888d`). |

### Key Named Obstructions (Round 1)
1. **Twin-star optimality obstruction (`a1-lower@e730b9a`):** $2^{-(2^k-2)}$ is optimal among all all-state separable Boolean-ideal potentials $\sum b(I_t)$ for prescribed-target selectors (and $2^{-\Theta(2^k)}$ even with arbitrary legal carriers).
2. **Naive prime-only bank counterexample (`a3-empirical@ed0888d`, `prime_shadow.py`, $n=66$):** All 13 next moves lose $\ge 1/2$ under $2^{-\#\text{unmarked prime divisors}}$ because composite divisor `22 = 2·11` stays legal after both primes are marked.
3. **Single-cutoff upper-bound ladder (`a2-upper@0f9c6a6`):** Literal Mira cutoff $\to N \cdot 2^{-\theta \log^* N}$; R179 uniform moment $\to N/(\log\log N)^{0.5867}$; sharp single cutoff $\to N \exp(-\mu\sqrt{\log\log N})$. Breaking into powers of $\log N$ genuinely requires retaining all scales simultaneously.
4. **Lower-half opener necessity (`a3-empirical@ed0888d`):** At $n = 65$, ONLY lower-half smooth opener `30` achieves $L(65) = 26$; every upper-half opener gives $\le 24$.

### Round 1 Wall-Clock Accounting (01:08–01:44 UTC)
- **A1 (Lower):** 28m theory, 8m empirical, 0m formal (36m total)
- **A2 (Upper):** 18m39s theory/proof, 10m00s empirical/certificate, 0m formal (28m39s through 0.431)
- **A3 (Empirical):** 20m12s coding/theory, 12m34s checking/fitting/reporting, 0m formal (32m46s)
- **A4 (Audit + Lean):** 7m26s theory/manuscript audit, 2m02s empirical, 19m53s Lean, 2m37s infra (31m58s)
- **Aggregate Round 1 (across 4 Astras, ~129.4 agent-min):** ~74.3m theory/coding/audit (~57%), ~32.6m fast empirical/certificates (~25%), ~19.9m Lean 4 formal verification (~15%), ~2.6m infra (~2%).

## Round 2 (01:44–02:45 UTC — In Progress)
- **A1:** Non-separable / recursive constant-fraction ($\alpha^k$) lower bounds & history-dependent smooth carriers targeting $n / (\log n)^{1-\beta}$.
- **A2:** Multilevel descendant pricing + bias-stratified prime sweeps targeting $c \ge 0.48$–$0.5+$.
- **A3:** Reverse-engineering exact optimal openings ($n \le 180+$) + testing A2's prime-presweep Shortener vs. `burn-squared` + on-demand 10s falsifier.
- **A4:** Round 2 theory + standby blind audit & Lean formalization of any Round 2 breakthroughs.
