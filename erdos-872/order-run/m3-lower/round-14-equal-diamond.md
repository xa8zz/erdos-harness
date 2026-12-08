# A synchronized five-type diamond with an adaptive price gap

The rank-two bipartite theorem in `round-14-minimal-overload`
excludes the *internally equal* case. This is not merely a
logical qualification: equal-scale actual prime pools give
a counterexample if that condition is removed. This is still
a marked-subtotal/stock result, not a full game-length
exponent.

Pick four disjoint actual prime intervals with endpoints
\([.70,.74], [.75,.80], [.81,.85], [.86,.90]\) times
\(N^{1/3}\). All triples of modeled factors fit in \(N\);
no four do for large \(N\). Index pools \(0,1,2,3\) and
let the five edge types be
\[
              a=01,\quad b=02,\quad c=12,\quad
              d=03,\quad e=13 .
\]
Their slots are genuine products of one prime from each
pool. All have normalized log size tending to \(2/3\);
two complete triangles share edge \(a\). Take values
\(w=(1,7/4,1,1,1)\). By PNT the vertex-pool cardinalities
are in ratio \((1,5/4,1,1)+o(1)\). With \(n\) the square
of the first pool's size, stocks are
\[
             (5/4,1,5/4,1,5/4)n+o(n).
\]
Apart from declining some directions, a donor can take two
slots of the same edge, or the three edges of either
triangle \(abc,ade\), or at most a cross-triangle pair of
single edges. The latter wedge case is real (e.g. \(b,d\))
but never constrains the certificates below. Capturing
multiple tuples in one type is *already* priced by its
real dedicated cap two.

**Every supportwise static certificate costs at least
\(109n/24+o(n)\).** Write prices \(p_i=2w_i/3+z_i\),
\(z_i\ge0,\ p_i\le w_i\); the lower follows from pure
two-copies, and upper clipping is harmless by downward
closure. The \(abc\) witness is always \(b\), since
\(p_b\ge7/6>1\); the required cut is
\[
                  z_a+2z_b+z_c\ge1/12.
\]
For \(ade\) some \(i=a,d,e\) witnesses
\(z_a+z_d+z_e+z_i\ge1/3\). If \(i=a\), multiply this
cut by \(5/8\) to obtain extra stock-weighted cost at
least \(5/24\). Otherwise add half of each cut: every
coefficient fits the given stock vector, giving the
same \(5/24\). The initial floor cost is \(13/3\).
The lower price is attained by *both*
\[
        p=(5/6,7/6,2/3,2/3,2/3),\qquad
        r=(2/3,29/24,2/3,5/6,2/3) .
\]
All two-singleton wedges satisfy the ordinary support cut
already at the pure floors. These are lower/upper
certificates for the class of static **supportwise prices**,
not an optimality claim about all stationary policies of
the actual board with many additional possible moves.

**An adaptive S upper is \(163n/36+o(n)\), smaller by
\(n/72+o(n)\).** The midpoint is
\[
      v=(3/4,19/16,2/3,3/4,2/3).
\]
On every resource-feasible donor \(u\),
\((w-v)\cdot u\le55/48\), attained in triangle \(abc\).
The other triangle gives \(5/6\), the best pure gives
\(9/8\), and every residual wedge gives less than
\(55/48\). S strikes type \(b\) first, at value
\(v_b=57/48\), until it is gone. In a complete count model
where each S strike deletes one slot, this takes at least
\(n/3-O(1)\) rounds. Then choose the cheaper of the
two actual supporting prices \(p,r\) on the remaining
stocks, whose price is at most their midpoint. Relative
to the initial midpoint cost \(109n/24\) the opening
saves at least \(n/72-O(1)\).

The same **upper** is valid on the truly empty marked
integer board, not just a reachable preparation. To
hit a live \(b\)-slot take a minimal live divisor of it.
It may destroy many \(b\)-slots simultaneously. In \(t\)
opening rounds the number \(k\) of such S removals is
at least \(\max(t,n-2t)-O(1)\), since P takes at most
two new \(b\)-slots per move. The total midpoint saving
is at least \((57k-55t)/48\ge n/72-O(1)\); stock rounding
and the starting-player endpoint add \(o(n)\) on the
specified original prime arrays. Other real S losses
can only help this upper. The subsequent static prices
are physically serviceable by a minimal divisor of a
largest-price remaining slot. No corresponding P lower
or exact true empty value is asserted here.

The diamond demonstrates that equal *exponents* and
comparable natural populations alone do not rescue
static prices once overlapping proper subsets can
overload. It is not the positive-width angular-safe
rank-two pressure window of the Hamming proof: in
each participating edge the two true normalized
prime logs both tend to \(1/3\), differing here by
only \(O(1/\log N)\). Indeed the graph's odd cycles
enforce these internal equalities for a common ideal
sum. The robust signed-angle chart excludes just
this degeneracy. `check_equal_stock.py` verifies
all actual pickup vectors and static/phase arithmetic.
