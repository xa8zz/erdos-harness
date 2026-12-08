# An effective static pressure, and exactly what a numerical game gap would need

These are two separate consequences. The first concerns the ideal static
pressure at *every* rational exponent in the already certified interval;
it is not a new directed sign. The second uses the audited physical
strictness proof and does not compute its constants.

## A two-sided ideal pressure oracle with one simple lower test

Write \(p(c)=\log(P_{\rm clone,full}(c)/2)\), let \(Z_n(c)\) be the
after-half length-\(n\) ideal partition, and subscript \(R\) for the
rank-\(\le R\) alphabet. On \([.60,.61]\), at any rational \(c\), each
of the following is semidecidable, for any rational \(z\):
\[
                         p(c)<z,\qquad p(c)>z .
\]
Thus one can uniformly enclose the **whole pressure value** to any
requested accuracy there. This is deliberately not proposed as a
competitive numerical computation.

Here is an explicit finite-rank seam constant avoiding any good-cut
recognizer in the *algorithm*. At a parent \(j\), split off the first
three heads as in M4 `256a382`. Their masks have at most \(2^{3R}\)
choices. One omitted head atom frees more than \(u_j\). In its units
the subsequent atoms have total size at most \(1/4\). For \(k\) of
them, buy \(1+\lfloor1/(ky)\rfloor\) copies of each; the corresponding
coupon costs at most \(k^k\prod y\) in log wealth. Since
\(k!\ge(k/3)^k\), the entire parent log cost is at most
\[
           2^{3R}\left(\log2+\sum_{k\ge1}(3/4)^k\right)
                 <4\,2^{3R}.
\]
For a parent \(j\) at distance \(n=i-j\ge3\) behind the first head
on the right of a cut, mark an atom on that right. All marked atoms
together have size at most \(2^{-(n-1)}\) in the same units. The
other \(k-1\) atoms give an elementary symmetric sum at most
\(4^{-(k-1)}/(k-1)!\). Thus right-touching log cost at \(j\) is at
most
\[
  2^{3R}2^{-(n-1)}
      \sum_{k\ge1}\frac{k^k4^{-(k-1)}}{(k-1)!}
    \ \le\ 48\,2^{3R}2^{-(n-1)},
\]
using \(4\sum_{k\ge1}k(3/4)^k=48\). Older-only subsets retain their
prices; fully prefixed later coupons use their native normalization.
Sum the first bound at the two near parents and the second over
\(n\ge3\). The *whole additional log cost of a cut* is at most
\[
                              D_R=32\,2^{3R}.
\]
This bound may be very wasteful; it is independent of both word lengths.
This argument is about the integer ideal price at each separate mask.
It is not a physical simultaneous clone rule.

The two semidecisions are now straightforward:

* **Upper.** Search \(n\) and directed precisions for
  \(\log Z_n(c)<nz\). This is complete by submultiplicativity.
* **Lower.** Search \(R,n\) and directed precisions for
  \(\log Z_{n,R}(c)>nz+D_R\). Repeating that one entire capped
  \(n\)-block product pays at most \(D_R\) per join, so success proves
  \(p(c)>z\). Conversely the earlier audited all-pressure rank density
  `hour7/joint-pressure/arity-approximation.md` gives
  \(p(c)=\sup_R p_R(c)\). If \(p(c)>z\), fix one \(R\) with
  \(p_R(c)>z\), and then \(n(p_R(c)-z)>D_R\) for some \(n\).
  Since \(\log Z_{n,R}\ge n p_R\), the test will terminate.
  There is no need to compare the growth of \(D_R\) with a rank tail.
  The *proof* of rank density used good cuts before the cutoff;
  one does not infer density by swapping rank and depth limits.

For completeness the finite integral oracle here is effective, not just
convergent with an unknown error sign. The raw rank and small-residual
envelopes in M3 `92759be` give \(M(.7)\le4010/3\),
\(\nu_c(r=m)\le(40/3)(.99)^{m-2}\), \(m\ge2\), and
\(\nu_c(u<z_0)\le(4010/3)z_0^{.7-c}\). To check the new algebra,
the raw unweighted image of \(f(t)=(1+t)^2\) at \(T=1+s\ge2\),
divided by \(T^2\), is
\(1/2+2/T+(\log T-5/2)/T^2\). Tangency at 2 and \(\log2<.7\)
put it below \(1/2+5/(2T)-14/(5T^2)\), maximized at \(237/224\).
Up to \(T=7/2\) multiply by \((7/9)^{3/10}\), giving \(<.99\);
from \(7/2\) onward the quadratic is decreasing from \(69/70<.99\).
The first-coordinate mass \(\le10/3\) and the second-coordinate
\(f\) image \(\le4\) give the stated rank tail. Lowering the exponent
from `.7` multiplies the raw weight by exactly \(u^{.7-c}\).
Remove the tail on each of the \(n\) heads by a union bound with
factor \(n(4010/3)^{n-1}\). On the resulting finite compact charts
all clone multiplicities are bounded, their feasibility is
semialgebraic, and rational-coordinate inner/outer box integration
with directed \(u^{-c}\) encloses the integral. Structural equalities
are taken on their indicated side, not thrown out as null;
nonstructural semialgebraic boundaries have zero Lebesgue measure.

There is even an inexpensive *modulus argument*, not an inexpensive
numerical algorithm. Every head has \(u<1/2\), so the log pressure
gains at least \(h\log2\) under a positive shift \(h\). On the other
hand \(\log Z_n\) is convex by Hölder, so their finite subadditive
limit per head is convex. The rank-one prime interval
\([2/3,3/4]\) gives \(Z_{1,1}\ge1/24\), hence
\(p(c)\ge-\log24-256>-260\) by the seam estimate at \(R=1\).
Also \(p(.7)\le\log(4010/3)<8\). Secants to `.7` now show
\[
   (y-x)\log2\ \le\ p(y)-p(x)\ <\ 3000(y-x),
                  \qquad .60\le x<y\le .61 .
\]
In particular an interval evaluation at a rational test point that
straddles zero and has width \(\varepsilon\) already puts the crossing
within \(\varepsilon/\log2\); an equality oracle is not needed.

## Two physical constants suffice to state a quantitative separation

For **one** funded, stopped physical macro take a certified after-shave
gross multiplier \(A>1\) at the literal crossing \(c_*\), including
every compulsory half and every earlier voucher exactly as in
`whole-join.md`. Let \(u_*>0\) be a lower bound for its actual
full-child residual fractions. For any
\[
          0<d<\min\{c_*,\log A/\log(1/u_*)\},
\]
the uniform whole-child residual tilt gives margin \(A u_*^d>1\)
at \(c_*-d\). The resulting one-prime bridge has some fixed \(h>0\).
If its and the safe macro's minimum log-log drop is \(d_0>0\), and
the absolute high window spans at most \(C\), the period-\(L\)
exponent cost is at most
\(|\log h|(C+d_0)/(Ld_0)\). For **every** \(\eta>0\) first fix a
single \(L\) making this cost \(<\eta\), then take the game limsup
in \(N\), and only then take \(\eta\downarrow0\). Constants, base
thresholds and strategies may depend on \(\eta,d\); the numerical
limsup does not. Sending \(d\) up last gives the sharpened
non-numerical corollary for this certificate:
\[
       c_*-\limsup_N\alpha_i(N)
           \ \ge\ \min\{c_*,\log A/\log(1/u_*)\}.
\]
No single growing period, strategy at the boundary, or uniform
effective asymptotic threshold was asserted. A cruder rational
form is often cleaner: if the *same* after-shave program certifies
\(A\ge1+a\), \(0<a\le1\), and \(u_*\ge2^{-K}\), \(K\ge1\),
then \(d=a/(4K)\) is strictly admissible since \(c_* > .601\),
\(\log(1+a)\ge a/2\) and \(\log2<1\). This supplies a concrete
positive rational gap **once \(a,K\) for that actual program are
given**. No numbers for this pair are supplied by the H11
pressure matrix, the rank-tail bound, or the H12 existence proof.

There is an immediate **falsification test** for a proposed physical
program, even before obtaining \(a,K\). Let \(\ell=48007/80000\)
be the actual Shortener floor and let
\(U=96253648513402881/159968636582790500\) be the independently
audited ideal upper. Then for every after-shave pair as above,
\[
    \frac{\log A}{\log(1/u_*)}
       \ \le\ c_*-\ell\ \le\
       U-\ell
       =\frac{41355089284413893}{25594981853246480000}.
\]
Indeed the minimum in the earlier formula cannot be \(c_*\), since
the game limsup is at least \(\ell>0\). In particular a net
factor-two fixed macro would have to reach a residual at most
\(2^{-1/(U-\ell)}\) somewhere in its program: more than 618 binary
halvings (\(1/(U-\ell)=618.90766\ldots\)). A claim of doubling *and*
keeping every full residual above \(2^{-618}\) therefore conflicts
with the independently audited actual minimax floor. This test uses
the full child's residual, not the smallest **single-head** residual;
it does not say the H12 witness doubles, and gives no numerical
positive lower bound on its gain.

Finally \(p\) being computable and finite-\(N\) minimax being
computable do **not** make the latter's limsup or convergence
computable. The open comparisons for \(p\) are not an upper
bound for the cost of Shortener's adaptive game. The missing
opposite physical strategy, or another game-specific asymptotic
principle, is still a substantive additional problem.
