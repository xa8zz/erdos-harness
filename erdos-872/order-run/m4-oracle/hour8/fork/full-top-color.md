# Programming the current-parent skew in the entire unweighted top stock

Unlike a selected list of terminal windows, let the stock be **every
live integer in \((N/2,N]\)**. There is an empty-board-reachable legal
prefix of \(o(M_t)\) turns which leaves every E-slot and every
joint/dedicated Hamming E-donor legal, retains a common positive
marked continuation on every signature, and gives the actual
top-terminal incidence of each concrete E-slot any prescribed
geometric priority spread. This is a statewise obstruction, not a
claim that S forces this cooperative prefix against an alert P.

Use the three-option \(r=242\) Hamming family, budget
\(C=56r+\delta\) with \(0<\delta<1\), perturbations positive and tiny.
The common tied exponent is \(t<1/2\). Denote the union of the
fixed-ratio option-prime bins by \(H\); all their exponents are in
\((.0002,.003)\), and take their relative widths small enough that
every E product \(x\) satisfies \(N^t\le x<2N^t\). Set \(Y=N/x\).

Take \(b<.0001\). Keep selector primes with exponents \(s\) in
disjoint intervals \(I_j\subset[a,b]\), one interval/color per
signature \(j\), with \(a>0\) fixed but arbitrarily tiny. Choose
their positive log-ratios \(\int_{I_j}ds/s\) in an arbitrarily steep
decreasing geometric progression, with even the least arbitrarily
large. This is possible because \(\log(b/a)\) is unbounded.
*After* choosing \(a\), take the budget excess \(\delta\) so small
that \(\sigma=1/2-t<a/10\) (and choose the perturbations even
smaller). This keeps the integer capacities unchanged. Also keep
an uncolored selector interval \(I_0\subset(\sigma/4,\sigma/2)\)
of fixed positive log-ratio. Write \(Z\) for the union of the
selectors. The smallest exponent in \(Z\) is a positive constant.

1. S selects as single primes **all** primes \(\le N^{.4}\) outside
   \(H\cup Z\); P uses fresh unrelated isolated primes. This is
   \(O(N^{.4})\) turns. P then downs all retained single primes
   using maximal semiprimes with fresh unmodeled cofactors, as S
   spends free dummy turns.
2. S selects every \(zz'\) for \(z,z'\in Z\), squares included,
   and every \(pz\) with \(p\in H\) disagreeing with selector
   color \(j\) in its Hamming coordinate. Never select \(pz\)
   for an uncolored selector. These are actual minimal endpoints
   now. The stages take \(O(N^{2b}+N^{b+.003})\) moves. P uses
   outside dummies. No item of either stage divides any Hamming
   joint/dedicated E-donor: those donors use only H.
3. If needed, P downs all proper divisors of E-slots so that each
   E is a minimal legal S endpoint. With fixed positive gaps
   each such \(g\) has exponent at most \(t-\gamma\); use a fresh
   unmodeled prime \(q'\) making \(gq'\in(N/2,N]\), with S
   taking dummies. There are \(\gg N^{1-t}/\log N\) choices of
   \(q'\), versus \(O(N^{t-\gamma}\operatorname{polylog}N)\)
   needed moves. No such P endpoint contains an E. There is
   no collateral top-tag death in the E incidence calculation.

Compute the literal number \(w(x)\) of live top tags divisible by
a concrete pattern-\(j\) product \(x\). Its cofactor \(y\) is in
\((Y/2,Y]\). Apart from the exception below it must be a prime
\(q>N^{.4}\), or \(vq\) with a single selector \(v\) of color
0 or \(j\) and \(q>N^{.4}\): two large primes exceed the budget,
two selectors are forbidden, and \(x\) contains exactly one
option from every Hamming coordinate. For any fixed \(I\) used
here, uniformly over such \(x\), the prime number theorem and
partial summation give
\[
 \sum_{\log_N v\in I}\#\{q\text{ prime}:Y/(2v)<q\le Y/v\}
 ={Y\over2\log N}\left(\int_I {ds\over s(1-t-s)}+o(1)\right).
\]
The \(q\)'s automatically exceed \(N^{.4}\). For the single-prime
case the corresponding coefficient is \(1/(1-t)\).

Cofactors using an **additional** prime of \(H\), including
repetitions, contribute \(O(Y/\log^2 N)\). Indeed \(\sum_{h\in H}1/h
=O(1/\log N)\) for fixed-ratio bins, and at most a fixed number
of H primes fit. Distinguish one such factor and sum the reciprocals
of the other H factors by a finite geometric sum. If a \(q\)
occurs, count it last by \(O(X/\log N)\), allowing one optional
selector whose total reciprocal sum is \(O_{a,b,\sigma}(1)\).
Without \(q\), count the selector last; its minimum exponent is
positive. Without either there must be at least two H factors to
reach \(Y/2\); count the second one last by the same prime upper.
This also controls terminals containing two different E slots if
tags are required to carry a unique marked slot.

Writing \(K(I)=\int_I ds/[s(1-t-s)]\), one obtains on the entire
raw top stock
\[
 w(x)={Y\over2\log N}\{1/(1-t)+K(I_0)+K(I_j)+o(1)\}.
\]
The multiplier \(1/(1-t-s)\) is bounded between two absolute
constants. Since \(x/N^t\in[1,2]\), every slot in one class can
be made more than \(L\) times every slot in the next, for any
preassigned fixed \(L\). The common \(I_0\) population gives
real majority \(d\mid E\mid v\) completions (\(\log_N q>1/2\))
for every type. Every *colored* population instead has
\(\log_N q=1-t-s+o(1)<1/2\); these are genuine foreign split
cofactors at this parent. No extreme artificial target weights
or restricted-payoff deletion is being used. The same separation
persists under arbitrary slotwise post-E multiplicative discounts
in \([h,1]\) by first taking the ratios larger by \(1/h\). All
main contributing terminal tags have at most \(r+2\) primes, so
ideal finite-profile coupon products on them admit such a
positive rank-only lower bound.

Thus geometric class priority is literally possible on current-parent
incidence, and no reordering or virtual account can add a marked
bonus while paying every possible foreign baseline at this state:
the preceding-largest-live-slot S argument applies directly.
The common marked population times \(M_t\) dominates the initial or
last unmatched move. This does **not** show that naturally optimized
play or the full equilibrium-conditioned law reaches the state.
Preserving compatibility in deliberately chosen earlier \(pz\) cells
would be a genuinely new physical hypothesis, not a consequence of
a prior or later reset.
