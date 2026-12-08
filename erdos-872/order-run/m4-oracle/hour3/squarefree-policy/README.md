# Rootless rough squarefree endpoint game: a held-out policy saddle

A pure policy saddle selected on \(10^3\) through \(3\cdot10^5\)
survived all six held-out matrices: P uses **squared live coface
pressure** (`block`), and S uses **live-divisor repricing** (`weighted`).
Against the static prime-coupon policy at \(10^7\), the repricer lowers
P's full-game score by **56,099 P-first** and **28,201 S-first**. The
switch experiments locate most of the saving between 50% and 75%
of board assignment, not in the opening.

The eight-scale constant-cutoff fitted log exponents are \(0.668/0.641\)
(P-first/S-first); the three held-out fits are \(0.689/0.681\). Yet on
the held-out scales a fixed \(5/8\) exponent has only about 0.43%/0.38%
RMS log residual after a separate intercept fit. The fits cannot
distinguish a limiting exponent, and the policy saddle is neither an
upper nor a lower bound on unrestricted minimax.

## Board and replies

The board consists of integers \(2\le x\le N\) that are squarefree
and have no prime factor at most \(B=\lfloor\log\log N\rfloor\).
Equivalently these are the nonempty faces of the rough product
knapsack. There is **no root 1**. Every vertex has unit weight,
without a high-tail restriction. P chooses a current maximal live
vertex and adds its live ideal to \(D\); S chooses a current minimal
live vertex and adds its live upset to \(U\). The payoff is
\(v=|D|\), not the number of plies. If the root were present and P
started, his first move would claim the root, adding one point
to the corresponding rootless P-first optimum; S starting with
the root could erase everything.

The primary \(4\times4\) payoff table is played to exhaustion, once
for each pair and both starters at nine sizes. Each matrix mixes
only among these full deterministic policies, not among game moves.
The mixed restricted game is solved with rational primal and dual
linear programs, with both values and reply inequalities checked
exactly. `pure_lower` and `pure_upper` are pure-strategy restricted
maximin/minimax, not bounds on the original game.

The training game averages \(v/N\) equally across the six scales
through \(300{,}000\), separately for each starter. `training-rules.csv`
was frozen at 05:12 UTC before the held-out games were run; its SHA-256
is `2c6f2dd006ade29adcba348e561a8299e8eb472799909b4bfd931d85b4c23347`.
Removing \(N=1{,}000\) or replacing it with the fixed-\(B=2\) control
gives the same pure trained pair. On held-out boards the frozen pair
equals each independently solved mixed saddle, and neither side can
improve by swapping to another primary policy.

| \(N\) | Rough \(B\) | Board cardinality | P-first saddle | S-first saddle |
|---:|---:|---:|---:|---:|
| 1,000 | 1 | 607 | 232 | 162 |
| 3,000 | 2 | 1,213 | 454 | 348 |
| 10,000 | 2 | 4,055 | 1,379 | 1,096 |
| 30,000 | 2 | 12,160 | 3,902 | 3,045 |
| 100,000 | 2 | 40,526 | 11,985 | 9,516 |
| 300,000 | 2 | 121,584 | 33,991 | 26,656 |
| 1,000,000 | 2 | 405,285 | 105,698 | 83,236 |
| 3,000,000 | 2 | 1,215,843 | 299,778 | 237,798 |
| 10,000,000 | 2 | 4,052,874 | 950,460 | 749,437 |

| Held-out \(N\) | Starter | Best P against static S | Best P against adaptive S | Saving |
|---:|---|---:|---:|---:|
| 1,000,000 | P | 110,560 | 105,698 | 4,862 (4.40%) |
| 1,000,000 | S | 85,446 | 83,236 | 2,210 (2.59%) |
| 3,000,000 | P | 315,135 | 299,778 | 15,357 (4.87%) |
| 3,000,000 | S | 245,440 | 237,798 | 7,642 (3.11%) |
| 10,000,000 | P | 1,006,559 | 950,460 | 56,099 (5.57%) |
| 10,000,000 | S | 777,638 | 749,437 | 28,201 (3.63%) |

Here the best P response is `block` against both S policies. At
\(10^7\) against `weighted`, the next-best P response is `sqrt`
with 887,108 / 702,617. Against `block`, the next-best S response
is `mixed` with 970,119 / 757,881.

## Where the score changes

Keep P fixed to its trained `block` choice and compare S's
`coupon` and `weighted` continuations. At all three held-out sizes,
the first differing S move comes after 38.20–39.35% of board vertices
are assigned P-first or 52.19–53.78% S-first. These are exact common
prefixes checked against the raw trace streams. At \(10^7\), the
P-first games agree through ply 5,643; the first choice is a different
prime, 44,053 with coupon versus 40,913 with repricing (75 versus
80 immediate U claims). S-first first differs at ply 5,587, with
44,053 versus 42,781 (56 versus 57 claims).

Policy-switch experiments rerun the **whole** game with an S policy
change on the first S turn at or beyond a fixed fraction assigned.
Use the full-time `coupon`–`weighted` score difference as 100%:

| Adaptive interval in the switched run | Saving recovered P-first | Saving recovered S-first |
|---|---:|---:|
| After 25% assigned | 100% | 100% |
| After 50% assigned | 89.3–92.9% | 100% |
| After 75% assigned | 0.08–0.94% | 0–4.66% |
| Before 50% assigned | 15.0–19.3% | 0% |
| Before 75% assigned | 100% | 100% |

Phase fractions above summarize the three held-out sizes. The first
or last part of the game can be replaced with static play without
losing the saving, but it does not follow that policy switches on
different trajectories have additive effects. `phase-profile.csv`
attributes each move's captures to its pre-move percentage, which may
attribute an early large upset entirely to one bin. At \(10^7\) the
50–75% bin alone contributes 52,444 / 28,279 fewer P points, with small
offsets elsewhere. **Rank is the structural split:** P loses
219,216 / 125,947 rank-\(\ge3\) captures and gains 163,117 / 97,746
rank-one or rank-two captures. The fixed-price ablation also matters:
merely evaluating the live upset using initial rather than dynamic
prices gives P **1,048,768 / 794,488** at \(10^7\), worse for S than
both `coupon` and `weighted`. `fixed` and `coupon` both first disagree
with `weighted` at the same move on these held-out traces, though their
later scores are different.

## Finite slopes and cutoff confounds

Fit \(\log(v/N)=a-\alpha\log\log N\) at equal scale weights. The
reference residual sets \(\alpha=.625\) and refits the intercept.
The static comparator takes a separate best P response at each size.

| Series, cutoff held at 2 | Scales | \(\alpha\), P-first / S-first | RMS log residual at .625, P-first / S-first |
|---|---:|---:|---:|
| Restricted saddle, all same-\(B\) | 8 | .668 / .641 | .0116 / .0115 |
| Restricted saddle, same-\(B\) training | 5 | .635 / .591 | .0049 / .0112 |
| Restricted saddle, held-out | 3 | .689 / .681 | .0043 / .0038 |
| Static coupon, all same-\(B\) | 8 | .602 / .592 | .0077 / .0122 |
| Static coupon, held-out | 3 | .609 / .611 | .0024 / .0018 |

The held-out normalized saddle scores \(v(\log N)^{.625}/N\) are
\(.54550,.54097,.54014\) P-first and \(.42958,.42913,.42590\) S-first.
Successive held-out local slopes are .734, .645 P-first and .639, .722
S-first. These three points span only a small range of \(\log\log N\),
different largest face ranks, and one deterministic endpoint tie rule.

Using all nine sizes without a cutoff correction gives \(0.898/0.797\).
This mostly reflects the discrete loss of all even vertices between
the first and second size: \(B\) jumps from one to two near 1,618.
Across \(1{,}000\to3{,}000\) the raw local slopes are 2.895/2.263,
but at fixed \(B=1\) they are .422/.461, and at fixed \(B=2\)
they are .461/.667. Dividing by board cardinality changes the eight
same-cutoff slopes only to .670/.643. At one million, the same
`block`/`weighted` pair gives P-first/S-first values
150,152/105,698 at \(B=1\), 105,698/83,236 at \(B=2\), and
83,236/73,323 at \(B=3\). These overlaps have a direct cause: if
the state-only repricer opens S-first on the least admitted prime \(p\),
its upset removes exactly the vertices excluded at cutoff \(p\);
the continuation is that higher-cutoff P-first policy game. This is
an observed property of these openings, not a general minimax
starter-value identity.

## Policy definitions

Write \(a(x),u(x)\) for strict live divisors and multiples, and
\(r(x)=\omega(x)\) for the squarefree prime rank. P favors the larger
label on ties and S the smaller one.

- P `gain` maximizes \(1+a(x)\), actual points taken this move.
- P `log`, `sqrt`, `block` maximize \(32(1+a(x))\) plus the sum over
  live strict divisors \(d\) taken of \(T(u(d))/2^{r(d)-1}\), rounded
  down after the rank discount. \(T(u)\) is respectively
  \(\operatorname{round}(16\log_2(1+u))\),
  \(\operatorname{round}(8\sqrt u)\), or \(u^2\). Intercepting a
  divisor protects those cofaces against an S deletion through it,
  not against other routes.
- S `degree` maximizes \(1+u(x)\).
- S `coupon` is a static prime-neighborhood policy, **not** the A2
  theorem's coupon certificate. Give each target \(y\) fixed price
  \(\operatorname{round}(65536/(2^{r(y)}-1))\); the candidate coupon
  is the sum over its original strict cofaces. Among current linked
  minima, give primes priority, then the larger original coupon.
  Use isolates only when no linked minimum is live.
- S `weighted` sums live target prices
  \(\operatorname{round}(65536/(1+a(y)))\) over the closed upset.
  S `mixed` adds the smaller of the original coupon and \(16384u(x)\)
  at prime minima.
- S `fixed` is **outside** the primary saddle and is only an ablation:
  use the `weighted` neighborhood and tie rule, but pin each price
  to its initial value. This changes only the repricing rule.

## Reproduce

```sh
g++ -std=c++20 -O3 -march=native -Wall -Wextra -Werror squarefree.cpp -o /tmp/squarefree
PYTHONDONTWRITEBYTECODE=1 python3 check.py /tmp/squarefree
python3 collect.py grid /tmp/squarefree train train --jobs 4
python3 collect.py grid /tmp/squarefree step1 train --n 3000 --cutoff 1 --jobs 4
python3 collect.py grid /tmp/squarefree step2 train --n 1000 --cutoff 2 --jobs 4
python3 collect.py merge cutoff-step step1 step2
PYTHONDONTWRITEBYTECODE=1 python3 matrix.py train
python3 collect.py grid /tmp/squarefree held held --jobs 4
for stage in switch cutoff fixed; do
  python3 collect.py cases /tmp/squarefree "$stage" "$stage-cases.csv" --jobs 4
done
PYTHONDONTWRITEBYTECODE=1 python3 matrix.py evaluate
PYTHONDONTWRITEBYTECODE=1 python3 phase.py
PYTHONDONTWRITEBYTECODE=1 python3 check.py large
PYTHONDONTWRITEBYTECODE=1 python3 divergence.py /tmp/squarefree P > first-disagreements.csv
PYTHONDONTWRITEBYTECODE=1 python3 divergence.py /tmp/squarefree S | sed '1d' >> first-disagreements.csv
```

Complete games ran on two E2B sandboxes, sharded by starter. Both
sandboxes independently replayed 1,496 small matches (40,212 moves)
using direct trial factoring, direct divisibility and freshly rescored
sets. The held-out match, rank and phase CSVs were byte-identical
when rerun from the final source. A separate squarefree sieve and
prime census checked board cardinalities, prime populations, opening
membership and scoring totals for 438 complete matches at 13
combinations of \(N,B\). `first-disagreements.csv` is ordered by starter
and then size; unlike the switch runs it compares the prefix of two
unmodified full policies.
