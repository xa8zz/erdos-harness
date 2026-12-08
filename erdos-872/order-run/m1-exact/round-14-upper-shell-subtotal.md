# A both-starter exact unit-weight upper-shell subtotal from empty

For an explicit family \(\mathcal T_N\subseteq
T_N=(N/\log^2 N,N]\), play the real monotone divisor game from
empty, scoring only the **number** of elements of \(\mathcal T_N\)
assigned down. Write \(R=\lfloor(\log N)^{3/2}\rfloor\). There
are stocks \((4n,4n,5n)\) per copy below, with
\(n\asymp R/\log R\). For both starters the minimax on this
unweighted subtotal is
\[
                     (169/4)n+O(1).
\]
No cooperative prephase or query of future play is used. This is
*not* an asymptotic value for all of \(T_N\), hence not a new
game-length exponent.

## A positive-density complete prime menu

Allow every pair of the three prime types except a duplicate of
type 3, and allow no triples. Payoffs are \(w=(6,4,5)\), inventory
\((4n,4n,5n)\). For a pure marked-prime example this menu uses
all primes in \([.50,.54]\sqrt N,[.65,.69]\sqrt N,
[1.25,1.30]\sqrt N\), whose stock proportions are \(4:4:5\)
by the prime number theorem. Rounding to exact counts only changes
the full-bin result by \(o(n)\).

The best once-for-all priority price on the named stocks is \(85/2\)
per \(n\). Indeed valid books include
\(p=(17/4,13/4,5/2)\) and \(q=(4,8/3,19/6)\). For any static
book \(A,B,D\) its one-type floors are \(4,8/3,5/2\), respectively.
If \(B\ge D\) then \(A\ge B\) since \(B\le4\), so
\(2A+D\ge11,\ 2B+D\ge9\), yielding
\(4A+4B+5D\ge40+D\ge85/2\). If \(D\ge B\), then
\(B+2D\ge9\) and \(4A+4B+5D\ge77/2+(3/2)B\ge85/2\).
Both displayed books attain it.

The actual minimax is \(169/4\), strictly less by \(1/4\).
S first hits class 1 at price \(t=(4,45/16,3)\);
\(\max_C(w-t)\cdot c=4\). At its exit the remaining prices
equal \((p+3q)/4\), so use the cheaper real continuation.
For the matching P take \((1,0,1)\) for \(3n/2+O(1)\)
turns, then double 1 until exhaustion. There are ample items
in the first phase even if S hits only one requested type.
With \(K\) off-high S hits and \(u\) double-1 turns,
\(3u=n+K+O(1)\), and score \(=(41/2)n+4K+O(1)\).
The remaining baseline \((4n,7n/2)\) has exact two-type
value \(87n/4\): split \(B\ge D\) vs. \(D\ge B\) in
\(B+D+\max(B,D)\ge9,\ B\ge8/3,\ D\ge5/2\).
The two minimal endpoints dominate any candidate with
\(B\ge13/4\) or \(D\ge19/6\), respectively. Hence the lost
continuation is at most \(\max(13/4,19/6)K<4K\). Apply H13's
finite identification and `round-14-stock-primal.md` for the
uniform bounded loss, or use `stock_polytope.py` for the coefficient.

## Two unopened anchors, no artificial weights

Use \(M_1=32=2^5,\ M_2=45=3^2 5\), each with six divisors.
For sufficiently large \(N\), choose distinct primes
\[
       N/(1.01M_jR^2)<D_j\le N/(M_jR^2).
\]
Their product exceeds \(N\). Split the primes in each of the
three disjoint intervals
\([.090,.094]R,[.109,.113]R,[6.900,6.905]R\) alternately
between the two copies. Take \(4n,4n,5n\) from each copy
respectively, where \(n\) is the largest common such integer.
PNT gives a positive limiting fraction and \(n\asymp R/\log R\).
For type \(i\) mark exactly \(w_i\) of the integers
\[
                  D_j s p,\qquad s\mid M_j,
\]
including \(s=1\). They are all distinct. Their smallest
normalized size is \(\gg 1/R>1/\log^2N\) eventually; their
largest is \(\ll1/R<1\). Every allowed pair fits as the *rich*
carrier \(D_jM_jpp'\), since \(.113(6.905)<1\).
Two bare type-3 roots do not fit because \(6.9^2>1.01(45)\).
No triple of bare roots fits eventually since
\(.090^3R>1.01(45)\). No one move contains both \(D_j\).

**P lower.** On its first turn P opens an unaffected copy
with the full \(M_jD_j\) times its requested first prime pair.
When S starts, its legal minimum is a single prime, and the
prime supports of the two copies (including the small factors)
are disjoint. At least one copy is entirely untouched. At a
later P turn every prospective private prime not struck by S
and not already collected by this P construction is still
live. All divisors of \(M_jD_j\) are already down. A previous
minimal S move dividing the requested future rich carrier
would therefore have to be a requested private prime: if
it contains such a prime properly, that still-live divisor
prevented minimality at the earlier time. The rich carrier
is not already down since it contains a live prime. Thus every
prescribed affordable batch of remaining primes can be taken
with all its tags. A non-minimal P multiple need not be forced:
the arbitrary principal-down-claim formulation has exactly the
same minimax as the maximal-endpoint formulation
(`round-02-endpoint-bridge.md`). Equivalently extra incidental
P claims only help by its inclusion coupling. S hits at most
one of the still-untouched prime roots on each turn of this
strategy; an off-copy turn can be pessimistically simulated
as one phantom S hit, keeping the virtual live set smaller.

**S upper.** On its first turn S strikes an unopened \(D_j\).
It is a legal prime. If P started, its first integer could not
contain both anchors. In the unstruck copy prepay all \(w_i\)
units whenever the bare root \(D_jp\) first becomes down, even
if some rich tags never actually score. Newly prepaid bare
roots on any one P move obey the stated pair menu; an earlier
tag cannot earn a second payment. On each required S turn a
still-live bare root can be killed by one of its live minimal
divisors; collateral only lowers remaining inventories. A
root already up needs no payment. The opening forced other-
anchor kill allows at most one additional bounded P pickup
before this S accounting starts. This proves the asserted
both-starter upper, using no assumption about arbitrary P's
other choices or vaccination of unmarked small primes.

**Exact finite two-copy initiatives.** Write \(V_P(x)\) for
the ordinary P-first complete-stock Bellman value. Empty S-first
is exactly \(V_P(x)\): take one anchor to upper-bound, or open
an unaffected copy to lower-bound. Empty P-first is exactly
\[
                 \max_{c\in C,\,c\le x}
                      \{w\cdot c+V_P(x-c)\}.
\]
For the upper kill an unopened anchor after the first P move.
Prepay its first bare-root pickups on the remaining copy even
if P had not taken all the rich tags. The finite stock upper
then couples every later P pickup with a virtual one and every
required S hit with one actual live divisor, with collateral
only lowering physical live stock. For the reverse choose a
maximizing \(c\) and play its *pure* rich carrier in copy 1.
If S's first response divides a future pure carrier there,
it cannot divide a pure carrier in coprime copy 2: switch and
earn at least \(w\cdot c+V_P(x)\), no smaller by monotonicity.
Otherwise all still-needed copy-1 exposed carriers survive:
stay there with a second P turn and value \(V_P(x-c)\).
All previous divisors of the opened common prefix are down.
Thus both identities concern the genuine game, not a virtual
choice for P to double-move against a real interference.

The strictly suboptimal frozen priority in this argument concerns
the *active complete* catalogue, not a strategy class for the
full original board. Even deploying every prime anchor of magnitude
\(\asymp N/R^2\) yields only \(O(N/(R^2\log N))\cdot
O(R/\log R)=O(N/(R\log N\log R))\) such last-shell tags.
The exponent question requires repeated financed savings on
descendant value, not addition of sparse final clusters.

**Literal arithmetic check.** `python3 check_shell_board.py` uses
\(R=100000,\ m=2^{11213}-1,\ D_1=11291722m+1,\ D_2=8021310m+1\)
and \(N=32D_1R^2\). These concrete \(R,N\) need only satisfy the
displayed fit and shell inequalities; they are not on the chosen
asymptotic \(R(N)\) sequence. The program verifies Lucas–Lehmer
for \(m\), both Pocklington certificates with known prime factor
\(m>\sqrt{D_j}\), and upper-shell membership via
\(\log N>11212(2/3)\). On the literal 11,275-bit board it checks
130 unit tags, 162 legal rich singles/pairs and 7,152 concrete
divisor incidences. The active stock S/P-first values are `39,45`.
On the two-copy empty board, first-S minimax is exactly `45`;
the two-opening formula gives exactly `50` for first-P.
