# A sharp three-stock obstruction to one static price

The supportwise price rule for a stocked band is exact in the
two-type count model. It is **not** exact for three types, even
for an ordinary integer knapsack. Both examples below have exact
asymptotic minimax values. They exhibit a phased Shortener action,
not an improved asymptotic exponent on the empty divisor board.

An available type-\(i\) slot is worth \(w_i\) to P. P can remove
any available pickup vector \(c\) from a finite down-closed set
\(\mathcal C\), scoring \(w\cdot c\). S removes any one live slot,
not necessarily in the preceding pickup's support. The initial
integer counts are \(nx+O(1)\). The usual static upper uses
\[
  0\le p_i\le w_i,\qquad
  (w-p)\cdot c\le\max_{i:c_i>0}p_i \quad(c\ne0).
\]
S can strike a maximum-price type; a round whose needed type
has just been exhausted costs only \(O(1)\) overall per type.
The certified amount is \(np\cdot x+O(1)\). A convex average
of optimal static prices remains an upper on the *value* of
any continuation, although it need not be a valid static
price. This distinction is what S exploits.

## 1. Triangle pickups, exact value

Let \(\mathcal C\) consist of all singles and pairs of **distinct**
types. Use \(w=(2,1,1)\) and \(x=(a,1,1)\), \(0<a\le1\). Then
\[
 \inf_{\rm static}p\cdot x=\tfrac54+\tfrac54a,\qquad
 \frac{V(nx)}n=\tfrac54+\tfrac{19}{16}a+O(1/n).
\]
The same asymptotic holds for either starter.

Write \(h\) for the high price and \(l\le m\) for the sorted low
prices. Since \(h\ge1\) and \(m\le1\), the three pair
constraints imply \(2h+l\ge3,\ l+2m\ge2\), with
\(l\ge1/2\). On \(l\le2/3\) this gives the least possible
cost \(3a/2+1+(1-a)l/2\); on \(l\ge2/3\) use \(m\ge l\)
and the same inequality for \(h\). The first expression is
minimized at \(l=1/2\), yielding the bound, attained by
\((5/4,3/4,1/2)\) or its low swap.

While H is available S always strikes H. The interior price
\(q=(19/16,5/8,5/8)\) obeys
\((w-q)\cdot c\le19/16\) for every pickup, including one
that used no H. Upon H exhaustion choose the cheaper remaining
low price order \((3/4,1/2)\) or \((1/2,3/4)\). This costs
at most \(5/8\) times remaining total low stock, just the
continuation boundary of \(q\). The last unmatched pair costs
\(O(1)\).

For the opposite inequality P takes H and a slot of the currently
larger low type whenever H remains. The low imbalance stays at
most two. If P gets \(r\) H slots, then \(r\ge an/2-O(1)\) and
the remaining low stock satisfies \(L\ge2n-3r+an-O(1)\);
passes by S only help. Exhaustion of both low stocks cannot
precede this phase by more than an endpoint, since \(a\le1\).
On two remaining one-slot types P takes the pair while possible
and then half the lone type, earning at least
\(L/2+\min(L_1,L_2)/4-O(1)\ge5L/8-O(1)\).
Adding \(3r\) gives the claimed lower.

The gain cannot always be credited to a fixed type priority.
Against high-first then a predesignated first low, P takes
H plus the **other** low in its first phase; the predesignated
first low has \(n+O(1)\) remaining and the other at least
\(n/2-O(1)\). The next priority phase therefore supplies
\(n/2-O(1)\) low pairs; direct counting gives at least
\((5/4+5a/4)n-O(1)\). Against a low-first order P takes H
plus the other low until all H are obtained; the residual
low stocks are equal up to \(O(1)\), giving at least
\((5/4+7a/4)n-O(1)\). The adaptive low tie is not an
irrelevant fixed choice.

**Physical arithmetic model.** Take \(q\ge3\) a prime power,
index \(q^2\) similar-sized distinct primes by the affine plane,
and use the lines in three different directions as the three
types. A slot is the product \(L\) of its \(q\) point primes.
Keep \(q,q,\lfloor aq\rfloor\) lines in the respective classes,
with the last count assigned to the high class. For fixed \(q\)
make the prime interval narrow, and take a budget \(N\) between
twice the product of any \(2q-1\) primes and the least product
of \(2q\) such primes. This is possible by increasing the common
prime scale. Two parallel lines do not fit. Every cross pair
fits including a factor 2. No third line is contained in a
cross pair: its intersections with the two lines cover at most
two of its \(q\) points. Any three lines have union size at least
\(2q\).

Use unit target weights on all designated \(L\) and on \(2L\)
for the high class only. A cooperative legal prephase can
P-down every divisor of each \(2\,\mathrm{lcm}(L_i,L_j)\)
that contains no complete designated line, leaving the lines
live. For each such divisor \(T>1\), play \(T h_T\) in the
top half with \(h_T\) an outside prime. The outside prime
interval has ample room after \(q\) is fixed, since \(T\)
omits at least one point of the union; interleave disjoint
top-half prime S moves. The targets now simulate the above
payoffs: any S blocker of a bundle of still-live lines must
contain one of those live lines and cannot be a different
minimal strike. P can take a maximal multiple of the
bundle including 2, and S can strike any live line to remove
all its tags. Arbitrary off-stock moves and incidental P
receipts do not invalidate the upper or greedy lower. This
is an actual reachable *designated unit-weight endpoint
subgame*, not the value from optimal empty-board play.
The construction uses growing rank and correlated line slots.

## 2. An ordinary integer knapsack, exact value

Use costs \((30,51,34)\) in capacity 100 in order \(H,A,B\),
with \(w=(7/4,2,3/2)\), stocks \((a,1,1)n\), \(0<a\le1/2\).
The maximal pickups are
\[
 (1,1,0),\ (0,1,1),\ (1,0,2),\ (2,0,1),\ (3,0,0).
\]
All are strictly feasible. Here
\[
 \inf_{\rm static}p\cdot x=\tfrac94+\tfrac{11}8a,\qquad
 V(nx)/n=\tfrac94+\tfrac{21}{16}a+O(1/n).
\]
Indeed \(p_H\ge21/16,\ p_A,p_B\ge1\), from the pure maximum
pickups. The mixed low pair gives
\(p_A+p_B+\max(p_A,p_B)\ge7/2\). Thus
\(s=p_A+p_B-9/4\ge0\) and \(\min(p_A,p_B)\le1+2s\).
When \(s\ge1/16\), the high lower \(21/16\) pays the desired
static bound. Otherwise \(\max(p_A,p_B)\le5/4+s<p_H\).
If \(A\) is the smaller low price, the \(H+A\) inequality
gives \(p_H\ge11/8-s\); if \(B\) is the smaller low,
\(H+2B\) gives \(p_H\ge11/8-2s\). Since \(a\le1/2\)
this proves the static lower. Both \((11/8,5/4,1)\) and
\((11/8,1,5/4)\) attain it by the displayed finite menu.

The valid phased upper hits H while it is present, using
\(q=(21/16,9/8,9/8)\). The largest possible \( (w-q)\cdot c\)
equals \(21/16\), attained by \(3H\) and by \(H+A\).
When H is gone, choose the better static low price order
\((5/4,1)\) or \((1,5/4)\), at cost at most \(9/8\) of the
low total. A fixed endpoint error covers a last H pickup.

P matches this by taking \(3H\) until the last at most two
leftovers. In \(r\) such turns \(r\ge an/4-O(1)\), P gets
value \(21r/4-O(1)\), and S has made \(M\le4r-an+O(1)\)
strikes on the lows. The two-low residual value is at least
\(A+B+\min(A,B)/4-O(1)\): P takes \(A+B\) while both
are present; at least \(\min(A,B)/2-O(1)\) pair rounds occur.
Following either exhaustion, P gets the former total remaining
stock in value up to \(O(1)\) from ordinary \(A\) singles
or \(B\) doubles. Thus the child is at least \(9n/4-5M/4-O(1)\).
Combining gives the desired lower. No regular pattern is
presumed for S's attacks.

This cap is realized literally by three prime pools near
\(N^{.30},N^{.51},N^{.34}\); narrow the normalized intervals
inside the strict cost gaps. A common prepaid \(2^7\) permits
**unit tags** \(p2^j\) with \(0\le j<7,8,6\), respectively;
this scales all rewards by 4. P can take \(2^7\) times any
feasible group of new primes since there is strict room in
the large-\(N\) inequalities. S can strike the actual minimum
prime. The \(2\)-powers were already down, so no proper
unexpected minimum prevents those joint acquisitions.
This gives the exact local value from a reachable state on
the specified tagged payoff. The pool stocks may be obtained
by taking subsets; their full arithmetic counts at the three
different powers are **not** comparable. These internal tags
are not a lower bound for the official terminal top-half score.
Off-portfolio schedules cannot turn these facts alone into an
empty-board pressure sign.

`check_adaptive_triangle.py` and `check_adaptive_knapsack.py`
give exact endpoint and count-game checks, including both movers.

## 3. A separation with full comparably populated prime bins

For another ordinary cap take costs \((3,3,4)\) at capacity
11, weights \((3,5,4)\), and stocks \(n(5,7,14)+o(n)\).
Equivalently every pickup of up to three slots is allowed
except three slots of the third type. The best supportwise
price upper is \(235n/3+o(n)\); the phased upper is at most
\((235/3-7/24)n+o(n)\).

Two static minimizers are
\[
     p=(17/6,23/6,8/3),\qquad
     r=(9/4,15/4,35/12).
\]
Their feasibility is checked over all 19 vectors including
zero. For any feasible prices \((A,B,C)\), the pure pickups
give \(A\ge9/4,\ B\ge15/4,\ C\ge8/3\).
If \(A\ge C\), then \(B\ge15/4>3\ge A\ge C\) and
the first-plus-two-thirds and second-plus-two-thirds pickups
give \(A+C\ge11/2,\ B+C\ge13/2\).
Hence \(5A+7B+14C\ge73+2C\ge235/3\).
If \(A\le C\), one first plus two thirds gives \(A+3C\ge11\).
Multiply the latter by \(14/3\), \(A\ge9/4\) by \(1/3\),
and \(B\ge15/4\) by 7 to obtain the same lower.

The average \(q=(61,91,67)/24\) has residual values
\(w-q=(11,29,29)/24\). Every pickup therefore has residual
value at most \(87/24=q_2-1/6\). S always strikes type 2
while it remains. There are at least \(7n/4-o(n)\) matched
such rounds, since P takes at most three of that type per
turn. At exhaustion switch to the cheaper restriction of
\(p,r\) on the actual remaining stocks; its cost is no
larger than the average. This proves the strict improvement.

Here one can use **all primes** in intervals with respective
endpoints
\[
  [.70,.725]N^{1/3},\quad [.76,.795]N^{1/3},\quad
  [1.01,1.08]N^{1/3}.
\]
Their counts have ratios \(5:7:14\) by PNT. The greatest
permitted triple fits with a strict multiplicative margin,
whereas \(1.01^3>1\); the least quadruple exceeds \(N\)
for large \(N\). These are actual pickup caps for every
move. For example, choose five cofactor primes in
\([.80,.85]N^{2/3}\) and attach the first \(3,5,4\) to the
three types, respectively: the resulting targets are
distinct and in the top half. Striking a live base prime
bars all its targets. A P-down base prime gives its target
count as an **upper on exposure**; it is not a promise
that every cofactor or target will be won. Unrelated direct
S attacks may make the upper stronger.

The normalized prime-log widths of these three intervals
shrink to zero as \(N\) grows. This case neither asserts
positive continuum pressure measure at \(1/3\) nor converts
the fixed number of cofactor terminals into an empty-board
power saving. The rational interval and price calculations
are in `check_adaptive_prime_thirds.py`.
