# A positive reciprocal-mass adaptive saving on one prepared board

This is a rank-three **tagged exposure** result. The prepared
position is a legal history; it is not one S can demand from P.
On that position a single adaptive S policy costs less on the
named portfolio than every fixed identity-specific supportwise
price. The saving is a fixed positive fraction of its gross,
and the portfolio has positive original reciprocal mass. It
need not be a positive fraction of uncontrolled *whole-game*
terminal stakes.

## The actual repeating-pad blockers

Take four disjoint base prime pools with normalized costs near
distinct \(a_i\in(.288,.295)\). For each edge \(ij\) there is a
disjoint pad prime pool near \(b_{ij}=t-a_i-a_j\in(.011,.028)\),
where \(t\in(.601,.604)\). The six marked types are squarefree
triples \(p_i p_j z_{ij}\). Choose parameters away from accidental
coinciding pad centers. Each edge projection
\((a_i,a_j,t-a_i-a_j)\) has rank three, or rank two conditional
on \(t\). There is no forced internal relation in the actual
charged triple. We use whole prime intervals, not equally sized
thinnings of pools at different exponents.

In the prehistory S selects every pair of distinct primes in the
same pad pool. None divides a marked triple. Guard all slot-free
odd proper divisors \(d>1\) of the intended carriers by P selections
of \(2^k d\in(N/2,N]\), including the proper divisors of marked
slots. The odd part names \(d\); an even guard contains no tag
and at most one pad of each pool. All distinct top-half selections
are incomparable, and none is divisible by a pad-pair blocker.
P can finish these guards first (including pad singletons) and
S then finish the blockers. The other player uses previously
unused top-half primes as passes. Every required carrier costs
at most \(3(.295)+3(.028)=.969\), and each blocker costs less
than .056, in normalized units with strict room. Hence the two
preparatory lists each have \(o(N/\log N)\) items and there are
enough passes. Every named slot and intended tagged carrier is
available at the resulting position; all proper slot divisors
are down. Both next-player parities are reachable.

No later donor can contain two distinct pads of the same pool.
Four distinct base primes do not fit. Consequently every actual
pickup consists of at most two cells of one edge type, or at most
one cell of each edge of a base triangle. A prospective double
with one shared pad choice, or a triangle with three chosen pads,
has an available squarefree carrier at the prepared start. The
payoff is a named slot's weight if P downs it; available S strikes
on a named slot are genuine board moves. This controls all P
actions, including unmodeled factors, with no completeness
assumption for P's later pickups.

Already in fixed-ratio bins the full stocks are comparable:
\(|P_i||P_j||Z_{ij}|\sim c_{ij}N^t/(\log N)^3\), and choosing
each pad bin's multiplicative width equalizes the constants.
No individual left/right/pad populations need be comparable.
We next keep a positive reciprocal mass, not only one such bin.

## One positive-volume portfolio

Fix tiny parameters in this order. The gap in the
[four-pool certificate](adaptive-four-pools.md) is strict:
\(S_0=245/6\), \(A_0=449/11\), \(S_0-A_0=1/66\).
Choose a tolerance \(\rho>0\) so that multiplying or dividing
these constants by \((1+\rho)^4\) still leaves a strict gap.
Take \(\epsilon>0\) with \(e^\epsilon<1+\rho\); then choose
a large **fixed** \(L\) with the cross-stripe error below the
remaining margin. Around four different centers very close to
one \(a_*\approx.29\) choose disjoint normalized base intervals
\(I_i\) of the same positive width \(d\). Choose a tiny positive-width
interval \(T\) near .602. All six ranges \(T-I_i-I_j\) can lie
in disjoint pad intervals: choose the centers first with six
different pair sums, then choose \(d,|T|\) much smaller than
their least separation and include a fixed buffer for rounding.
The centers and \(T\) can be taken as close to their reference
values as required to keep each of \(a,b,t-a-b\) in its own
\(1+o_\rho(1)\) relative range. All widths are fixed before
\(N\to\infty\).

Write \(X=\log N\). Use all base primes of the indicated original
intervals and all primes of each indicated pad interval. Keep a
slot of product \(v\) if
\[
             s\le v<e^\epsilon s,\qquad
             s=e^{kL},\qquad t_s=(\log s)/X\in T .
\]
Each such slot carries weight \(w_{ij}/v\), where
\(w=(10,17,4,11,9,8)\) in the earlier edge order. One may first
use \(w_{ij}/s\): the actual weights are between \(e^{-\epsilon}\)
and one times these approximations.

Condition on \(p\in P_i,q\in P_j\). The number of eligible pads
in this stripe is uniformly
\[
 (1+o(1))\,{(e^\epsilon-1)s\over pq\,X(t_s-\log(pq)/X)} .
\]
This is just fixed-ratio PNT at \(s/(pq)\ge N^{.011}\), uniformly
since all queried starting values tend to infinity. Mertens/PNT
on the compact base intervals therefore gives stripe stocks
\[
 M_{ij,s}=(1+o(1)){(e^\epsilon-1)s\over X}
      \int_{I_i\times I_j}{da\,db\over ab(t_s-a-b)} .
\]
The six equal-area integrals differ by arbitrarily small relative
amounts, uniformly in \(s\), by the interval choices above.
Write \(M_s=\min_{ij}M_{ij,s}\); the stock ratios are \(<1+\rho\)
for large \(N\). The sum \(\sum_s M_s/s\) is bounded above and
bounded away from zero: each summand is comparable to \(1/X\)
and there are \(|T|X/L+O(1)\) stripes. Thus the retained original
three-prime reciprocal measure, not just its normalized atom
projection or its number of lattice points, is positive.

## One adaptive authority; no clock per stripe

Use the K4 phases at each stripe in units \(1/s\): drain edge
\(02\) using the stated \(q\), then pick the cheaper of the two
boundary prices at actual remaining stocks. On a P move that
captures any marked slot, use **one** S strike, in the stripe
of the *smallest* captured product. At that stripe the residual
above removed prices is payable by the controller strike, or by
a highest-price surviving type after the switch. A P move that
itself exhausts the first controller, or exhausts a needed highest
continuation type before S strikes, can be charged \(O(1/s)\);
there are at most seven such type boundaries per stripe. Perform
face switches as soon as their controllers are gone, whether or
not that stripe received this turn's strike; they never raise
the marked value. Unaffecting P turns need no payment; any extra
S hits only reduce the bill.

At most three marked slots were captured total. Each in a farther
stripe has weight at most \(17e^{-L}/s\) when the first stripe
starts at \(s\), so add at most \(51e^{-L}/s\) this turn.
Each such turn has a distinct captured slot in its first stripe.
Summing errors costs at most \(306(1+\rho)e^{-L}\sum_s M_s/s\);
all exhaustion/opening costs sum to \(O(\sum_s1/s)=o(1)\).
The upper on the entire portfolio is therefore
\[
 \bigl[(1+\rho)A_0+306(1+\rho)e^{-L}\bigr]\sum_s M_s/s+o(1).
\]

## Lower on every static identity-specific price

The static rule may give each *labeled* slot a different price.
It must pay the residual of every actual prospective double or
triangle by the maximum price on that pickup. Work in one stripe
with surrogate weights \(e^{-\epsilon}w_i/s\), no larger than
the actual ones. For fixed right base and fixed pad of one edge
type, no two compatible distinct left neighbors can both have
price strictly below \(2e^{-\epsilon}w_i/(3s)\): their actual
double separately violates that inequality. The total number of
below-floor slots is \(o(M_s)\), uniformly: for each right prime
\(q\) the number of possible pads is
\(O(s/(q N^{\inf I_i})+1)\). Sum over \(q\) and use
\(\sup I_j<\inf T\).

Independently sample a base in each \(I_i\) with probability
proportional to its reciprocal. For each of the six base pairs
sample a pad uniformly from its stripe-compatible pads.
Each of the four sampled triangles is an actual legal pickup.
If the price convention requires \(p\le w\), clip to the
smaller surrogate weights: clipped coordinates have zero
surrogate residual and, by testing the remaining subpickup,
their clipping preserves the needed inequalities. Alternatively
the lower uses only the floor and triangle inequalities,
not any price upper bound.
On a given edge the probability of any slot is proportional,
up to uniform \(1+o(1)\), to \(t_s-\log(pq)/X\). Its maximum
is at most \((1+\rho)/M_s\) by the chosen tiny intervals. Thus
with probability \(1-o(1)\) all six floors hold. On that event
the same three-triangle case split as in the four-pool proof gives
sampled total price at least \(e^{-\epsilon}S_0/s\). Taking
expectations and summing stripes gives total static bill at least
\[
             [e^{-\epsilon} S_0/(1+\rho)-o(1)]\sum_s M_s/s .
\]
It strictly exceeds the adaptive upper by fixed choices. No move
in this lower relies on P sustaining the initial menu for an
entire game; it tests the advertised *static upper certificates*.

For explicit interval choices, `check_prepared_portfolio_constants.py`
uses \(\rho=10^{-5},\epsilon=10^{-6},L=20\), four base intervals
of width \(10^{-13}\) starting at \(.291+j10^{-11}\) for
\(j=1,2,4,8\), and \(T\) of the same width starting at .602.
It checks disjoint buffered pad ranges, bounds the integrands
over all six rectangles, and gives a certified margin exceeding
\(.013\sum_s M_s/s+o(1)\), using \(e^{-L}<2^{-L}\) and
\(e^{-\epsilon}>1-\epsilon\). This is a normalized prepared
subtotal margin, **not** a numerical exponent improvement.

## Why the prehistory is not freely selectable

P can prevent S from choosing **every** pad pair on any post hoc
large subpool, if P devotes its turns to that aim. On \(n\) candidate
pads keep a \(k\)-subset only when each of its pairs is either
already selected by S or remains selectable by S. Give it
potential \(2^{-u}\), where \(u\) of its pairs were not
yet selected by S. Drop subsets containing an S-lost pad
singleton if survival of their tags is required. A P move can
make any still available pair unusable as a future direct blocker
(take a maximal live multiple, or the pair itself). Choose a
pair of largest incident potential. Its deleted potential pays
the next S selection's increase, since S directly selects at
most one pair and other new pair unavailabilities only help P.
An initial S selection at most doubles the potential. Hence
\(\binom nk 2^{1-\binom{k}{2}}<1\) ensures no all-S clique;
for example use \(k=\lceil3\log_2 n\rceil+3\). This also covers
retrospective choice of the subpool.

Against a *positive-density* subpool P need spend only
\(O_\eta(n)\) turns. Take \(k=\lceil\eta n\rceil\). Count
candidate \(k\)-sets not already containing a pair that is
unavailable to S without having been selected by S. Through
\(C_\eta n\) rounds each remaining candidate contains at
least \(\binom{k}{2}-C_\eta n-E_0\) available pairs, where
\(E_0=o(n^2)\) previously selected direct S pairs are allowed.
Double counting gives an available pair incident to at
least \(\eta^2/2\) of all remaining candidates for large \(n\).
P makes that pair unusable, and S never creates a candidate.
From at most \(2^n\) candidates this clears them in
\(O_\eta(n)\) P turns. If a proper singleton is lost,
discard all affected candidates whose scored slots require
it. Thus the defense is negligible compared with the *pair
count*, although a number of turns comparable to the pad
singleton count cannot be assumed free in terminal units.
It does not exclude
different higher-order blockers, nor show that such a P policy
maximizes the full official objective. Establishing/financing
productive blocker states against endogenous P while accounting
for all other priced tags remains the empty-board obstruction.

`check_prepared_rank_three.py` replays 48 actual integer slots,
304 possible carriers, six earlier S pad-pair blockers and
1,168 P guard selections. The continuum proof is analytic,
not inferred from that finite replay.
