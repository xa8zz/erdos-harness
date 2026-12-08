# A1 Round 2: a power lower bound for either starter

**True minimax.** For all sufficiently large $n$, both turn orders satisfy
$$
 L(n),\,L_S(n)\ \gg\ \frac{n}{(\log n)^{17/20}}.
$$
The estimate counts only exact plays of selected odd upper-half targets,
but the strategy that guarantees them also plays lower-half composites.
In conjunction with a power upper bound this places the length in
$n/(\log n)^{\Theta(1)}$; it does **not** determine a matching exponent.

**Why this is not ordinary Cartesian tensoring.**
On some full arithmetic grids a projection sweep caps *every* exact-target
strategy at the old $2^{-(2^k-2)}$ fraction from the empty history. Even
arbitrary carriers can have doubly exponentially small exact yield there.
See [the projection-sweep obstruction](round-02-projection-sweep.md).
The positive construction instead spaces the *numerical size* of primes:
when a large prime is omitted, its product budget can be spent on many
alternatives in the smallest occupied part.

**Positive proof.** [Tagged batches](round-02-power-lower.md) protect a
whole batch using one carrier. Distinct powers of a tag prime make the
carriers incomparable; nested batches ensure a prior damaging reply can
be charged to a single ordinary assignment. Within a node all good
projections share a single priority queue. Between nodes a half-draft
keeps open fibers alternating; only the threatened local game needs a
response. [The refinement](round-02-gap-optimization.md) retains inherited
half-draft discounts and requires big log gaps only on actual target
tuples. Neighbor gap failures cannot coincide. Its numerical exponent
gain $0.15194157\ldots$ leaves room for the clean $3/20$ statement.
After a Shortener opener $y$, choose the tag prime $\ell\nmid y$;
the same argument loses at most one negligible opening charge.

**Verification boundary.** A1 independently reran the exact slot tests,
5,000 weighted projection-phase states, 100 full product sweeps, 7,358
tagged batch cells with 4,830 legal hostile moves, two sets of discounted
pricing checks, and the exact discrete adjacent-gap recurrence. The full
integer scheduler ran on 64 Prolonger-first and 28 Shortener-first small
boards (proper and truncated shells; S-first tags $2,3,5,7$). These small
boards test legality, not the positive asymptotic constant. Independent
sprint audits found no counterexample. The full analytic and recursive
power theorem is a human-readable proof, **not** an end-to-end Lean
theorem; independent A4 Lean work covers finite ingredients.

**Time.** Round 2 ran 01:45–02:30 UTC, 45 minutes: 35 minutes on theory,
proof, and audit; 10 minutes on empirical falsification, scripts, and
replays; 0 minutes on A1-owned formal verification (minute-rounded
activity allocation). Round 1 separately took 36 minutes (28/8/0).
