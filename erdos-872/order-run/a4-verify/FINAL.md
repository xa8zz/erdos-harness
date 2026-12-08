# A4 final: what is proved, audited, and still open

For Prolonger first **and** for Shortener first, the audited mathematical arguments give
\[
 n/(\log n)^{0.85}\ \ll\ L_\star(n)\ \ll\ n/(\log n)^{0.55}.
\]
Thus \(L_\star(n)=n/(\log n)^{\Theta(1)}\). The exact exponent, its existence as a limit, or an asymptotically equivalent function is not established. This is a minimax result against every legal opposing strategy, not an empirical fit.

| Result | Evidence |
| --- | --- |
| Exact finite lower \(\sum_{t\in F}2^{-(\tau(t)-2)}\le L(n)\) on any upper-half family | Fully checked against upstream `Erdos872.L`: `OrderAudit.upper_half_target_sum` |
| Power lower A1 `fe70fa1`, both starters | [Independent audit](round-02-latest-exponents.md) and [base-strategy audit](round-02-tagged-lower-audit.md). Lean checks actual tagged divisibility for any prime tag, incomparable strict supports, retained pivot immunity, one-skinny exclusion, alternative opener, and the spacing-probability induction. Independent sparse-family test: 79,046 real divisibility and 56,060 one-skinny checks. The full recursive strategy and PNT/Mertens synthesis are not a Lean theorem. |
| Power upper A2 `ff73513`, both starters | [Final transfer audit](round-02-latest-exponents.md), [majority audit](round-02-majority-audit.md), [earlier core](round-01-a2-audit.md). Lean checks actual robust restarts on sifted projection boards, the exact arithmetic root bijection and dilation, arbitrary group-preemption traces, the full factorial antichain resource, variable prices, both-starts envelope, and nonnegative transfer iteration. The external cubature bounds still require the mathematical analytic proof. |
| 49-type endpoint | Independent replay of the complete directed integer/interval calculation returned \(1.997069139689<2\). The exported exact matrix and integer witness also pass all 49 strict row comparisons by Lean kernel reduction (`Transfer.certificate550`, no native-decision axiom). |
| Fallbacks | The July T2 draft survives audit; [one-band fixed-depth 0.48](round-02-descendant-pricing.md) has an independent interval certificate and uses no type cubature. |

All Lean declarations import the pinned formal-conjectures revision `000affb1` (Lean 4.33.1); see [the package](lean/README.md). `lake build && lake env lean Check.lean` checks the named finite joints, not a wholesale claim that all their analytic applications have been mechanized.

**Clean verification:** discarded every downstream `.lake/build` product, leaving the pinned upstream/mathlib caches intact. The final combined build passed in **57.13 s** (9,015 dependency targets); all **41** named `#print axioms` closures were checked. Their union was exactly `propext`, `Classical.choice`, `Quot.sound`; the two concrete integer matrix certificates depend only on `propext`. No local postulate, `sorryAx`, or trust-compiler/native-decision axiom occurs in these closures.

**Elapsed time (UTC, one primary activity per interval; background processes not double-counted).**

| Work period | Infra / package | Theory / adversarial audit | Empirical / reproductions | Lean / verification | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Round 1, 01:09:32–01:41:30 | 02:37 | 07:26 | 02:02 | 19:53 | 31:58 |
| Round 2, 01:41:30–02:37:06 | 03:12 | 27:42 | 07:30 | 17:12 | 55:36 |
| Total through final kernel check | **05:49** | **35:08** | **09:32** | **37:05** | **1:27:34** |

The sprint's announced 01:08 start preceded this machine's first workspace action. Times are wall-clock task-switch accounting, not CPU time; the final git publication follows the verification checkpoint.
