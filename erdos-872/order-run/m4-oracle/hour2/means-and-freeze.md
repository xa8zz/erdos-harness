# Exact Hanner means of frozen fibers, not a fitted residual

For all empirical \(n\le10^7\) and their positive nominal cutoffs
\(Y=\lfloor\sqrt n/\log^2 n\rfloor\), a prime \(p>n/Y\) already
exceeds \(n/\log^2 n\); all vertices of the untouched fiber have unit
target weight. At arbitrarily large \(n\) this particular inequality
need not hold. One may use all-unit global weights by the starter
bridge (subpower equivalent to length), or retain the inherited
\({\bf1}_{pk>n/\log^2n}\) when computing a **literal** threshold-score
fiber. These interpretations must not be conflated.

`means.py` implements Hanner's original §5 equations (5.3)–(5.7) in
[Mean play of sums of positional games](https://doi.org/10.2140/pjm.1959.9.81).
At tax \(t\), the left scaffold is the upper envelope of
\(w(\downarrow z)+R_{\rm child}(t)-t\), over current maxima. The
right scaffold is the lower envelope of \(L_{\rm child}(t)+t\),
over current minima. Freeze both at their first meeting for \(t\ge0\):
abscissa = temperature, ordinate = additive mean. Both sets of
envelopes and their intersections are computed with exact rational
arithmetic. Left and right slopes are in \(\{-1,0\}\) and \(\{0,1\}\).
Two detached chains of equal total weight \(w\) may immediately be
credited as \(w\): one can mirror a move in either one into the other,
returning the external turn unchanged. The two tax payments cancel.
No other component values are assumed additive at zero tax.

* `core-full-48.csv` gives exact means for every unit full divisor
  poset \(\{1,\ldots,q\}\) up to 48: \(m_6=5/2,\ m_{12}=9/2,\
  m_{24}=31/4,\ m_{36}=167/16,\ m_{48}=213/16\). The rooted game
  has S-start score zero and its temperature equals its mean. An
  arbitrary nonnegative-weight rooted poset has mean at most half its
  total weight: S can erase an untouched copy at each opportunity
  across many copies, so P initiates at most half the copies up to
  the first-turn error. A self-dual unit poset has mean exactly
  half its size by swapping order and colors. In particular the
  full principal ideal of an arbitrarily large integer \(d\) has
  mean \(\tau(d)/2\), via \(a\mapsto d/a\).
* `core-ideals-12.csv` gives all 252 core downsets through 12,
  including the adjoined 1. `price_snapshots.py` applies their exact
  means to every primary snapshot and computes the additional masks
  at sensitivity cutoffs through 48. `phi-primary.csv` and
  `phi-sensitivity.csv` record exact \(\Phi\), the largest component
  temperature \(\sigma\) and the resulting integer interval for
  **standalone optimal play of the untouched union**: \([\Phi,\Phi+
  \sigma]\) P-first, \([\Phi-\sigma,\Phi]\) S-first. They also record
  the actual full-game policies' interleaved captures; those are not
  claimed to obey the standalone interval.

At \(10^7,Y=12\), every tested board state at clearance has 598,160
untouched eligible large prime roots. Exact examples:

| full-game starter / P choice | core mask | \(\Phi\) | \(\sigma\) | standalone starter and value interval |
|---|---|---:|---:|---|
| P / raw | `7ff` | \(2478241/4\) | \(15/4\) | S, 619557–619560 |
| P / tail | `7bf` | \(2448191/4\) | \(7/2\) | P, 612048–612051 |
| S / raw | `2aa` | \(856341/2\) | \(9/4\) | S, 428169–428170 |
| S / tail | `22a` | \(836223/2\) | \(7/4\) | P, 418112–418113 |

For example independent raw/raw policies scored 690,735 on the first
row's fibers, not their mean. Because \(Y=2,5,12\) at \(10^5,10^6,
10^7\), the core gate changed **no move** in 72 matched primary games:
only 24 S turns had a live core to prioritize, and
on every eligible turn the unrestricted best was already in the core.
The measured endpoint `raw/raw` score slopes over the nine sizes
\(10^3,\ldots,10^7\) are .774 P-first and .692 S-first with **or
without** the gate. These are policy slopes, not an estimate for the
asymptotic freeze strategy. At \(Y=48,n=10^7\), the sole changed
sensitivity match gave away 4,010 full-game points as S; its untouched
mean fell from \(7469997/8\) to \(3725759/4\), but the remainder
more than offset the observed savings. See `core-freeze/README.md`.

## A specific obstruction to simple core pricing

At \(n=10^7,Y=12\), `core_frontier.py` prices all 852 feasible
one-integer additions. For example vaccinating 2 from the empty core
increases \(\Phi\) by 141,047; vaccinating 11 instead gives only 2,767.
All 2,358 feasible adjacent diminishing-marginal tests on that core pass.
This is misleading at larger cutoffs. Take the unit divisor downset
\[
 A=\{1,2,3,4,5,6,10\}.
\]
Both \(A+8\) and \(A+15\) are downsets, and exact Hanner means are
\[
 \big(m(A),m(A+8),m(A+15),m(A+8+15)\big)
   = (11/4,\ 3,\ 23/8,\ 13/4).
\]
The marginal of 15 doubles from \(1/8\) to \(1/4\). Hence \(\Phi\)
is **not submodular**: every fiber with \(q\ge15\) adds \(1/8\) to
the positive mixed difference, and smaller \(q\) contribute zero.
The same integer board can exhibit this at sensitivity \(Y=48\).
Likewise the mean is not generally the midpoint of starter values:
\(\{1,2,3\}\) has starts \((2,0)\) but mean \(5/4\).

For binary threshold-type scoring in the broad sense of 0/1 weights
(not necessarily a monotone tail), beware the fair-random-turn shortcut.
On the actual downset \(\{1,2,3,5,6,7,10,15,49\}\), score just
\(\{2,3,5,7,49\}\). Hanner gives \(m=2\), but the fair-coin
Bellman recursion gives \(31/16\).

Even on a **full all-unit squarefree knapsack** the two recursions
differ. With \(n=12317\), take all squarefree products of primes
above 100 at most \(n\), including 1. All ten pairs of the first
five primes \(101,103,107,109,113\) occur; no other pair and no
triple occurs. Apart from \(z=\pi(n)-\pi(113)\) extra prime leaves,
the board is the rooted complete 1-skeleton on five labels. Its
\((\text{temperature},m,R)\) is exactly \((9/2,9/2,143/32)\).
After an edge capture its residual has \((0,5,79/16)\); deleting
only 1 instead gives \((15/8,49/8,25/4)\). `check_fair.py` evaluates
these by independent exact Hanner and fair recursions.

At the whole board S can take 1 and end the game. P can take an
edge for 4, leaving the first residual plus \(z\) independent
singletons, or a new prime leaf for 2, leaving the second residual
plus \(z-1\) singletons. Each singleton adds \(1/2\) to either
mean. The fair recursion is additive on sums: by induction the
two optimal departures from each component's value are equal and
opposite, and both players select a largest departure. For Hanner,
the temperature of a sum is at most its largest component temperature.
Hence at tax \(t=(9+z/2)/2\), all children are frozen, the edge arm
is largest and meets the right scaffold \(t\); monotonicity and the
strictly rising right scaffold make this its first meeting. Thus
\(m=9/2+z/4\) versus \(R=143/32+z/4\): the gap is \(1/32\) on the
literal integer board. Finite inequality does not refute possible
asymptotic exponent equivalence.

```
python means.py 48 > core-full-48.csv
python means.py 12 1 ideals > core-ideals-12.csv
python check_means.py
python check_fair.py
python price_snapshots.py primary
python price_snapshots.py sensitivity
python core_frontier.py
```

An independent zero-tax multicomponent recursion checked 1,420
standalone-sum/mean bounds; 448 equal-starter intervals forced the
mean exactly. There were also 1,004 dual-complement and exact-start
checks. The primary machine independently replayed all 752 small
core/free games (29,337 moves) against the supplied reference.
