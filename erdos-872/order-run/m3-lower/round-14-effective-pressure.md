# Effective tails and two-sided approximation of the static crossing

This is a subsidiary **ideal-model** fact, not a new minimax
coefficient: \(c_{\rm clone,full}\) is a computable real by a
two-sided finite-witness search. Computability does not mean
the search is numerically competitive with the M1 directed
certificates. The explicit unrestricted rank bound below also
removes any need for an unspecified rank-tail constant in the
rare-trigger part of the strictness submission.

## A one-polynomial unrestricted raw envelope

Use the ascending within-head \(s\) coordinates from `977652c`.
The first \(s\) ranges from zero to one, subsequent \(t\) range
from 1 to \(1+s\); the tilted raw element on each coordinate
is \(w_p(t)dt=(t/(1+t))^pdt/t,\ p=1-c\). For **every**
\(c\le7/10\), \(f(s)=(1+s)^2\) obeys
\[
       \int_1^{1+s}w_p(t)f(t)\,dt \le(99/100)f(s)
                   \qquad(s\ge1).
\]
Indeed with \(T=1+s\) the unweighted ratio at \(p=0\) is
\[
    {1\over2}+{2\over T}+{\log T-5/2\over T^2}
     \le {1\over2}+{5\over2T}-{14\over5T^2}.
\]
Use the tangent to \(\log T\) at 2 and \(\log2<7/10\).
The last quadratic in \(1/T\) has maximum \(237/224<53/50\).
For \(T\le7/2\), the uniform weight is at most
\((7/9)^{3/10}\), and
\((7/9)^3<[(99/100)/(53/50)]^{10}\) by integers.
For \(T\ge7/2\) the quadratic decreases from \(69/70<.99\).
The initial raw mass is at most
\(\int_0^1 s^{-7/10}ds=10/3\). Even when \(s<1\),
the second-coordinate integral with \(f\) is at most its
value at \(s=1\), hence at most four. Therefore for raw
rank \(m\ge2\),
\[
 \nu_c\{r=m\}\le(40/3)(99/100)^{m-2},\qquad
 M(c)=\nu_c(\text{one full head})\le4010/3 .
\]
One may use rank moment base \(201/200\), since
\((201/200)(99/100)<1\). For \(c<.7\) the extra tilt gives
\(\nu_c\{u\le z\}\le(4010/3)z^{.7-c}\). These are raw
one-head tail bounds, not replacements for the conditional
foreign **density** on a pinned exact exit.

## An enumerative bracket, not a numerical shortcut

Work on the already certified interior containing the
crossing, e.g. \(c\in[.60,.61]\). For each rational \(c\)
and fixed depth \(n\) the unnormalized after-half
partition \(Z_n(c)\) is computable on both sides to any
rational error. First use the explicit raw estimates to
remove heads of rank above \(m\) or residual below a
positive rational \(z\), with total error bounded by
\(n M(c)^{n-1}\) times the one-head tail. On the remaining
compact fixed-dimensional charts the ordered canonical
restrictions and each feasible integer clone vector are
finite semialgebraic tests: normalized atoms are bounded
below, the maximum multiplicities are bounded, and
cross-mask feasibility uses non-strict budget inequalities.
Except for structural identities their equality boundaries
have measure zero. The residual tilt at rational \(c\)
is computable on this compact interval. Enumerate finer
rational inner/outer boxes and directed scalar bounds,
or use interval sections. The two bounds converge; no
convergence rate must be guessed.

In particular **below** the crossing one can search
over finite \(n\) and precisions for \(Z_n(c)<1\).
Submultiplicativity/Fekete makes this test complete
whenever the after-half pressure is strictly less
than one. A particular unsuccessful finite upper
calculation is not such a certificate.

For the opposite semidecision do not use a single large
\(Z_n(c)>1\); crossed ancestor charges could destroy
concatenation. Enumerate finite \(n\), an integral boundary
rank-slope bound \(K\), finite rank cutoffs and compact
rational unions of word charts. Require the boundary
rank conditions of the finite extraction in `977652c`:
bounded first two ranks, and geometric right-cut tail
of three-neighbor rank sums (allow the bounded last
two truncated sums). For any concatenation of such
words, the M4 three-head cut bounds the additional
log energy at each seam by a computable \(C(K)\)
independent of \(n\) and of all interior rank cutoffs.
In detail a site \(j\) behind the cut costs at most
\(C 2^{s_j}2^{-(n-j)}\), with true rank slope at most
\(K+(n-j)/2\) there; use the bounded neighboring
ranks if straddling a seam. The absolute \(C\) is
effective: the far elementary symmetric sums in
`256a382` are bounded by elementary geometric series
using \(k!\ge(k/3)^k\) and far normalized mass at
most \(1/4\). A conservative explicit rational
upper on the resulting geometric \(C(K)\) suffices.
Directed bounds on \(e^{-C(K)}\) are computable.
Accept only if the after-half compact word mass
times \(e^{-C(K)}\) exceeds one. This is a valid
upper-side crossing witness by repeating that
compact family and paying its actual per-seam bill.

Completeness here is exactly the finite-good-cut
part of `977652c`, not an interchange of rank and
time limits. If unrestricted before-half pressure
is greater than two, a fixed positive-mass source
and a fixed \(K\) have raw after-half mass
\(\exp(\eta n)\) on those boundary-good \(n\)-words
up to a constant along arbitrarily large \(n\).
The rank cutoff and rational compact approximation
are taken **after** one such \(n\) overwhelms
the fixed \(C(K)\). The enumerated family will
eventually pass. The exact critical equality itself
is not given a terminating sign test.

The pressure is strictly increasing at least by
factor \(2^h\) when the exponent is raised by \(h\),
since every head at least halves its budget. Its
interior continuity follows from finite positive
upper and lower exponential bounds and convexity
of the limiting log partition. Thus one may
dovetail upper- and lower-sign searches for ordered
rational endpoints in intervals of arbitrarily small
width around the unique crossing. This computes the
**static** real without identifying it with the game.
The explicit raw inequalities are checked by
`python3 -B check_raw_tail.py`.
