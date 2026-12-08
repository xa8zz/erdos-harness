# An exact disjoint equal-mass price theorem

The heterogeneous three-prime knapsack can have a genuine
adaptive price advantage. Its prime pools at different
normalized logs, however, have different exponents in their
natural populations. A tempting way to get comparable slots
from an open prime-log portfolio is to pad each type in its
*own* additional prime pools to a common total log \(t\).
There is an exact obstruction to this for disjoint product
types. It is not an obstruction for the overlapping Hamming
signatures in `d479025`.

For provenance, the unit-load portion below is also a special
case of M4's earlier exact-atom-cover theorem
(`hour4/joint-load/README.md` on the M4 branch), which
explicitly includes sunflowers. The elementary dedicated-
budget floor proof here avoids constructing that cover;
the count-game and prepared-board conclusions state its
consequence for the new adaptive-stock comparison.

Let each type \(i\) be a product of coordinates of positive
costs \(a_{ij}\), with \(\sum_j a_{ij}=t>0\) for every
type. Different types have disjoint pools of labels. One
donor has total budget \(C\ge t\) and may choose integer
multiplicities on any axes. For a type not completed put
\(c_i=0\); otherwise its maximum scored slots from this
donor are \(c_i=\prod_j k_{ij}\). Let
\[
 B_i(s)=\max_{\substack{k_j\ge1\\\sum k_j a_{ij}\le s}}
                  \prod_j k_j
\]
be the *dedicated* capacity, zero below \(t\). Then every
one actual resource-feasible donor satisfies
\[
                        \sum_i{c_i\over B_i(C)}\le1.          \tag{1}
\]
Weights, component ranks, capacities and number of types
may all differ. This is a continuous-cost,
integer-multiplicity statement.

First suppose all represented types have at least two
axes. For just one represented type the conclusion is
immediate. Otherwise write \(C_i=\sum_j k_{ij}a_{ij}\)
for the actual spending in that type. Its spare if it
were alone, \(C-C_i\), is at least \(t\) because another
complete type is present. One of the occupied axis costs
\(ka\) is at most \(C_i/2\). Since \(a\le t\),
\(\lfloor(C-C_i)/a\rfloor\ge(C-C_i)/(2a)\).
Investing the spare in this one axis gives
\[
 B_i(C)\ge c_i\left(1+
       {\lfloor(C-C_i)/a\rfloor\over k}\right)
       \ge c_i\left(1+{C-C_i\over2ka}\right)
       \ge {C\over C_i}c_i .
\]
Sum \(c_i/B_i(C)\le C_i/C\) using **disjoint** charged
axes. Uncompleted type axes merely waste budget.

For arbitrary mixed arities take \(m=\lfloor C/t\rfloor\).
Each singleton type costs precisely \(t\) per label and
has \(B_i(C)=m\). Strip all \(K\) consumed singleton
labels. If no other positive type remains, (1) follows
at once. Otherwise \(C'=C-Kt\ge t,\ m'=m-K\); the
rank-at-least-two part just proved gives
\(\sum_{\rm other}c_i/B_i(C')\le1\).
For **every** type, whenever \(s\ge t\),
\[
 B_i(s+t)\ \ge\
 {\,\lfloor s/t\rfloor+1\over\lfloor s/t\rfloor}\,B_i(s).
\]
In an optimum at \(s\) some multiplicity \(k_j\) is
at most \(\lfloor s/t\rfloor\) because their
\(a_{ij}/t\)-weighted average is at most \(s/t\).
One additional copy on that axis fits the extra \(t\)
and raises the product by at least the stated factor.
Iterating \(K\) times gives \(B_i(C)\ge(m/m')B_i(C')\).
The total in (1) is at most \(K/m+m'/m=1\).

## Implications for stock and for actual boards

At frozen nonnegative slot values \(w_i\) the prices
\(p_i=w_i B_i(C)/(1+B_i(C))\) obey
\[
 (w-p)\cdot c =\sum_i p_i\,c_i/B_i(C)
           \le \max_{i:c_i>0}p_i
\]
for all allowed pickups and subpickups. On a physical
marked subtotal, S can target a live maximum-price
slot by taking any minimal live divisor of it. Against
this score S may kill extra slots; that only helps.
Pair this S move with the following P pickup. Thus
\(\sum_i p_i n_i+O(1)\) is an upper at the corresponding
initial stocks. The bound does not require P to retain
a full product after any adversarial moves. Conversely
in the complete count game P selects a largest-price
live class, obtains \(B_i(C)\) from it, and pairs its
gain \(B_i(C)(w_i-p_i)=p_i\) with the next S loss.
The handful of incomplete last packets in each class
costs \(O(\sum_iB_i(C)\max w)\). The exact fluid
value is therefore \(\sum_i p_i x_i\), including
mixed arities. There is no further adaptive premium
or saving in that complete model.

There is a physical prepared realization of its lower
for buffered whole product bins with growing labels.
Suppose all modeled primes are odd and at least
\(Y\gg\log N\), the type costs use upper bin endpoints
with strict feasible-budget margins, and its coordinate
pools grow. At a cooperative prephase, P can down
*every* initially required slot-free divisor \(s\)
of a potential pure dedicated box, without scoring
any marked slot. Such an \(s\) lacks some prime of a
slot in that box, so \(s\le N/Y\) and is odd. Take
the unique \(k\) giving
\[
                  N/2 < s\,2^k\le N .
\]
Since marked slot products are odd, a marked slot
dividing this even top-half maximal move would
already divide \(s\), impossible. Different \(s\)
have distinct odd parts. S interleaves unused
top-half primes through this \(\le N/Y\) preparation;
the normalized internal marked bins are away from
that top-prime shell, so there are enough unrelated
primes. For this cooperative lemma skip \(s=1\),
not a game vertex. This argument works for any finite
collection of odd squarefree marked slots and larger
finite donors with the same prime floor, whenever
the requisite unrelated S dummy primes exist.

Now a common divisor of two distinct live marked
slots is either absent (disjoint types) or lacks
a required coordinate of their own type (different
tuples on the same private grid); such a divisor was
prepared. Therefore one S move hits at most one live
marked slot. For any fixed positive-density unclaimed
set on a whole private type, the elementary Cartesian
supersaturation lemma gives a feasible full dedicated
\((k_j)_j\)-box all of whose slots are in that set
once the bins grow. For completeness, on an axis
many fibers have density at least half the global
density and so contain many \(k_j\)-subsets of that
coordinate pool. Average over these subsets and
repeat on the remaining axes. The box is physically
unblocked: any blocking S generator dividing its
union would either be a previously downed slot-free
divisor, or contain an ordinary slot of that box;
the remaining corners all are live and a strict
superset of one live slot cannot be a legal minimal
S move. Legal P extends the box to a maximal live
multiple and can count any additional marked claims
only favorably.

Apply the largest-price P pairing until a class falls
below a fixed \(\delta\) fraction of its original
population. P can then retire this small remainder
in the comparison at cost at most its full remaining
ticket value; take the growing-bin limit then
\(\delta\downarrow0\). Equivalently project to a
smaller virtual comparison which has already lost
that residual class. Thus the genuinely reachable
prepared board realizes the dedicated sum
\(\sum_i p_i n_i+o(\sum_i n_i)\) for fixed weights
and types, not merely the abstract complete-count
game. On an actually empty board shared subslots
within a private grid can still give S earlier
multi-kills, so the equality is **not** an empty-board
unweighted theorem.

Positive buffered type charts with slightly perturbed
equal totals have the same finite pickup menu if every
feasibility boundary keeps its strict sign after
normalizing them to the common \(t\). Unbuffered
equality cases need their own one-sided analysis. The
substantive point is that balancing the masses by
*private* padding removes, rather than automatically
lifts, the heterogeneous adaptive price gap. New
same-band pressure couplings require some genuinely
shared axes or a separately controlled unequal-scale
schedule. Exact small integer allocations and the
mixed-arity floor step are replayed by
`python3 -B check_balanced_types.py`.
