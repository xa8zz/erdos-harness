# Exact ten-million-board minimax for 901,586 satellite targets

On the *full*, rootless, all-odd squarefree knapsack \(K_{10^7}\),
score just the faces containing a prime \(p>10^7/12\). For arbitrary
play of the one-sided endpoint game, the exact P-score is **418,111
P-first and 352,390 S-first**. These are genuine full-board minimax
values for the specified **partial payoff**, not the full all-unit
score, a static policy match, or an exponent. All selected facets
and all S interdictions can be actual integers on the board.

**An exactly solvable continuation.** If the core primes
\(C=\{3,5,7,11\}\) have been settled, write \(A\subseteq C\) for
those assigned down. Every untouched outer \(p\) is now a rooted
unit star with \(k_p=|\{q\in A:pq\le 10^7\}|\) leaves. Its only
outside divisors are core primes. There are no cross-fiber
comparisons, and other components have zero payoff and can be
ignored (both sides have nonnegative initiative). A zero-leaf star
is a single item. A nontrivial star taken by P pays 2 immediately
and creates \(k-1\) independent singles; taken by S it disappears.

For any multiset of such stars and singles the exact strategy for
both is to take one of the largest remaining nontrivial stars,
then alternate the final singles. To prove this, assume the rule
for smaller positions. An alternate first *star* changes only the
order of a standard decreasing draft: the sum of \(k-1\) on P's
won stars can only worsen for the deviating player. The number of
P-star captures and the final mover are unchanged, so rounding
the singleton bank preserves that comparison. For an alternate first
*single* let \(A_o,A_e\) be the sums of \(k-1\) on odd/even entries
of the sorted remaining stars. Always \(A_o\ge A_e\). If there are
an even number of stars the two options differ just by replacing
\(A_o\) with \(A_e\) (or vice versa for S) under the same rounding:
\(1+\lfloor(b-1+a)/2\rfloor=\lceil(b+a)/2\rceil\) and
\(\lceil(b-1+a)/2\rceil=\lfloor(b+a)/2\rfloor\). If the number
is odd, taking a star additionally wins one more star worth 2 in
place of the one immediately captured single, making that choice
at least one point better for the mover. Thus, for given next
player the exact score is \(2\#\{\text{P's stars}\}\) plus half of
the final bank (rounded up if P starts that bank, down otherwise).

Meanwhile an individual star has Hanner temperature and mean
\((k+3)/4\) for \(k\ge1\), or \(1/2\) for an isolated single:
P's first capture leaves \(k-1\) frozen singles at the proposed
temperature, and S can end the star. Write \(\Phi(A)\) for the
sum of the means. All these post-core temperatures are at most
\(7/4\). Hence either start is within \(7/4\) of \(\Phi(A)\),
regardless of how many stars are present.

**Force the prefix without assuming a core-first S.** At P's first
turn take the product of all currently available core primes. Initially
this is 1155; after S starts on 3 it is 385. Both are affordable and
exceed 12, so a carrier vaccinating all these primes cannot touch
any outer fiber. If P does *not* vaccinate an available \(q\), let S
play that live prime immediately. For an upper bound then generously
give every other available core prime to P for free. The monotone
down/up coupling makes this a genuine upper bound. All but at most
one outer fiber are pristine: one P move affects at most its own
outer fiber. Its banked plus still attainable mass is at most five;
after core clearing it is a star or just independent residual singles.
Thus the upper is \(\Phi(A\setminus\{q\})+5+7/4\).
For \(A=C\) and for \(A=C\setminus\{3\}\), the *smallest* drop
\(\Phi(A)-\Phi(A\setminus\{q\})\) is \(2767/2\), far exceeding
\(5+2(7/4)\). Hence every optimal P opener in either relevant
state does vaccinate every available prime. In particular it
cannot use an outer fiber to obtain an extra opening capture.

For the S-start minimax it suffices to check all prime openings
by endpoint dominance. If she plays \(q\in C\setminus\{3\}\), P may
vaccinate every other prime in a single carrier: their exact S-next
scores are 397,483 (\(q=5\)), 407,442 (\(q=7\)) and 416,728
(\(q=11\)), all greater than 352,390. An outside prime either
has no scored multiple or spoils just one fiber, and leaves 1155
legal: even \(\Phi(C)-5-7/4>352390\). This proves that 3 is the unique
optimal *minimum* on opening. For completeness a one-sided nonminimum
opening also cannot improve or tie: if it does not divide 1155,
vaccinate all core primes (at most one nonintact fiber). If it does
divide 1155 and is composite, omit one of its prime factors \(q>3\)
from that carrier. The always-guaranteed subtotal on the pristine
fibers using the other three vaccinated primes is already at least
\(\Phi(C\setminus\{q\})-7/4>352390\). The remaining unassigned prime
cannot hurt this protected subtotal; its only affected scored faces
have cofactor \(q\).

At the optimal states the intact star histograms for \(k=0,1,\dots\)
are (425460,90186,39836,37144,5534) and (515646,39836,37144,5534).
The precise S-next draft values are 418111 and 352390. The first
histogram contains 598,160 prime roots and 901,586 weighted vertices.
`python satellite_exact.py` reproduces all sixteen \(\Phi\) and
both-star values, and compares the sorted draft to unrestricted
finite play 7,392 times. `nominal-core.csv` shows why this calculation
is possible: on the nine primary cutoffs \(10^3\)–\(10^7\) the
squarefree nominal core contains no composites and its entire prime
product is affordable. This fact is not asserted asymptotically.

A separate implementation checked 277,271 star-game states, 1,522
actual projection/donation comparisons on 22 small boards and an
induced graph with integer labels from the true board. Concrete
maximal vaccination witnesses are 4,849,845 (opening P) and 1,616,615
(after S plays 3). If P instead misses any available prime, the
more conservative five-point allowance applied to the exact
P-to-move draft gives respective uppers 416,733 and 351,012.
