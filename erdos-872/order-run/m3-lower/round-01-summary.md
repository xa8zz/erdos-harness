# M3 Round 1: both minimax lengths exceed \(n/(\log n)^{0.79}\)

**Target.** Break the \(1/(2e)\) gain ceiling, rather than optimize a
fixed partition into obligatory prime bands.

**Result.** The [rank-free proof](round-01-rank-free.md) retains a
\((2/5)^k\) share (up to negligible additive errors) of all upper-shell
targets with \(k-1=\lfloor(\log\log n)/8\rfloor\) small primes whose
successive *occupied* log-prime sizes grow by at least 20, followed by a
large prime. A given prime need not occupy a fixed rank. For any fixed
suffix, the largest remaining prime is above \(x^{.94}\), and the
product of all smaller ones below \(x^{.06}\), where \(x\) is the
remaining product budget. This separates children without prescribing
their bins; globally aligned batches preserve protection as the suffix
changes. Price each projection by summing over its completions, not by
assigning it one rank. The relative prephase charge is at most \(5/28\).
The additional entropy gives gain \(0.21094816089\ldots>0.21\).
Thus \(\min(L,L_S)\gg n/(\log n)^{.79}\) **against arbitrary legal
play**. No claim that an exact critical exponent exists or equals .79.

**Verification.** `uv run --with sympy python check_rankfree.py` ran in
1.12 seconds with cached dependencies. It checks the rational retention
and strict exponent margins, a discrete hard-rod count, and replay
legality on actual integers. The 108 dense small games use every legal
integer as a possible Shortener move; eight sparse variable-rank games
exercise 84 mixed-rank cell assignments, 791 fat claims, four compound
prohibitions and four virtual claims. They test legality, **not** finite
evidence for a limiting exponent; the sparse games need not themselves
give a positive asymptotic-style lower constant. A discarded small stress
fixture failed capacity when it used unseparated primes and an insufficient
residual budget: mere rank ambiguity does not justify fattening. Conditions
(1)–(2) are part of the theorem.

Two independent read-only audits checked the arithmetic, one-reply routing,
prior-carrier immunity, prices, shell injection and error sums; a further
read of the written proof prompted explicit local continuation through
virtual claims. One auditor constructed a counterexample to the **weaker**
claim that the root's `.94/.06` split alone implies the dyadic batch
bound; the \(n^{o(1)}\) cutoff on the small part supplies that missing
last log gap here. No full Lean formalization or independent external
publication check.

**Wall clock, first proof checkpoint:** 03:12:02–03:29:40 UTC =
17m38s. By primary activity: theory, design and proof 9m56s; empirical
falsification, implementation and replay 4m03s; audits, routing and
checkpoint checks 3m39s; Lean 0m00s. Empirical intervals were
03:15:45–03:17:38, 03:21:04–03:22:35 and 03:23:01–03:23:40; audit
intervals 03:17:38–03:18:24, 03:22:35–03:23:01 and 03:27:13–03:29:40.
Concurrent auditor CPU times are not added to elapsed time.
