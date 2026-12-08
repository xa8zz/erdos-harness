# Erdős #872 — True Order of L(n): Starting Dossier

**Goal:** Pin down the true asymptotic order of $L(n)$, the backward-induction length of the divisor-antichain saturation game on $\{2, 3, \ldots, n\}$ (Prolonger moves first and maximizes; Shortener minimizes; also track Shortener-first $L_S(n)$ where informative).

**Start time (UTC):** 2026-12-08T01:08Z (2-hour initial sprint; lightweight round docs in `erdos-872/order-run/`).

## Known Verified / Draft Baseline (as of Dec 2026)

1. **Lower bounds (Prolonger):**
   - Trivial passive floor (every maximal primitive set): $L(n) \ge \pi(n) \sim \frac{n}{\log n}$ (Lean-verified in `formal-conjectures#7213`).
   - **T1 (Lean-verified, Om Buddhdev Apr 2026):** $L(n) \ge \left(\frac{1}{8} - o(1)\right)\frac{n \log\log n}{\log n}$ via upper-half semiprime fans. This **rules out** $L(n) = O(n / \log n)$.
   - **T2 (July 2026 unconditional draft, not yet Lean-formalized):** $L(n) \ge c_\delta \frac{n (\log\log n)^2}{\log n}$ for $0 < \delta < 1/4$ (see `erdos-872/RESULT_UNCONDITIONAL_RANK_THREE.md`). Uses rank-3 targets $acb$ ($a,c \le n^\delta$ small primes, $b$ large prime) with:
     - Phase 1: weighted activation selector $\phi(e) = 2^{|e \cap C| - 3} w_e$ on small-prime pairs $e = (a,c)$, achieving $T_{\text{act}} + M \ge W_0/8 - E$.
     - Phase 2: exact-move residual selector grouping surviving targets by large prime $q$, with potential $\Psi_{\text{res}} = T_{\text{res}} + \frac{1}{8}\sum_{q\text{ unact}} |E_q| + \sum_{q\text{ act}, e \in E_q} 2^{c_q(e)-2}$ where $T_{\text{res}}$ counts exact targets played by *either* player (repairing Edwin Rosero's $K_5$-fiber counterexample to the old "safe-edge" auxiliary game).

2. **Upper bounds (Shortener):**
   - **R179 (Om Buddhdev Jul 2026, Lean tier-1 + Zenodo `10.5281/zenodo.21545919`):** $L(n) = o(n)$.
     - Robust envelope $V_b(N)$ (divisibility downset of $[N]$, Prolonger gets $\le b$ opening moves + may pass, ally may erase any divisibility-upset before any move).
     - Self-rough quotient cone partition: factor $x = a t$ (smooth $a$, rough $t$ with $P^-(t) > H n / t$); minimal rough roots have pairwise $\operatorname{lcm} > N$, so cones $t\{1, \ldots, \lfloor N/t \rfloor\}$ are non-interacting.
     - Root-cone sweep gives $c_b \le \frac{1}{2} c_{b+1}$ where $c_b = \limsup V_b(N)/N \le 1$, forcing $c_1 = 0$.
   - **Mira Leung PR #8872 (`google-deepmind/formal-conjectures#8872`, Dec 1, 2026, axiom-free Lean 4):** Eliminates the Selberg-sieve axiom using an elementary self-rough covering (maximal $K$-dense prefix $x = a_K(x) t_K(x)$, primorial period + Euler product + Mertens + Turán second moment on $\omega(x)$). Copy saved at `erdos-872/order-run/refs/mira_pr8872_872.lean`.
   - **Crucial gap:** Both R179 and PR #8872 are **qualitative** ($o(n)$ with no explicit rate).

3. **Key Past Obstructions (Do NOT Re-Derive):**
   - **Additive rank-by-rank charging fails** (multipartite packet theorem in R176/R179).
   - **Static predeclared $o(n)$ Shortener families fail** (R171 vaccination lemma: any predeclared $o(n)$ family is statically vaccinated at $o(n)$ cost by $V(F) = \{d \lfloor n/d \rfloor\}$). Shortener MUST be adaptive.
   - **Old "safe-edge" auxiliary game fails on $K_5$ fibers** (Edwin Rosero): you MUST credit exact target plays by Shortener as actual moves in $T_{\text{res}}$.
   - **Bounded-degree concentration (P1):** $L \ge \varepsilon n \implies \ge \varepsilon n / 2$ plays occur at live comparability degree $\le 2/\varepsilon$.
   - **Landau floor (P0):** Born-thin mass $\#\{z : \operatorname{comp}_0(z) \le D\} = O_D(n (\log\log n)^{c(D)} / \log n)$.
   - **Exact small-$n$ data:** `erdos-872/phase1/exact_minimax.csv` has exact $L(n)$ up to $n = 48$ (and forum/Fable worklog pushed to $n \approx 75$–$120$).

## Open Theoretical Questions for This 2-Hour Sprint

1. **Lower bound (Track A1):**
   - Does the rank-3 potential (or a cleaner hypergraph/product-of-primes generalization) extend to **general fixed rank $k$** giving $L(n) \ge c_k \frac{n (\log\log n)^{k-1}}{\log n}$?
   - If we let $k = k(n)$ grow with $n$ (watching the $2^{-O(k)}$ or $k!$-type constant loss carefully!), how high can we push $L(n)$? Could Prolonger reach $n / (\log n)^{1 - c}$ or $n / \exp(c \sqrt{\log\log n})$ or even $n / (\log\log n)^C$? Or does a genuine $k$-dependent obstruction kill growing $k$?
2. **Upper bound (Track A2):**
   - Quantifying R179 / Mira PR #8872 directly: what explicit rate $L(n) = O(n / f(n))$ pops out immediately?
   - Can we break past iterated-log rates by improving the cone-sweep / robust envelope (e.g., optimizing $b$, multi-way branching $c_b \le \alpha c_{b+1}$ with smaller $\alpha$, sharper self-rough density error $\varepsilon(K, N)$, or a completely new single-scale adaptive Shortener strategy) to reach $O(n / (\log\log n)^c)$ or $O(n / (\log n)^c)$?
3. **Empirical Microscope & Fast Falsifier (Track A3):**
   - Build a fast Rust/C++ solver to push exact $L(n)$ (and Shortener-first $L_S(n)$) as far as possible, PLUS benchmark strong competing Prolonger vs. Shortener heuristics up to $n = 10^5$–$10^6$ (comparing rank-$k$ Prolonger fans vs. adaptive root-cone Shortener).
   - Provide fast automated counterexample testing for any finite game-potential / fiber lemma proposed by A1 or A2.
4. **Adversarial Verification & Lean 4 Finite-Core Check (Track A4):**
   - Run blind adversarial audits on candidate theorems (move legality, strategy-independence, static-to-dynamic bridges, arithmetic/constant tracking).
   - Formalize winning finite combinatorial cores in Lean 4 (keeping classical analytic estimates as explicit named axioms first, then discharging if time permits).

## Lightweight Process Rules

- **No heavy YAML frontmatter needed.** Write crisp, self-contained markdown files in `erdos-872/order-run/<track>/round-NN-<slug>.md` stating: (1) Claim/Target, (2) Proof or Named Obstruction, (3) Verification tier run (empirical / adversarial / Lean), (4) Time breakdown (theory vs. empirical check vs. formal verification).
- **Always label strategy-dependence:** Is a bound valid against *all* opponent strategies (true minimax $L(n)$), or only a specific heuristic?
- **Fail fast:** Test every finite combinatorial inequality on a 10-line Python/Rust script BEFORE writing a long proof or touching Lean.
