# Endpoint core freeze: matched integer-board games

For the nominal cutoff \(Y=\lfloor \sqrt n/\log^2 n\rfloor\), the forced
core priority changes **no move** in any of the 72 matched comparisons.
There were 24 S turns at which the gate was eligible; the unrestricted
policy already chose its best legal core move on every one. This is
agreement of the selected policies, not evidence that a restriction
never costs anything or that any policy is minimax.

These are complete plays on \(\{2,\ldots,n\}\) of the oriented endpoint
game from M1's `a508d66`. P chooses a currently maximal live vertex and
claims its live ideal into \(D\); S chooses a currently minimal live vertex
and claims its live upset into \(U\). The score \(v\) is the number in
\(D\cap(n/\log^2 n,n]\), using natural logs. `plies` is only telemetry.
In a force run, while any core vertex is live, S uses the same policy but
may choose only from live minima in \([2,Y]\); P is never restricted by
the core gate. A live core always contains a legal minimum because the
core is a downset. After clearance the two policies use the ordinary
rules again. The control computes the same gate diagnostics without
changing its choice.

## Primary results

Ranges are over the four P–S policy pairs for each board starter. The
force and control numbers agree row for row. \(Y=0,1\) means an empty
core, cleared at ply zero, with no tracked large-prime region.

| \(n\) | \(Y\) | Clear ply | Untouched prime roots at clearance | P-first \(v\) | S-first \(v\) |
|---:|---:|---:|---:|---:|---:|
| 1,000 | 0 | 0 | 0 | 318–343 | 187–192 |
| 3,000 | 0 | 0 | 0 | 850–906 | 489–502 |
| 10,000 | 1 | 0 | 0 | 2,511–2,676 | 1,407–1,576 |
| 30,000 | 1 | 0 | 0 | 7,014–7,394 | 4,118–4,214 |
| 100,000 | 2 | 1 | 4,459 | 20,904–22,094 | 12,414–13,246 |
| 300,000 | 3 | 1–2 | 16,405 | 58,694–61,338 | 32,069–37,565 |
| 1,000,000 | 5 | 1–2 | 60,514 | 182,679–193,006 | 104,870–117,540 |
| 3,000,000 | 7 | 1–2 | 180,770 | 476,717–546,473 | 302,011–334,770 |
| 10,000,000 | 12 | 1–3 | 598,160 | 1,478,518–1,702,141 | 849,609–1,050,081 |

At \(10^7\), every policy leaves all 598,160 eligible roots live at
clearance, but \(D\cap[2,Y]\) and the eventual scores differ. The
`untouched_v` column is the score of vertices **still live in the
untouched fibers at clearance**, tallied at game end. `remainder_v`
includes both the score already banked at clearance (29–78 at this
scale) and subsequent score outside those snapshot components.

| Starter | P | S | \(D\) core mask (hex) | Untouched live vertices | Untouched \(v\) | Remainder \(v\) | Full \(v\) |
|---|---|---|---|---:|---:|---:|---:|
| P | raw | raw | `7ff` | 1,421,957 | 690,735 | 1,011,406 | 1,702,141 |
| P | raw | tail | `7ff` | 1,421,957 | 961,523 | 702,552 | 1,664,075 |
| P | tail | raw | `7bf` | 1,391,907 | 561,049 | 968,138 | 1,529,187 |
| P | tail | tail | `7bf` | 1,391,907 | 773,954 | 704,564 | 1,478,518 |
| S | raw | raw | `2aa` | 921,704 | 495,290 | 554,791 | 1,050,081 |
| S | raw | tail | `2aa` | 921,704 | 561,584 | 462,808 | 1,024,392 |
| S | tail | raw | `22a` | 901,586 | 470,463 | 379,146 | 849,609 |
| S | tail | tail | `22a` | 901,586 | 503,626 | 347,664 | 851,290 |

The nominal gate mostly tests a one-to-three-ply opening. Even at
\(10^7\), 41–63% of \(v\) lies outside these snapshot components,
depending on the policy pair. The experiment does not estimate a
theoretical exponent or show that the remainder is asymptotically small.

## Cutoff sensitivity

At \(10^5,10^6,10^7\), the alternative cutoffs were respectively
\((1,4,9),(2,10,20),(6,24,48)\). The gate changed a move in **one of
36** comparisons: P-first raw/raw at \(n=10^7,Y=48\). It first differs
at ply 6: S takes 27 under the gate; in the control S chooses 53 and P
claims 27 via 6,510,591 on the next ply. Clearance moves from ply 7 to
ply 6, keeping all 645,915 roots untouched but removing 12,881 live
fiber vertices from the snapshot, one cofactor 27 per root with
\(q\ge27\).

| \(n=10^7,Y=48\), P-first raw/raw | Control | Force | Change |
|---|---:|---:|---:|
| Full \(v\) | 1,702,141 | 1,706,151 | +4,010 |
| Untouched \(v\) | 1,034,513 | 1,032,367 | −2,146 |
| Remainder \(v\) | 667,628 | 673,784 | +6,156 |

So faster clearance reduced the measured fiber contribution in this
match but made the full result worse for S. This contrast uses a
larger cutoff than the nominal construction.

## Policies

Let \(a(x)\) and \(u(x)\) be the current strict live divisor and multiple
counts and \(t(x)\) the strict live multiple count in the scoring tail.
Ties favor larger labels for P and smaller ones for S.

- **P raw:** the prior matched M4 score `p-u0-u-3-1-0.25~ord`,
  \(\sum_{d\mid x,\ d<x,\ d\ {\rm live}}u(d)^3\,4^{1-\Omega(d)}/\lfloor n/x\rfloor\).
  It admits only current maxima, including newly exposed maxima.
- **S raw:** the prior matched `w-a-1-2-0-0~p1.5`, projected to current
  minima. Sum the rounded weights \(65536\cdot 3/(a(y)+u(y)+2)\) on
  strict live multiples of \(x\), multiplying by \(1.5\) for prime
  \(x\). When all scores are zero, use the stated endpoint tie rule
  rather than the raw arena's incidental fallback ordering.
- **P tail:** score 64 for each immediate capture in the scoring tail.
  For each strict live divisor \(d\) taken, add
  \(\lfloor{\rm round}(16\log_2(1+t(d)))/2^{\Omega(d)-1}\rfloor\).
  The bonus uses live future scoring threats: capturing \(d\) prevents
  S from taking those prospects via \(d\), but not via other divisors.
- **S tail:** sum the rounded weights \(65536/(1+a(y))\) over the live
  scoring-tail vertices in the closed upset of \(x\). This prices tail
  vertices that have fewer alternative S paths more highly. Break
  equal weighted scores by larger strict live up-degree, then smaller
  label.

## Fiber snapshot versus mean

At the first ply boundary with no live core, an *untouched root* is a
prime \(p>n/Y\) that is still live. For \(q=\lfloor n/p\rfloor<Y\) the
live multiples of that root are precisely \(pk\) for
\(k\in\{1\}\cup(D\cap[2,q])\). Indeed P could not already have claimed
a multiple without claiming \(p\); S could only have taken \(pk\)
through a played core divisor of \(k\), or a multiple of \(p\), and the
latter requires \(p\) itself to be dead. If \(k\in U\) then \(pk\in U\);
if \(k\in D\), none of its divisors can be in \(U\). Every comparable
outside the \(p\)-fiber is a divisor of \(k\) and thus has been resolved.
Since \(Y\le\sqrt n\), two eligible roots cannot share a vertex. The
engine checks the predicted live-factor mask against the actual
snapshot for each untouched root.

The sum of **realized** captures in those disjoint vertex sets and the
remainder is an accounting identity for that run. It is not an
additivity claim for alternating starter values or a computation of
the Milnor/Hanner mean \(\Phi\). For instance, at \(10^7\) the `q=1`
band consists of 316,066 unit-valued isolated vertices, whose standalone
mean is 158,033. In the interleaved raw/raw full games, P actually takes
194,824 of them P-first or 250,279 S-first. The complement and the
scheduling of moves matter. No component was solved or greedily played
out in isolation and pasted into the full-game result.

## Files and verification

- `primary-matches.csv`, `primary-fibers.csv`: all 144 complete primary
  runs and their per-\(q\) data. The core records `core_gate_checks`,
  `core_gate_disagreements`, and the first differing ply (zero if none).
  Root colors at clearance are tracked separately from untouched counts.
- `sensitivity-matches.csv`, `sensitivity-fibers.csv`: the raw/raw and
  tail/tail diagonals, both starters and priorities, for
  \(Y=\lfloor c\sqrt n/\log^2 n\rfloor\), \(c=1/2,2,4\), at
  \(10^5,10^6,10^7\).
- `matched-contrasts.csv`: force minus control for each paired match.
  A change in which vertices are already outside the snapshot
  components can change the classified score without causing an
  equal change in the full game.
- `mean-input.csv`: deduplicated nominal histogram inputs, not computed
  means. Core-mask bit \(k-2\) denotes \(k\in D\); factor-mask bit \(k-1\)
  denotes a live cofactor \(k\), including \(1\). Masks are hexadecimal
  without `0x`. `board_starters` identifies the observed full-board
  openings; it does not choose who moves first in a fiber. Every
  included fiber vertex is in the scoring tail at these cutoffs.

```sh
g++ -std=c++20 -O3 -march=native -Wall -Wextra -Werror endpoint.cpp -o /tmp/endpoint
PYTHONDONTWRITEBYTECODE=1 python3 check.py /tmp/endpoint
python3 collect.py run /tmp/endpoint primary --jobs 4
python3 collect.py run /tmp/endpoint sensitivity --jobs 4 --sensitivity --n 100000 1000000 10000000
PYTHONDONTWRITEBYTECODE=1 python3 analyze.py primary sensitivity
```

The small-board checker recomputes all legal endpoints and all policy
scores using plain sets at each ply. It checked 752 complete matches
(29,337 moves), including exact removed sets, terminal scores, the first
clearance snapshot and absence of edges from its untouched fibers to the
remainder. Full runs were measured in two E2B sandboxes, sharded by
starter. `analyze.py` independently sieves all prime bands and checks
their counts, masks, eligibility, paired accounting, and that controls
at alternative cutoffs reproduce the primary terminal totals.
