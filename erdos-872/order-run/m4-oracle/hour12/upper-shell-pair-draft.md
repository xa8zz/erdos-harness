# An exact empty-board constant on unweighted upper-shell semiprimes

Fix \(1/3<a<b<1/2\). Use the actual rootless endpoint divisor
board on \(\{2,\ldots,N\}\). Give unit score to every integer
\[
  pq\in(N/2,N],\qquad N^a<p<N^b,\qquad p,q\text{ prime},
\]
and zero score to all other integers, without deleting any moves.
Write \(W_N\) for the number of marked targets. For either starter,
\[
 \begin{split}
   W_N&\sim\frac N{2\log N}
       \log\!\left(\frac{b(1-a)}{a(1-b)}\right),\\
   E_{\rm empty}&=\tfrac16 W_N+o(N/\log N),\\
   E_{\rm prepared}&=\tfrac12 W_N+O(1).
 \end{split}
\]
The prepared history is physically reachable, and has the same
initial marked pair inventory and the same exact list of possible
one-pair P choices. Thus the history ratio is \(1/3\) on an actual
**unweighted \(N/\log N\)-scale upper-shell family**, as opposed
to the \(4/9\) on the all-pairs-fit harmonic chart. The difference
is that P cannot buy two of the large endpoint primes together.
Neither result is the exponent of the complete game.

Let \(L\) be the indicated small-prime pool and
\[
 H=\{q\text{ prime}:N^{1-b}/2<q\le N^{1-a}\}.
\]
For all large \(N\) the two pools are disjoint and every marked
product has one endpoint in each, so there is no multiplicity
correction. Every two lows fit, no two highs fit, and no three
designated points fit (the least point exceeds \(N^{1/3}\)).
Thus a P move banks at most two lows, at most one high, and at
most one marked product. Any attempted purchase of a single live
point, or of two fresh low points together, is feasible by taking
a maximal live multiple; the proof that their product stays live
is exactly the prime-divisor argument in `dense-pair-draft.md`.
S can strike one point at most. A move other than a struck point
can kill at most one marked product. No claim is made that every
low–high combination fits.

For \(p\in L\) its partner count is
\(\pi(N/p)-\pi(N/(2p))\sim N/[2p\log(N/p)]\), uniformly in this
range by the PNT. The prime harmonic sum with the continuous
weight \(1/(1-s)\), \(s=\log p/\log N\), gives \(W_N\) as stated.
For example \(a=9/25,\ b=11/25\) gives the empty constant
\(\log(88/63)/12\) times \(N/\log N\).

## Match the two different point drafts

Use geometric prime bins of fixed ratio \(1+\eta\), truncated at the
pool boundaries, with \(J=O_\eta(\log N)\) on each side. Denote the
bin populations by \(L_i,H_j\), their eventual banked counts by
\(A_i,B_j\), and the total pool counts by \(m_L,m_H\).

In the first phase the enforcing player settles the lows, without
relying on the opponent to follow phases. For P's lower strategy
respond to an S low hit in its bin by two fresh lows in that bin,
fill any spare places elsewhere, and on a different S action take
any two remaining lows. Bank a last singleton if necessary.
The last S hit of any bin can lack one or two responses; hence
\(A_i\ge2 L_i/3-O(1)\) for every \(i\). For S's upper strategy
pad each preceding P pickup of *new low points* to two seats with
nulls, sample one seat uniformly after observing the move, and
strike the same bin if its sampled low has a live companion there;
otherwise take any live low. An initial S turn can choose freely.
For each fixed bin, sampled count minus half the number of new P
lows in that bin is a stopped martingale of second moment
\(O(m_L+1)\), even when P plays from history. At most the last
sampled hit in that bin goes unmatched by a same-bin S strike.
Include the last sample in the analysis if P exhausts the pool.
Consequently
\[
            \mathbb E(A_i-2 L_i/3)_+=O(\sqrt{m_L+1}).
\]
P always settles up to two lows per own turn in the lower, and S
always settles a low per own turn in the upper. Under either policy
the *entire* first phase therefore has only \(O(m_L+1)\) turns.
The total number of high points struck or banked early is at most
that order, regardless of their concentration on particular bins.

Then settle the highs. Each player can now claim a single high at a
time. For the lower, a P response to a high-point hit takes another
high in that bin when possible, else any live high. For the upper
S analogously matches an immediately preceding P high acquisition,
else takes any live high. Each bin has at most one end mismatch;
an unmatched start/end costs at most a constant more. Consequently
\[
 \sum_j(H_j/2-B_j)_+=O(m_L+J+1)\quad\text{under P's policy},
 \qquad
 \sum_j(B_j-H_j/2)_+=O(m_L+J+1)\quad\text{under S's}.
\]
The earlier exceptions are summed, not bounded separately by
\(O(m_L)\) in every bin. This second stage lasts \(O(m_H+1)\)
turns under either policy.

## Return from coarse stocks to every real marked terminal

For any fixed zero/one matrix of whole low–high rectangles \(C_{ij}\)
the original count is \(\sum C_{ij}L_iH_j\). On the finally banked
vertices it is \(\sum C_{ij}A_iB_j\). These bilinear forms are
coordinatewise increasing. Take lower/upper coordinates, as
applicable, one side at a time; \(A_i,B_j\) being correlated
does not hurt because both error coefficients are bounded by the
full other-side population. The respective one-sided difference
from \((1/3)\sum C_{ij}L_iH_j\), in expectation for the S upper, is
at most
\[
 O\!\left(J\sqrt{m_L+1}\,m_H+
                    m_L(m_L+J+1)\right)=o_\eta(N/\log N).
\]
Indeed \(m_L\le N^b,\ m_H\le N^{1-a}\), whereas \(b/2<a\)
and \(2b<1\). This **absolute** estimate does not require a lower
population on each partial end bin or a conditional survival law.

Bracket \((N/2,N]\) by the union of rectangles lying wholly
inside the shell and the union of rectangles intersecting it.
If a rectangle straddles an endpoint, its possible products
are within a factor \((1+\eta)^2\) of that endpoint. For each
low prime \(p\), the high partners in these boundary bands
number \(O(\eta) N/(p\log N)+o_\eta(N/(p\log N))\) by the
uniform PNT at fixed \(\eta\). Sum \(1/p=O_{a,b}(1)\).
Thus the two original rectangle counts differ by
\(O_{a,b}(\eta)N/\log N+o_\eta(N/\log N)\). Outer rectangles
used here count **pairs of identities** for an upper estimate;
some products in them may exceed \(N\), and none is played.
It follows, letting \(\eta\downarrow0\) after the large-\(N\)
limit, that the full actual target count on the bank is bounded
below/above by \(W_N/3+o(N/\log N)\) under the matching policies.

Only \(O(m_L+m_H+1)=o(N/\log N)\) such banked pairs could have
been scored directly by P or killed individually by S in these
two phases: a point strike cannot kill a pair with both endpoints
in the final bank. All other targets outside the bank are already
S-barred. Each remaining banked pair is a live minimum *and* is
itself maximal because it lies in the top half. Both players can
settle precisely one per their turn. This last factor \(1/2\)
gives the formula. As usual a randomized S bound in expectation
against all P is an upper on deterministic finite-game minimax.

For the prepared comparison, for **every** point \(r\in L\cup H\)
let P choose \(r\,2^{\lfloor\log_2(N/r)\rfloor}\in(N/2,N]\).
These distinct maximal carriers share only powers of 2 and
never contain any other designated prime. S uses unrelated
top-half primes; there are \(\gg N/\log N\gg m_L+m_H\) of them.
Every indicated move is legal, every point becomes down, and not
one marked pair is removed. A neutral turn sets the desired next
starter. The prepared value is exactly \(\lceil W_N/2\rceil\)
or \(\lfloor W_N/2\rfloor\).

`python3 -B check-shell-pairs.py` uses integer-power comparisons for
the endpoints \(a=9/25,b=11/25\) and a direct reciprocal-boundary
prime sieve. At \(N=10^{12}\) it counts 14,857 low primes, 2,688,950
high primes and 6,154,085,635 actual marked top-half products. At
\(N=99,991\) it checks the direct products and each actual dyadic
preparation carrier. These are integer-geometry checks, not a fit
of the limiting minimax constant.
