# Erdős Problem #872 — 12-Hour Moonshot Final Report

**Window:** `2026-12-08 03:12 UTC – 15:12 UTC` (12h00m across four parallel Astra tracks: `M1`, `M2`, `M3`, `M4`)  
**Repository / Branch:** `xa8zz/erdos-harness` (`erdos-872-order`)  
**Track Final Heads:**
- `M1` (`erdos-872-order-m1-exact@d60bb18`): [`m1-exact/FINAL-M1.md`](m1-exact/FINAL-M1.md)
- `M2` (`erdos-872-order-m2-upper@5447509`): [`m2-upper/closeout.md`](m2-upper/closeout.md)
- `M3` (`erdos-872-order-m3-lower@95f8f66`): [`m3-lower/FINAL.md`](m3-lower/FINAL.md)
- `M4` (`erdos-872-order-m4-oracle@a071d8b`): [`m4-oracle/marathon-close.md`](m4-oracle/marathon-close.md)

---

## 1. Main Verdict

Define the saving exponent for starter $i \in \{P, S\}$ by
$$\alpha_i(N) := \frac{\log(N / L_i(N))}{\log\log N}.$$

**We did not determine the exact limiting value $\alpha^*$ or prove that $\lim_{N\to\infty} \alpha_i(N)$ exists.** However, the moonshot unconditionally proved **both-starter asymptotic exponent equality**, established a **strictly tighter audited minimax enclosure of width $< 0.001616$** ($>618\times$ compression vs $[0, 1]$), and **settled the central structural fork**: the true empty-board game **strictly separates below** the unrestricted full-clone pressure crossing $c_{\text{clone,full}}$ for both starters.

### Audited Unconditional Theorem (M4 Independent Blind Audits Passed)

For **both starters** ($i \in \{P, S\}$), $\liminf_N \alpha_P(N) = \liminf_N \alpha_S(N) =: \ell$ and $\limsup_N \alpha_P(N) = \limsup_N \alpha_S(N) =: u$ (`56a79a9`), and there exists a fixed (nonnumerical) constant $d' > 0$ such that:
$$\frac{48007}{80000} = 0.6000875 \;\le\; \ell \;\le\; u \;\le\; c_{\text{clone,full}} - d' \;\lt\; c_{\text{clone,full}} \;\le\; \frac{96253648513402881}{159968636582790500} = 0.6017032498966607\ldots$$
with the separately audited ideal-pressure lower bound
$$0.601 < c_{\text{clone,full}}.$$

**Consequence:** For every $0 < d_0 < d'$, actual game lengths satisfy $L_i(N) > N / (\log N)^{c_{\text{clone,full}} - d_0}$ for all sufficiently large $N$ regardless of who moves first. **No adaptive or phased Shortener policy can attain the unrestricted clone crossing $c_{\text{clone,full}}$ from the empty board.**

- **Unconditional Shortener floor ($0.6000875$):** M2 `082be77` + `5febc45`, M4 independent blind audit PASS `25c9100` (zero-cache exact regeneration + whole-word Hölder $21^7 R^{23993} < 2^{24000}$).
- **Unconditional strict empty-board separation ($u \le c_{\text{clone,full}} - d'$):** M3 `d479025` (with addenda `d0758ca`), M4 independent whole-proof blind audit PASS `0656487` (building on the previously M4-audited Hour 7 physical guard/endpoint and all-rank ideal-pressure theorems `f4246f0`, `5330aaf`).
- **Audited ideal crossing bracket ($0.601 < c_{\text{clone,full}} \le 0.6017032498966607\ldots$):** M1 `60233af`, M4 independent blind audit PASS `399772f` (including byte-identical 7,077,888-cell regeneration). Note: $0.601 < c_{\text{clone,full}}$ is a lower bound on the *ideal clone pressure crossing*, **not** an actual-game Shortener lower bound.
- **Late M1 self-verified refinement (not re-audited by M4):** M1 `13ebe1a` / `d60bb18` further tightened the directed ideal enclosure to $0.60108794 < c_{\text{clone,full}} \le 96252449402301881 / 159968636582790500 = 0.6016957539829202\ldots$ (19,267,584 directed cells, exact rational Hölder check).

---

## 2. Structural Architecture & Key Theorems Proved

1. **Exact Reductions & Global Equivalence (Hours 1–3):**
   - Exact monotone $(D, U)$ endpoint equivalence (`a508d66`).
   - Unconditional both-starter exponent equality $L(N)/L_S(N) = (\log N)^{o(1)}$, global $S=2$ optimality, and Rankin prime deletion (`56a79a9`).
   - Radical retraction to the unweighted Hanner mean $m(K_N)$ on the pure squarefree rough knapsack complex $K_N$ (`c02956a`).
2. **Hierarchy of Crossings & Composite Essentiality (Hours 5–9):**
   - Strict separation between pure-prime and composite Schinzel roots: $c_{\text{clone,full}} < 0.61 < c_{\text{clone,pure}} < 0.625$ (`01cbb96`, `f027d8d`, M4 PASS `488c334` / `d90d4b3`), proving composite Schinzel roots are strictly essential for optimal Shortener play.
   - Unrestricted static wall: $c_{\text{joint-static}} < c_{\text{clone,full}}$ with no root-rank cutoff and arbitrary exterior-root context (M4 `256a382`, `e8c8062`).
   - All-rank clone-pressure ceiling $u \le c_{\text{clone,full}}$ via the stopped one-physical-footprint joint multi-axis ES shadow guard (zero exponent haircut on $b/(b+1)$, M1 `2469097`, M3 `3ba4bfa`, M4 PASS `f4246f0`) and all-rank $\lambda = 2/5$ renewal (M3 `977652c`, M4 PASS `5330aaf`).
   - Strict empty-board separation $u \le c_{\text{clone,full}} - d'$ (M3 `d479025`, M4 PASS `0656487`).
3. **Exact Finite-Type Adaptive Stock Theory & Prepared Positive-Mass Separation (Hours 10–12):**
   - **Exact complete one-hit & multi-hit stock minimax:** M1 (`13ebe1a`, `d60bb18`) and M2 (`744d99c`) solved every finite complete one-hit stock menu via recursive face-price LP with constructive matching $P$/$S$ strategies to uniform $O(1)$ error, and M1 extended bounded-error convergence to complete multi-hit menus. Exact six-type LP confirms M2's $K_4$ hand coefficient $449/11$ is optimal in its count relaxation.
   - **Prepared positive-volume adaptive vs. static separation (local/prepared only):** M2 (`7018f36`, `491591b`, two independent hostile audits passed) proved adaptive pricing strictly beats every fixed identity-specific supportwise price by $> 0.013 \sum_s M_s/s + o(1)$ on a positive-reciprocal-mass, physically prepared rank-3 full-prime-interval portfolio using actual pad-pair blockers. M2 simultaneously proved the concrete obstruction to forcing that prehistory from empty: $P$ can block a complete direct pair-ban on every retrospective $\eta n$ pad subpool in only $O_\eta(n)$ turns.
   - **Forbidden-subgraph boundary for rank-2 synchronized stock models:** M3 (`da02313`, `acd8247`) proved diamond-free $\iff$ static supportwise pricing is universally exact; 5 types are necessary and sufficient for adaptive-vs-static separation in that model.
4. **Exact Physical Marked-Subtotal Values (Subtotals Only — Not Whole-Game Length):**
   - **All unweighted top-half semiprimes (empty board, both starters):** $(1/4 + o(1)) W_N \sim N \log\log N / (8 \log N)$, and on any slab $1/3 < a < b < 1/2$, $W_{a,b}/6 + o(N/\log N)$ empty vs. $W_{a,b}/2 + O(1)$ prepared (M4 `ad128c4`).
   - **Open harmonic triples ($1/4 < a < b < 1/3$):** $W_N^3/96 + o(1)$ empty vs. $W_N^3/12 + o(1)$ prepared (M3 `b397292`).
   - **Unweighted top-half triples (open sector near $(.27, .31, .42)$):** $T_N/24 + o(N/\log N)$ empty vs. $T_N/2 + O(1)$ prepared with $T_N \sim c N/\log N$ (M3 `5b9e956`).
   - **Two-anchor unit upper-shell subtotal (both starters):** $169n/4 + O(1)$ empty, exact finite scores $45$ (S-first) and $50$ (P-first) on a literal 130-tag 11,275-bit board — accompanied by $\ge 9n - O(1)$ fresh unmarked upper-shell receipts that concretely obstruct naive uncoupled portfolio transfers (M1 `13ebe1a`, `d60bb18`).

---

## 3. Selective Tier-2 Lean 4 Formalization (M1, `v4.28.0` / Mathlib)

19 public finite algebraic/combinatorial theorems compiled cleanly with `lake env lean -DwarningAsError=true`, zero `sorry`, and `#print axioms` strictly `{propext, Classical.choice, Quot.sound}`:
- `m1-exact/lean/StoppedJointShadow.lean` (8 theorems, `f871246`): exact P-then-S edge update, weighted codegree bound, exponential price update, $\exp(z - z^2) \le 1 + z$, monotonicity under deletions, stopped survivor loss bound.
- `m1-exact/lean/SavedGross.lean` (5 theorems, `14e780c`): `signed_splice`, `small_stake_defect`, `weighted_cube_loss`, `incident_cover`, `kept_gross`.
- `m1-exact/lean/StockBooks.lean` (6 theorems, `d60bb18`): one-hit exhaustion step, phase telescoping, repaired mixed-price cover, large-stock margin, centered deficit bound, exact online rounding step.

**Scope honesty:** These formalize the finite algebraic engines only; the analytic pressure theorem, PNT/Buchstab density transfers, and whole-game exponent bounds remain human-auditable mathematical proofs + reproducible Python/rational certificates, not Lean formalizations.

---

## 4. 12-Hour Throughput vs. Verification Accounting

Exclusive foreground wall time across the four Astra tracks (parallel worker CPU not double-counted):

| Track | Recorded Exclusive Time | Theory / Proof | Empirical / Certs | Audit / Verification | Lean 4 | Total Tokens (Track + Workers) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **M1** (`d60bb18`) | 9h22m54s categorized (+~1h40m H11–H12 unsplit)* | 5h48m02s | 2h33m52s | 0h56m00s | 0h05m00s (+H11–12 Lean)* | 312.2M |
| **M2** (`5447509`) | 11h46m08s | 7h47m54s | 2h01m20s | 1h56m54s | 0h00m00s | 545.6M |
| **M3** (`95f8f66`) | 11h57m27s | 8h00m46s | 1h35m23s | 2h21m18s | 0h00m00s | 401.3M |
| **M4** (`a071d8b`) | 11h28m03s | 5h14m32s | 2h14m22s | 3h59m09s | 0h00m00s | 978.4M |
| **Total Categorized** | **44h34m32s** | **26h51m14s (60.2%)** | **8h24m57s (18.9%)** | **9h13m21s (20.7%)** | **0h05m00s+ (<1%)** | **2,237.6M** |

*Note: M1's `11:56–13:36 UTC` window (~100m, commits `f871246`–`14e780c`) was not broken into per-minute buckets in M1's final markdown; it produced `StoppedJointShadow.lean` (8 theorems), `SavedGross.lean` (5 theorems), the M4-audited `60233af` ideal crossing bracket, and the past-signed-gap / auxiliary-join proofs.

---

## 5. What Remains Open for Exact Order

1. **Existence and exact value of $\alpha^*$** inside the audited window $[0.6000875,\; c_{\text{clone,full}} - d']$ (with $c_{\text{clone,full}} \le 0.6017032499$): closing the remaining $< 0.001616$ gap requires identifying the true coupled empty-board limiting variational problem (beyond unrestricted independent clone pressure).
2. **Global adaptive vs. joint-static question on the empty board:** Does an adaptive Shortener strictly beat $c_{\text{joint-static}}$ from the empty board, or does empty-board play collapse to a static/coupled threshold below $c_{\text{clone,full}}$? M2's prepared positive-mass separation + $O_\eta(n)$ clique-blocking counterplay and M1's unmarked-shell receipt obstruction pinpoint the exact missing piece: endogenous history financing across the shared frontier.
3. **Numerical quantification of $d'$:** Turning M3/M4's audited nonnumerical strict gap $d' > 0$ into an explicit numerical upper bound $u < 0.60170325 - d'_0$ (potentially below $0.601$).
