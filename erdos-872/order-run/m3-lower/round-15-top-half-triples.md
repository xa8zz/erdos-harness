# Exact one twenty-fourth of a genuine unweighted top-half triple sector

Take the three open normalized prime-exponent ranges
\[
 I_s=(.269,.271),\qquad I_m=(.309,.311),\qquad I_h=(.417,.423).
\]
Score one for **every** \(pqh\in(N/2,N]\) with one prime
from each respective range \(N^{I_s},N^{I_m},N^{I_h}\);
score zero elsewhere. If \(T_N\) is their count, either
starter in the actual endpoint game has value
\[
          T_N/24+o(N/\log N)
\]
from the empty board, versus \(T_N/2+O(1)\) in the
reachable all-proper-projections-P-down state. These
are genuine upper-shell unit tickets on an open
\(\Theta(N/\log N)\) family, not just a constructed
set of weighted internal skinnies. This is still a
subtotal: it does not prove a length exponent.

The range \(I_h\) contains the whole interval of
\(1-u-v\) for \(u\in I_s,v\in I_m\) with positive
buffer. Uniformly for \(p,q\) in the first two ranges,
the entire dyadic third-prime shell therefore lies
in \(N^{I_h}\) for large \(N\). PNT and reciprocal
prime sums yield
\[
 T_N\sim {N\over2\log N}
   \int_{I_s}\!\int_{I_m}
        {du\,dv\over u v(1-u-v)} .
\]
For any fixed physical edge \(xy\) in two appropriate
ranges its positive completion mass is at most
\(C N/(xy\log N)\), since the remaining prime is in
\((N/(2xy),N/(xy)]\) with size at least \(N^{.269-o(1)}\).
An individual modeled point has crude incidence at most
\(N/p\), sufficient for the strictly cheaper frontier
and unmatched-point errors; no relative assertion on a
thinned completion profile is needed.

Process three **separate** consecutive point ranges,
then the auxiliary \(ss\) guard ranges, then the three
economic pair ranges \(sm,sh,mh\), then the marked
top-half triples. The successive complete product-log
intervals are disjoint and have fixed positive gaps:
\[
 I_s,\ I_m,\ I_h,\ 2I_s,\ I_s+I_m,\
 I_s+I_h,\ I_m+I_h,\ \{1+o(1)\}.
\]
Each target has exactly one face in each *economic*
stage; \(ss\) is not one of them. At each real
economic stage freeze the aggregate positive after-
weight of its unique face, including all planned
future coupon factors. Earlier realized losses
remove tags; do not assume independent outcomes
between rows or impose a coupon on an individual
low profile. The constant intended fractions are

| stage | \(s\) | \(m\) | \(h\) | \(sm\) | \(sh\) | \(mh\) | full triple |
|---|---:|---:|---:|---:|---:|---:|---:|
| maximum same-type new slots in a P move | 3 | 3 | 2 | 2 | 2 | 1 | 1 |
| guaranteed/booked fraction | 3/4 | 3/4 | 2/3 | 2/3 | 2/3 | 1/2 | 1/2 |

All point maxima are strict floor inequalities on the
specified ranges. No four modeled point primes fit.
For \(sm\) or \(sh\), the large endpoint plus *two*
small primes fits (\(.423+2(.271)<1\)), so the physical
two-for-one is available with a protected small
pair. Three slots of that same bipartite type cannot
occur with at most three factors. At \(mh\) even
one high plus two middle factors is too expensive
(\(.417+2(.309)>1\)), and two highs plus one
middle are also too expensive, giving an honest
singleton. A top-half maximal integer cannot cover
two different top-half targets.

For S in a point/pair stage take the heaviest live
face in that stage; all its genuine proper point
divisors have been settled when it is a pair. A
subsequent P move takes at most the tabulated
number at no greater price. P can match the
weighted point fractions by taking a full group
of current fresh maximum-weight points of the same
type; a previous minimal S generator cannot
divide a carrier of *all fresh* points. The
bounded unmatched endpoints cost \(o(T_N)\).
Neglecting earlier predowns/premature strikes in
a comparison costs at most the original integer
incidence of each affected face. The total number
of turns of a completed point/pair interval is
\(O(N^{u})\) at its upper product exponent \(u\);
future relevant skinnies have product
\(\ge N^{u+\gamma}\) for a fixed \(\gamma>0\).
The crude incidence \(N/b\) on a named later
skinny \(b\) already gives \(o(N/\log N)\) there.
After the point stages an exact currently relevant
squarefree pair is the only new first hit on
its two P-down endpoints. An earlier point strike
on an as-yet unprocessed other point's future
child is still paid, or that ineligible point
is omitted, not treated as a fresh legal point
which has already been lost.

For the matching \(sm,sh\) two-per-strike P lower,
use precisely the readied graph of `b397292`.
Within each fixed-ratio prime bin of the small
range, on its P-retained points draft the \(pp'\)
edges during \(2I_s\). Earlier actual S pair
prehits there are \(O(N^{.423})=o(m_{\rm bin}^2)\).
For any fixed small \(\delta\) the Breaker
all-subsets potential starting below \(1/2\)
makes every \(\delta m_{\rm bin}\)-subset contain
a P-down small pair. Its incident-point and
economic jobs are physically disjoint and the
whole preparation ends before either \(sm\) or
\(sh\). At a fixed larger \(x\), small bin \(Y\)
and frozen effective price class seek two
eligible economic edges \(xy,xy'\) with
\(yy'\) already P-down. The only proper edge
blockers of the affordable \(xyy'\) are those
three edges themselves. If either economic
edge is truly live, the whole integer cannot
already have been a minimal S move; already
down ordinary corners may be credited directly.
Single-sparse remnants are charged on the
original price scale
\(U_{x,Y}=C N/(x y_{\min}\log N)\). Additive
\(\eta U_{x,Y}\) buckets and at most
\(\delta m_Y+O(1)\) sparse losses per bucket
sum to \(o(N/\log N)\) in the successive
tolerance limits, since
\[
 \sum_{x,Y}m_Y U_{x,Y}
          =O\big((N/\log N)
             (\sum_x1/x)(\sum_y1/y)\big)
          =O(N/\log N)
\]
on the fixed bands. Carry these after-stakes
through the other, distinct, pair stages using
their actual selection indicators. The \(mh\)
singleton and final weighted half do not need
an auxiliary affine box.

The budgeted product is
\[
     (3/4)^2(2/3)\,(2/3)^2(1/2)\,(1/2)=1/24 .
\]
The announced preprepared state is legal by
playing \(s2^k\) in the top half for every odd
slot-free proper divisor \(s\) of a marked
triple, with unrelated isolated S top primes.
There are \(O(N^{.734})=o(N/\log N)\) such
distinct skinnies. No marked odd triple divides
the padded proper carrier. Then every still
live marked triple is a unit-draft singleton
and its value is \(T_N/2+O(1)\).
