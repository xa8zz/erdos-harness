# An exact adaptive advantage in a physically realizable prime subtotal

Mark prime types with knapsack costs \((4,5,7)\) out of 12,
weights \(w=(3,7,5)\), and stock \(x=(9n,9n,14n)\). For the
payoff consisting **only** of the weights of these marked primes
assigned down, the true monotone divisor game has value
\[
             (1225/12)n+O(\sqrt n)
\]
for either starter. The best once-for-all marked-type priority
for S gives \((205/2)n+O(1)\), worse by \((5/12)n+o(n)\).

For the physical realization take distinct marked primes in
\((N^{(1-\eta)a_i/12},N^{a_i/12}]\) for each type and fixed
\(0<\eta<1/13\). Use \(N\) large enough for the indicated stocks;
these disjoint intervals contain arbitrarily many primes.
A collection fits precisely when \(\sum a_ic_i\le12\): otherwise
its product strictly exceeds \(N^{13(1-\eta)/12}>N\). A product
of live marked primes has no previously claimed minimum divisor.
Indeed an earlier S prime divisor would already kill a constituent;
an earlier composite minimum cannot consist of these still-live
primes since any of them was below it at that time. Nor can this
product already be down, when one of its factors is still live.
P may take it and extend to any live maximal carrier; extra pickups
only help, by downward closure and monotonicity. S can always hit
one chosen marked prime, and hits at most one on any minimal turn.
Off-target turns do not improve a player's optimum. This is the
honest prime-subtotal reduction of `round-02-core-freeze.md`, not
a construction of a Hamming availability matrix. No length payoff
or distribution of priced physical descendants is implied.

**Static benchmark.** The two books from (1) of the stock note
are \(p=(11/4,19/4,5/2)\), \(q=(9/4,14/3,23/8)\). Directly
check the feasible maximal pickups \(3e_1,2e_2,e_1+e_2,e_1+e_3,
e_2+e_3\). For any valid book write \(A,B,D\) for its prices;
singleton-class vectors give \(A\ge9/4,\ B\ge14/3,\ D\ge5/2\).
If \(A\ge D\), then \(B>D\) since \(A\le3\); hence
\(2A+D\ge8,\ 2B+D\ge12\), and \(9A+9B+14D\ge90+5D
\ge205/2\). If \(D\ge A\) then \(A+2D\ge8\), giving
\(9A+9B+14D\ge98+2A\ge205/2\). Both books attain this minimum.
The fixed-order primal/dual argument in the stock note supplies
the matching physical fixed-priority P replies up to \(O(1)\).

**Adaptive upper.** S hits type 2 until exhaustion. Its preprice
\[
            t=(91/36,\ 14/3,\ 8/3)
\]
satisfies \(\max_{c\in C}(w-t)\cdot c=14/3\); both \(2e_2\)
and \(e_2+e_3\) attain it, and all other feasible vectors give
less. After type 2 is gone, the remaining two prices agree with
\((5/9)p+(4/9)q\); choose the cheaper actual continuation book.
Total reward is at most \(t\cdot x=(1225/12)n\).

**Matching P.** On its first \(2n\) replies P takes \(e_2+e_3\).
There are enough of both even if every S turn hits either one.
Then take \(2e_2\) until that class is exhausted, allowing one
partial terminal round. Let \(K=s_1+s_3\) count S strikes off
type 2 in the stock game. If there were \(u\) double-2 rounds,
type-2 conservation and the round count give
\(3u=5n+K+O(1)\). Hence the first-phase P score is
\((10+112/3)n+(14/3)K+O(1)\). Remaining stocks are
\((9n-s_1,12n-s_3)+O(1)\).

With type 2 gone the feasible dual requires \(A\ge9/4,\ D\ge5/2\)
and \(A+D+\max(A,D)\ge8\). The two endpoints
\((11/4,5/2)\) and \((9/4,23/8)\) respectively dominate every
point with \(A\ge11/4\) or \(D\ge23/8\); all minimal prices
therefore obey \(A\le11/4,\ D\le23/8\). At the full continuation
\((9n,12n)\) the optimum is \(219n/4\): on \(A\ge D\) use
\(9A+12D\ge36+(15/2)D\), and on \(D\ge A\) use
\(9A+12D\ge48+3A\). Removing \(s_1,s_3\) costs at most
\((11/4)s_1+(23/8)s_3\) in this two-type value, less than the
preceding phase's \((14/3)K\) gain. The two-type identification
and (1) of [the block comparison](round-13-stock-blocks.md) turn
it into a genuine reply within \(O(\sqrt n)\), uniformly in the
realized remaining stocks. The two phases sum to \(1225n/12\).
