# Same real line stocks and same pickup caps, different game value

This is a structural obstruction to one proposed limiting state.
It is a genuine finite endpoint-game result on a sequence of
divisor boards; its weights are supported on specified line
products, **not** all upper-shell integers. It supplies no
new exponent. It strengthens the physical realization of the
three-type stocked-count example by comparing two actual
histories and allowing the hostile player to act from empty.

For each prime \(q\ge3\) index \(q^2\) different point primes
by \((x,y)\in\mathbb F_q^2\). Use three directions:
\(x=a,\ y=b,\ x+y=c\). The \(3q\) slots are the squarefree
products of the \(q\) primes on each line. For fixed \(q\)
choose the primes in a sufficiently narrow interval at
large \(P\) and an integer \(N\) such that
\[
 (\max p)^{\,2q-1}\le N<(\min p)^{\,2q}.
\]
Any two lines of different types meet in one point, so their
union is feasible. Parallel lines cannot both divide a move.
Three distinct lines have at least \(3q-3>2q-1\) points if
all have different directions, or already include a parallel
pair. Thus on any history P can collect at most two new
slots in a move, of different classes. Every P move, even
one on completely different integer labels, P-downs at
most \(2q-1\) of the designated point primes.

## Two reachable histories

At the empty history all line slots and all their pair unions
are initially live. At a cooperative prepared history down
every nonempty **line-free** point set \(T\) contained in
some feasible single/pair union, without scoring any line.
For the integer product \(T\) play
\(T h_T\in(N/2,N]\) on a P turn with a fresh off-plane
prime \(h_T\), while S uses unrelated distinct top-half
primes. There are finitely many requests at each fixed
\(q\); line-free \(|T|\le2q-2\), so \(N/T\) grows without
bound with \(P\). The prime number theorem supplies distinct
tags in the required intervals, disjoint from all point
primes and previous dummy moves (choose the initial budget
with positive slack if necessary). Each carrier is really
maximal, its new prime ensures it is still live, and each
S dummy is a legal isolated minimum. A harmless dummy may
be added to arrange the next mover if required.

After this preparation every still-live line can be struck,
and no one S move can remove two of them: a common divisor
of two live nonparallel lines is just their already
P-down point; distinct parallel lines have no nonunit
common divisor. If an S blocker of a still viable single
or pair were not one of the relevant lines, it would be a
line-free down projection or have a live strict line
divisor and not be a minimal live move. A third line is
not contained in the union of two distinct other lines.
Thus P may claim any pair of remaining different types.
Neutral outside moves can be ignored by the limiting
lower/upper comparisons (a skipped S loss does not help
S). The prepared line subtotal has the ordinary complete
three-type count-game value to \(O(1)\).

## Empty-board S can hit three at a time

After \(t\) S triple-point strikes at most \(3tq\) points
lie on a previously S-killed line. P has made at most
\(t+1\) moves and has P-downed at most
\((2q-1)(t+1)\) point primes, irrespective of which line
products it has actually secured. If a point is outside
both sets, it is still a live prime: earlier S plays in
this opening were other primes. None of its three lines
is P-down, since all prime divisors of a down line are
down. None is S-up, by choice. S plays the point, a
legitimate minimum, removing one additional slot of each
type. For \(t\le\lfloor(q-3)/5\rfloor\),
\[
       3tq+(2q-1)(t+1)<q^2 .
\]
Hence S forces \(T\ge q/5-O(1)\) triple removals from
empty, against *every* real P strategy and for either
starter. No favorable preparation has been assumed.

**Unit-priced slots** distinguish the two histories.
On the prepared board P takes two currently largest
classes. With both sides actually consuming their
designated slots, up to a common integer the sorted
three counts after each P/S round are either
\((0,0,0)\) or \((2,1,0)\), as follows by checking
both transitions. Until the bounded end or first-turn
imbalance P picks two per round. An initial S hit can
be treated by shrinking the other two initial stocks
by at most one in a private simulated game; outside
S passes only help. Conversely S can always strike a
remaining slot, so the score is \(2q+O(1)\).

At empty give each remaining line comparison price
\(2/3\); track actual scored unit lines plus these
remaining prices. A P move adds at most \(2/3\) to
this sum. An S triple removes two. After the initial
triple rounds, S can always target at least one
remaining line using a minimal live divisor of it.
Thus all later paired rounds are nonincreasing and
the unpaired endpoints cost only \(O(1)\):
\[
 \begin{aligned}
    E_{\rm empty}^{\rm line\,units}
       &\le 2q-\tfrac43T+O(1)\\
       &\le {26\over15}q+O(1).
 \end{aligned}
\]
This is a genuine history gap of at least
\(4q/15-O(1)\) on the *same* \(3q\) line slots, even
with identical positive weights, initial line counts
and initial two-type pickup opportunities.

**The unequal-price comparison** from the new adaptive
triangle also separates. Use rewards \(w=(2,1,1)\),
all stocks \(q\). The static continuations
\[
 p^+=(5/4,3/4,1/2),\qquad p^-=(5/4,1/2,3/4)
\]
are both honest upper certificates: a real P pickup
vector \(c\) satisfies
\((w-p^\pm)\cdot c\le\max_{i:c_i>0}p^\pm_i\);
S can strike a remaining maximum-price line or
one of its minimal divisors. P first costs one
bounded unmatched move. Their midpoint is
\(\bar p=(5/4,5/8,5/8)\), with
\(\max_c(w-\bar p)\cdot c=9/8\).
The initial triples at empty each buy \(5/2\) versus
this \(9/8\) maximum. Next always strike a live
divisor of a high line while possible. After the
triples at least \(q-2T-O(1)\) high lines remain,
and one S attack on such a line cannot also divide
a second parallel high line. P also takes at most
one high per turn. Thus these next at least
\((q-2T)/2-O(1)\) rounds each save at least \(1/8\).
Finally choose the cheaper of the two actual static
continuations on the remaining stocks; its price
is no larger than their midpoint. This gives
\[
 E_{\rm empty}^{(2,1,1)}
   \le {5\over2}q-{11\over8}T
        -{q-2T\over16}+O(1)
   \le {35\over16}q+O(1).
\]
On the prepared board the same midpoint/first-high
upper is \(39q/16+O(1)\), and P matches it. Indeed
take a high and the more populous low while high
remains. If P gets \(r\) highs, then
\(r\ge q/2-O(1)\), P has captured \(3r-O(1)\)
score, low imbalance is at most two and the remaining
low population is at least \(3q-3r-O(1)\). P then
takes two lows until one is exhausted. For remaining
low counts \(u,v\) this guarantees at least
\((u+v)/2+\min(u,v)/4-O(1)\) (each initial pair
uses at most one further S loss that round).
At imbalance two this is \(5(u+v)/8-O(1)\).
The lower is therefore
\(3r+5(3q-3r)/8-O(1)\ge39q/16-O(1)\).
The actual history gap for these prices is at least
\(q/4-O(1)\).

This does not say the displayed empty upper bounds are
exact or give a true length exponent. It proves that a
state subroutine which reads only the present slot stocks,
their prices and the largest P bundle vectors can already
lose a linear fraction on a concrete physical band: it
also has to know which shared lower divisors can still
strike multiple slots, or carry a financed allowance
for this loss. `check_line_stock.py` checks the exact
finite geometry, count dynamic programs, opening budgets,
and an actual prime-labeled alternating preparation at
\(q=3\).

## Why this triangle is not yet a positive-density pressure chart

Simply replace every point of a fixed line by an independently
variable prime from a growing point bin. Two tuples of that one
line which agree at a point have a union of at most \(2q-1\)
primes, which fits by the arithmetic construction. Therefore
to certify the same-type cap of one **from the arithmetic
alone**, the tuples of each class would have to have pairwise
disjoint label supports. On a fixed \(q\)-fold product of
pools of size \(m\) there are at most \(m\) such tuples
instead of \(m^q\), a vanishing fraction. Omitting a
fixed proportion of tuples cannot enforce it.

There is a more intrinsic obstruction, with arbitrary
unequal costs. Let \(A,B\) be two incomparable supports
of prime labels with a feasible union in capacity \(C\).
If neither support admits even a one-coordinate doubling
of its own, then
\[
       \min A>C-\operatorname{cost}(A),\qquad
       \min B>C-\operatorname{cost}(B)
\]
(minimum refers to atom cost). Choose \(a\in A\setminus B\)
and \(b\in B\setminus A\). Feasibility of the union gives
\(C-\operatorname{cost}(A)\ge b\) and
\(C-\operatorname{cost}(B)\ge a\). The two strict
inequalities would give \(a>b>a\), impossible. On an
interior positive-density bin chart any feasible own-axis
doubling is available somewhere in the type: if no two
slots coincide on all other axes, a fiber contains at
most one out of its growing minimum-bin population.
Consequently two incomparable, positively dense true
types cannot have both arithmetic same-type caps one and
yet an allowed unconstrained two-type joint move.
If a slot contains the other one there is instead an
automatic payoff/blocking incidence, not independent
stocks. A pressure-scale realization would need allowance
for proper in-type clones, a separately proven sparse-family
weight, or physically paid blockers of otherwise feasible
unions. The above history gap alone cannot be promoted
to a log-exponent improvement.
