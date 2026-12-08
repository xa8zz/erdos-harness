# M1, first checkpoint: common duals and what a limiting state must remember

**Verdict.** Neither existence nor value of a common opening-game
exponent has been established. The two true finite-game certificates
can use the *same* entropy functional, and the two existing renewal
operators can use the *same* clock. They do not yet use the same game.
Three specific results guide the next attempt:

1. **Exact method ceiling.** On any long range of capacities, a nested
   family of batches cannot have uniform normalized inverse batch-size
   cost smaller than \(1/\log2\), even with arbitrary branch arities,
   unequal splitting or randomized phases. Each split into \(d\) pieces
   buys at most \((d-1)\log2\) entropy per member. M3's final staggered
   construction `011b014` attains the constant; its uniform-debt renewal
   gain .308482 (length exponent .691518) cannot be improved just by
   searching for better uniformly priced nested partitions.
   [Proof and exact scope.](round-01-packing-ceiling.md)
2. **Exact reachability and an exponent-scale obstruction.** Every
   finite convex divisibility family is a true residual up to a common
   prime multiplier, with any prescribed number of disjoint copies.
   For each fixed \(r\), two true residuals on the same board match
   the counts for *each individually identified divisor supported on at
   most \(r\) primes* and fixed-bin profiles; their S-start continuations
   differ by \(\gg_r\log n/\log\log n\). The missing high-order blocker
   almost wipes out the targets in one state and hits none in the other.
   This is an all-states multiplicative no-go, **not** a bound on
   opening play, nor a barrier to additive opening-scale approximations.
   [Realization](round-01-residuals.md), [moment construction](round-01-moment-wall.md).
3. **Exact primal/dual ledger.** For terminal \(A\), the log-density
   cost \(-\log\mu_n(A)\) equals both the minimum relative entropy of
   a sampler supported on \(A\) and the maximum guaranteed likelihood
   ratio in log units on \(A\). The two strategy quantifiers in the
   original game give the two sides; prime-band conditioning gives an
   exact additive cost. M2's gain/loss in coupon pressure and M3's
   gap/debt renewal can both be expressed with discount
   \(e^{-(1-\alpha)s}\), but proving a block value shared by both still
   requires control of cross-band actions and move order.
   [Entropy and pair slopes](round-01-primal-dual.md),
   [transfer, ideal-cap roots, and missing bridge](round-01-transfer.md).

**Oracle handoff.** Use the labelled monic \(\mathbb F_2[t]\)
divisibility game of degree at most \(M\) as a nondegenerate surrogate;
its \(2^{M+1}-2\) vertices, exact Euler product and harmonic intensity
\(\sim1/i\) survive the limit. M4 received the model. It is *not* a
proved universality bridge. [Specification](round-01-oracle.md).
The uniform normalized grid with rounded-up costs at \(M=o(\log n)\)
was independently ruled out by M4.

**Verification.** Plain Python, no Lean. Checks include 20,152
true \((n,\text{live state})\) Bellman cases; replay of all 81 convex
nonempty three-prime Boolean families and several power-containing
families; exact rational moment checks through order seven and all
729 labelled tops per side of a concrete order-two example; 600 random
refinement trees and 2,400 exact endpoint checks. On A3's fixed
100,000-integer matchup, 1.23531 of the terminal cost's 1.67610 nats
are invisible to four-bin pooled prime profiles. This diagnostic is
not minimax evidence. The proofs here are informal mathematical ones,
not independently formalized.

**Wall clock (UTC; exclusive dominant activity).** Dispatch 03:12:00
to the final ceiling verification at 03:58:58: **46m58s**. Theory,
proof and synthesis: 03:17:33–03:23:19, 03:25:00–03:33:57,
03:34:52–03:38:04, 03:40:41–03:46:46, 03:48:01–03:51:50,
03:56:42–03:57:53. Empirical implementation and checking:
03:23:19–03:25:00, 03:33:57–03:34:52, 03:38:04–03:40:41,
03:46:46–03:48:01, 03:57:53–03:58:58. Audit, source and independent
comparison: 03:12:00–03:17:33, 03:51:50–03:56:42. This is **29m00s
theory, 7m33s empirical, 10m25s audit, 0m00s Lean**. Concurrent CPU
work is not added. Final branch packaging follows the evidence cutoff.
