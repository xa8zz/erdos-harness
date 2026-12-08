# Radar checkpoint: the incumbent policy saddle was not stable

**Target.** Test whether the old finite slope near .82 survives
counter-strategies, and whether exact labelled log-prime models locate an
arithmetic exponent. **Result:** the best tested integer pair has a finite
slope near .70, not .82, but the data do not identify any critical exponent. Even
with correct multiplicities, a sublogarithmic number of ceiling-rounded
bins provably gives the wrong exponent. The subsequent .69231 lower-bound
certificate makes the distinction concrete: the .709 finite P-first slope
is already **above** the permissible arithmetic exponent if it exists.

## Full integer boards: successive responses

All numbers below are moves to exhaustion on \(\{2,\ldots,n\}\), not
projections or counts of a selected target family.

| P-first matchup | \(10^6\) | \(10^7\) |
|---|---:|---:|
| Old squared burn vs topkill | 156,767 | 1,385,947 |
| Same upper-half rule, composite weight .10, vs topkill | 200,751 | 1,808,886 |
| Maximal-carrier cubic/rank-weighted P vs topkill | 202,600 | 1,907,617 |
| Same P vs inverse-degree/prime-premium S | **181,648** | **1,628,724** |

The last P rule takes a **currently maximal** \(x\) maximizing
\[
\frac{\sum_{d\mid x,\ 1<d<x,\ d\text{ live}}
          u(d)^3\,4^{1-\Omega(d)}}{\lfloor n/x\rfloor},
\]
where \(u(d)\) counts live strict multiples. The quotient's denominator
is simply \(\lfloor n/x\rfloor\), penalizing small interior choices.
The last S rule prices a live multiple \(t\) by
\(\operatorname{round}(65536\cdot 3/(2+\deg_{\rm live} t))\), sums
over live strict multiples, and multiplies a prime candidate's sum by
1.5. This penalizes targets still covered by alternative blockers and
favors eliminating a live prime before P can use it.

The change is not just an opener. Against topkill on \(10^6\), during P
turns **101–1,000**, original burn-squared disarms **299** live primes;
the .10 rule disarms **900**. Neither disarms two primes on any one of
those 900 turns. The latter disarms *fewer* composites (13,339 rather
than 14,152). The proximate gain here is choosing one meaningful prime
on almost every turn, not packing ever larger same-band batches.
Explicit pair bonuses across several log-log band widths were screened
separately; at \(10^5\) they moved the robust pair's 20,441 to at most
20,549 against the selected S in the tested roster. Changing the first
move to 360,360 and then using the .10 dynamically maximal rule gives
**202,982** vs topkill at \(10^6\).

On the other side, inverse-degree weighting and finite S openings do
beat old burn-squared's 156k threshold, but narrowly: **155,996** at
\(10^6\). The verified continuation is
`w-a-1-2-0-0.5~p1`, with prefix deviations on S turns
3, 21, 22 and 25 (`47,233,271,269`, respectively; the complete forced
history is in `deviations-continued.csv`). This is an opponent-specific
opening book, **not** an unrestricted Shortener guarantee or a major
shortening theorem.

The identical 7×9 grid at \(10^3,3\cdot10^3,\ldots,10^6\) supplies
882 complete games. At \(10^6\) its pure policy saddle is
**181,648 P-first / 148,894 S-first**. The S-first minimizing column
reranks its top two choices by a one-move potential rather than using
the simpler fixed column in the scaling table. The 19 separate
exploratory sweeps record another 2,265 matches (300 P and 368 S
policy strings; **not** their cross product).

## What the slopes actually say

For the same cubic/rank-weighted P and simple inverse-degree S across
**nine** sizes \(10^3\) through \(10^7\), least squares against
\(\log\log n\) gives \(\alpha=.70891\) P-first and .66670 S-first.
The last \(3\cdot10^6\to10^7\) secants are .73470 and .75148.
The starter ratio is 1.2183 at \(10^6\), 1.2206 at \(3\cdot10^6\),
and 1.2222 at \(10^7\). In A3's **true** exact table, the ratio is
between 1 and \(37/28\) across the 191 solved board sizes; the median
is \(11/9\). At \(n=200\) it is \(69/57\). The table does not
interpolate \(192,\ldots,199\).

**Named obstruction: second-order non-identifiability.** Fit
\(L/n=C(\log n)^{-\alpha}(\log\log n)^\gamma\) to those same nine
deterministic P-first data points. At \(\alpha=.551,.65,.70,.75,.79\)
the maximum relative errors are respectively **1.18%, 1.05%, 1.02%,
1.09%, 1.15%**. The fitted log residual at each board is affine in the
fixed \(\alpha\) (ordinary linear regression onto \(1,\log\log\log n\)),
so the two endpoint error bounds control the entire interval.
Even perfect knowledge of these matchups does not
separate the current minimax window. Nor do these experiments establish
existence of a limiting minimax exponent or equality of the two starts.

## Which finite-game observations survive an exact test?

* **Labelled weighted simplex:** 113 initial exact boards
  (two starter values per board), and 5,538 opening-spectrum rows on 93 solved
  boards, covering one/two-label, squarefree/full-powers and actual
  prime-count variants. Deeper all-one powers: at \(M=10\), 138
  vertices give `(23,16)`; \(M=7,b=(2,1,\ldots,1)\) gives
  `(20,12)` on 119 vertices. At \(M=3,b=(3,1,1)\) two reachable
  boards with **the same histogram of full per-bin multiplicity
  partitions** have distinct P values 8 and 9.
* **Rounded prime multiplicities are insufficient:** for *every*
  \(M=o(\log n)\), uniformly ceiling-rounding the costs of all actual
  primes gives \(n/(\log n)^{1+o(1)}\) for both starters. For fixed
  \(M\) both values are asymptotic to \(\pi(n)\). `rounded-wall.md`
  gives the Euler-product proof, an exact all-multiplicities \(M=2\)
  solution, and the histogram counterexample. This refutes the proposed
  iterated limit, not every discrete approximation.
* **Polynomial arithmetic:** monic \(\mathbf F_2[t]\) polynomials avoid
  that fixed-bin collapse, with one limit \(M\to\infty\) and exact
  Euler product \(1/(1-2z)\). Exact \((P,S)\) values at
  \(M=1,\ldots,6\) are `(2,2),(4,3),(7,5),(12,9),(21,16),(41,28)`.
  At \(M=7\), **S-first is exactly 52**; P-first is certified only
  in **[52,107]**. `poly-exact/` gives certificates
  and their scope. Separately, `poly-policy/` has 4,160 completed
  matches at \(M=8,\ldots,20\) with two label orderings. At \(M=20\)
  (2,097,150 vertices), the restricted row-maximin is 309,315/230,052
  under ordinary labels and 310,069/233,494 with reversed within-degree
  ties. This is strong finite evidence that arithmetic and polynomial
  games must be compared under matched policies; it is **not** a
  universality theorem.
* **One-sided exact minimax:** restricting only S, on *every* turn,
  to a currently divisibility-minimal move preserves the observed true
  values for both starts at **all 191 solved full-board sizes**, i.e.
  \(2\ldots191\) and \(200\) (see
  `extrema-minS.csv`, `extrema-small.csv`, `extrema-200.csv`). At
  \(n=200\) the restricted values are again `(69,57)`. By contrast,
  restricting only P to current maxima first loses a move at \(n=30\)
  P-first; the loss reaches two at \(n=68\). A universal minimal-S
  dominance argument is **false**: on \(n=18\) after the legal
  P/S/P prefix `4,7,15`, S faces `6,9,10,11,13,17,18`. Its only edges
  are `6|18` and `9|18`. The nonminimal `18` gives five more moves;
  every minimal choice gives six. This is a surviving full-start
  hypothesis, not a hereditary reduction.

**Blind audits:** `audit-m3-rankfree.md` records the clean pass on M3's
both-starter \(n/(\log n)^{.79}\) lower bound, including 2,856 real
integer counterfactuals and 109,136 future proposals checked.
`audit-m3-renewal.md` audits its stronger \(9/13\) successor.
No Lean work was invoked. The exact and policy oracles have independent
reference checks; reproduction commands and scoring definitions are
in `README.md` and the two polynomial directories.

**Verification totals.** The primary machine's final C++ build used
`-Wall -Wextra -Werror` and matched 256 independently reconstructed
integer-game traces (11,004 moves), 232 raw one-sided extrema values,
and the million-board fixed-pair counts. Labelled simplex brute force
checked 23 small boards and 364 forced starter-option values; a second
implementation of the polynomial engine checked all labelled spectra
through degree 4. The independent polynomial long-division policy
checker also passed locally through degree 7 (2,240 traces / 44,123
moves); the upstream polynomial worker checked through degree 10.

**Wall clock, UTC.** The evidence cutoff was **04:04:10**, after both
assigned blind audits, the merged 191-size extrema comparison, the
nine-size arithmetic fits and both polynomial handoffs. From 03:12:00:
**52m10s** total = **8m00s theory/modeling**, **34m56s solver,
empirical implementation/runs and evidence packaging**, **9m14s
assigned blind audit**, **0m00s Lean**. By dominant activity the
theory blocks were 03:14:15–03:18:47, 03:23:40–03:24:51,
03:27:25–03:28:10 and 03:39:43–03:41:15. Audit blocks were
03:32:36–03:37:03 and 03:57:09–04:01:56. All other time, including
checkout/intake, coding additional falsifiers and verification of the
oracles themselves, is in the solver/empirical bucket. Concurrent solver
processes and the two polynomial workers are not added to elapsed time.
Final Git publication is outside that evidence cutoff.
