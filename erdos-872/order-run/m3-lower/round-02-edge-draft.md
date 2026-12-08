# Scoring a cluster of pairs, rather than just claiming its labels

**Exact finite comparison.** Let eligible labels be vertices, and let
each \(r\)-set have an arbitrary nonnegative score (zero allowed).
Prolonger may secure up to \(b\ge r\) virgin labels per turn; Shortener
may kill one virgin label per reply. The score banked at the end is
the weight of sets all of whose labels are secured. Prolonger, moving
first, guarantees at least
\[
              \frac{b+1-r}{b+1}\,W
\]
of initial weight \(W\). This is sharp for general weighted instances:
put equal weight on every \(r\)-subset of \(b+1\) labels.
For a cluster of scored *pairs* and two-label moves the guaranteed
fraction is \(1/3\), **not** the \(2/3\) for vertex payoffs and not
the optimistic \((2/3)^2\) for arbitrary weighted graphs.

Ignore sets containing a killed label. Assign a remaining set with
\(j\) secured labels coefficient \((b+1-r+j)/(b+1)\) times its weight.
Securing a virgin label increases this potential by exactly its total
incident live weight divided by \(b+1\), independently of the labels
secured simultaneously. Choose the \(b\) largest such live degrees,
or all remaining vertices. Killing a virgin costs at most
\(b/(b+1)\) times its degree; it could not belong to a set with all
\(r\) labels already secured. Live degrees do not change during a
Prolonger turn. The total gain pays that loss, and at terminal the
potential is exactly the scored weight. In the matching example of
all \(r\)-subsets on \(b+1\) labels, Shortener kills one unclaimed label
on the first reply. The ratio of the \(\binom br\) scored sets to
\(\binom{b+1}r\) is exactly the claimed constant.

**Arithmetic instance without a guard assumption (\(r=b=2\)).**
Take any modeled primes \(p\le\sqrt n\) and any weighted subset of
their upper-half products of two distinct primes. From the empty
board and a Prolonger turn, at least one third of the total weight
can be scored in the *actual unrestricted* game. A virgin label is a
prime not yet occurring in a move. To secure two virgins play their
product, legal because its only nontrivial divisors are the two labels
and itself, and no earlier multiple contains a virgin. Shortener can
kill at most one label (by playing that prime); a composite containing
a virgin disarms its singleton divisor, helping Prolonger. When one
virgin is left, secure it with any legal incident live target if needed:
if it has an as-yet-unscored live edge, its other endpoint is secured
and their upper-half product is legal. If it has no such edge, nothing
requires securing it. A live edge whose endpoints are both secured can
only be removed by an exact play of that target, so it is eventually
scored. A Shortener exact play counts towards total length.

This \(1/3\) can already be exact on a real board: \(n=1600\) and the
three weighted targets \(29\cdot31,\ 29\cdot37,\ 31\cdot37\), all
unit weight. No integer can contain all three labels. Shortener can
therefore kill a remaining virgin, or a first move at a singleton has
already killed its two incident targets. Exact value one.

**Compound pair blockers in the abstract pair draft.** If Shortener
can instead forbid a pair of virgins per reply (and, optionally, erase
the payoff on that very edge), let \(E\) be forbidden pairs and subtract
\(\tfrac13\sum_{ij\in E}\min(d_i,d_j)\) from the preceding \(r=b=2\)
potential, using current live weighted degrees. Open a highest-degree
virgin and its best compatible neighbor, or that single vertex if all
partners are forbidden. Immediately before opening let the second-largest
degree be \(u\), zero with only one virgin. The gain plus released edge
debt is at least \(2u/3\): either the two highest can pair or the
forbidden edge between them contributes \(u/3\). A virgin deletion
costs at most \(2u/3\). Forbidding a virgin pair adds at most \(u/3\)
debt and erasing its virgin-virgin payoff costs at most another \(u/3\).
Decreasing degrees can only release earlier debt. This extension does
not grant free resistance to deletion of *already secured* pair payoffs
or to an unguarded shared lower divisor.

**Why this is not a further exponent.** Arbitrary positive lower-depth
continuation values attached to *pairs* require guarding the mixed
partial divisors as well as the prime labels. In the pure semiprime
instance there are no such proper divisors. Also, for a pair with
both primes \(\le\sqrt{x}\) to have product in \((x/2,x]\), each is
within a constant multiplicative factor of \(\sqrt{x}\). The available
log-log width vanishes there. A recurring cluster of positive limiting
width needs a real lower cofactor to fill space, bringing those mixed
divisors back.
