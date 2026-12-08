# The square-root hinge: when the half-draft really is sharp

This is a local, adversarial **upper bound on selected exact-target
scores**, not a bound on total game length.

Fix a suffix product \(s\), remaining budget \(x=n/s\), and distinct
possible child primes \(p_i\) with \(p_ip_j>x\) for \(i\ne j\). Suppose
each \(d_i=sp_i\) is legal at entry, and all \(w_i\) targets in group
\(i\) are proper multiples of \(d_i\) in the upper half. Then Shortener
can restrict the number of these targets ever played to at most
\((\sum_i w_i+\max_i w_i)/2\) from a Prolonger turn, or
\(\sum_i w_i/2\) from a Shortener turn.

Play a legal \(d_i\) of largest original \(w_i\) until there is none.
This kills its whole group and scores none of its targets. Distinct
\(d_i\) are incomparable. If an outside move divides \(d_i\), it kills
every target of \(i\). The only other way to make the blocker unavailable
is a move *divisible by* \(d_i\), which can secure at most one group:
the lcm of two blockers is \(sp_ip_j>n\). Any already-scored target
also secured its group in this sense. Charge each newly secured group
after a Shortener deletion to that deletion. Its blocker was then
legal and had weight no larger than the one Shortener chose. A first
Prolonger move, if any, secures at most the maximum group weight.
Secured and deleted groups are disjoint, proving the bounds. If
the actual board ends, every scored group was already secured.

**Sharp real-board family.** For \(n>16\), take the primes
\(n/4<q\le n/2\), and one target \(2q\) per prime. With \(m\) such
primes the exact-target minimax score on the *entire integer board*
from a Prolonger turn at the empty history is \(\lceil m/2\rceil\).
The upper bound is the sweep. For the lower bound, play a live target
on each Prolonger turn: the first one disarms 2, the only shared
proper divisor, so each later reply can kill at most one unscored
target. A reply equal to a target scores it. After the initial history
\((4)\) with Shortener to move the value is \(\lfloor m/2\rfloor\):
2 is already disarmed and no \(2q\) was lost. The unconditioned
Shortener-first board is different (2 can be played immediately).

Thus the many-label \(2/3\) effect below the capacity threshold cannot
simply be inserted at every node of a rank-free suffix tree. For sparse
chains \(p_i>\sqrt x\) the lcm obstruction is real, including with
off-family interior carriers. A strategy that exploits genuine
multi-child vaccination must consider comparable-sized factors for
which two candidates *fit simultaneously*, or avoid counting these
child blockers as obligatory.

`python check_square_root_hinge.py` checks both exact scores by
unrestricted minimax recursion on small actual integer boards.
