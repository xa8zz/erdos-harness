# A2 Round 2 · both minimax lengths at most \(N/(\log N)^{0.551}\)

**Verdict.** The adaptive Shortener construction proves
\[
      \max(L(N),L_S(N))\ll N/(\log(2N))^{0.551}.
\]
This is against **all** Prolonger strategies, not a heuristic matchup.
The proof is asymptotic; its fixed block depth and starting threshold
can be enormous. It does not identify the true order. Together with
A1 `fe70fa1`, the sprint's window is \(N/(\log N)^{0.85}\ll
L(N),L_S(N)\ll N/(\log N)^{0.551}\).

**Where the gain comes from.** A cheap global move at a shared divisor
kills entire descendant subtrees in many distinct future root games.
Price terminal tags several levels ahead, process divisor-size bands in
ascending order, then draft the remaining roots adaptively. Prime
preemptions in one band have a discrete bias. The same per-reply
budget also pays for majority-prime products; an antichain argument on
the smaller factors gives pair cost \(4xy\) without weakening any
prime coupon. A matrix accounts for the next root's type instead of
pretending a prime and a composite child leave the same descendants.

| Milestone | Evidence |
|---|---|
| \(0.5019\), prime coupons alone | `round-02-layer-core.md`, `round-02-half-log.md`; A4 independently audited the proof and checked finite lemmas in Lean |
| \(0.53\), shared composite divisors | `round-02-divisor-coupons.md`; prefix density recursion, rigorous lower sums for savings |
| \(0.545,\ 0.55,\ 0.551\), child-conditioned prices | `round-02-transfer.md`; explicit positive integer matrix witnesses |
| Method ceiling, **not** a game lower bound | `round-02-ceiling.md`; exact pressure characterization. These prime-only coupons cannot certify \(0.542\), and the specified majority-divisor coupons cannot certify \(0.63\), at *any* block depth |

**Reproduce the headline bound:** `python3 transfer_certificate.py .551
--rich-prefix --prefix-grid 4800 --cap-grid 48000 --grid 4608 --bins 96`.
The 97-type matrix gives maximum rationally verified ratio
\(<1.999408114<2\); the 49-type \(c=.55\) run gives \(<1.997070\).
The native routine uses directed integer bounds; its
compiler is the only extra requirement. `coupon_ceiling.py` independently
certifies the three-rank lower pressure \(>2.02806848\) at \(c=.63\).
`transfer_child_audit.py` checked 3,011 distinct-factor profiles and the
Shortener-first embedding through \(N=20\). Additional finite and
arithmetic checks, and what has and has not been formalized, are listed
in the cited notes. The full analytic theorem is not claimed as a
Lean theorem.

**Independent assignment:** `audit-a1-power-lower.md` records the attack
on A1 `a7e133d` and follow-up spot-check of `fe70fa1`, including the
original rounding issue and the valid sharper exponent for both starts.

**Wall clock, UTC, dominant task by interval (not CPU minutes).**
Round 2 ran from Round 1's \(0.431\) push at 01:36:39 through the final
97-type certificate at 02:38:47: **62m08s**. Theory/proof: **37m36s**
(01:36:39–01:47:36, 01:50:20–02:05:33, 02:18:28–02:20:47,
02:21:42–02:26:41, 02:29:30–02:31:39, 02:32:25–02:34:24).
Assigned A1 adversarial audits: **7m18s** (02:11:55–02:18:28,
02:28:45–02:29:30). Empirical checks, certificate implementation/runs
and evidence packaging: **17m14s** (the remaining intervals). A2 Lean:
**0m**; A4's separate work is excluded. Parallel jobs are not double
counted. Including Round 1: **90m47s** to the final evidence,
**56m15s theory, 27m14s checks/certificates, 7m18s assigned audits**.
