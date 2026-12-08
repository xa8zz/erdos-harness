# Every profitable unrestricted ideal pressure is playable

**PASS `977652c`.** Combined with the audited genuine game theorem
`13fa7b6`, for both starters \(\limsup\alpha_i(n)\le
c_{\mathrm{clone,full}}<.603\). This is an exact *one-sided*
comparison, not an equality, a numerical value for the ideal
crossing, or convergence of the saving exponent.

**Raw integral.** In ascending atom order put
\(R_i=u+\sum_{j\le i}x_j,\ s_i=R_{i-1}/x_i\). Then \(R_r=1\),
\(x_i=R_i/(1+s_i)\), and \(R_{i-1}/R_i=s_i/(1+s_i)\).
Descending construction makes the coordinate Jacobian triangular;
therefore \(u^{\lambda-c}\prod dx_i/x_i=\prod
[(s_i/(1+s_i))^{1+\lambda-c}\,ds_i/s_i]\). The smallest atom
is the successful last crossing, \(0<s_1<1\); preceding failed
crossings and ordering give \(1\le s_{i+1}\le1+s_i\), with
boundary null sets. At \(\lambda=2/5,\ c\le.61\), taking exponent
.79 is conservative.

For \(i\to i+1\), charge the full suffix beginning at \(i+1\),
and the suffix beginning at \(i\) minus \(i+1\). If another
atom follows also charge the suffix at \(i\) minus \(i+2\), or
minus both \(i+1,i+2\). They are all nonempty proper masks,
distinguished by smallest included atom and deletion set.
No full-head half is hidden in their product. For the full suffix
the extra-copy count is at most \(\lfloor t\rfloor\) for
\(t=s_{i+1}\). For a deletion, set
\(d=(1+s)/t=x_{i+1}/x_i\ge1\); the missing copy \(x_{i+2}/x_i\)
is at most \((1+s)(1+1/t)\). If \(v\) extra copies are off the
smallest selected atom, these cost at least \(dv\) and multiply
the product by at most \(2^v\). Thus
\((1+\lfloor E-dv\rfloor)2^v\), maximized **upward** over \(v\),
bounds the clone product. Its coupon is an upper bound as needed.

**Directed operator.** On a state rectangle the implementation takes
\(E\) at the upper \(s\) and lower \(t\), and \(d\) no larger than
its true value, using \(\max(1,(D+i)/(j+1))\) for grid indices
\(i,j\). Integer saturation returns coupon 1, never a smaller loss
factor. A floor discontinuity at the upper integration endpoint
has measure zero. The integrable initial singularity uses integer
upper/lower bounds for the primitive \(s^p/p\); the continuation
weight is decreasing for \(t\ge1\).

For \(f=(1+s)^3\), finite rows use upper \(f\) values in the
continuation and lower \(f\) values in testing \(Tf\le .9 f\).
For \(s\ge10\), put \(z=1+s\): integrating \((1+t)^3/t\) from
1 to \(z\) and dividing by \(z^3\) gives at most
\(1/3+3/(2z)+4/z^2\); even the larger arity weight times this is
below .9. The final-transition source is at most \(as\le1.7f\),
so \(17f\) is a supersolution on the **entire half-line**. All
finite-length partial sums are bounded before taking their
increasing limit. The 160 tightening sweeps keep the tail at the
original supersolution and take minima of valid upper envelopes.
Keeping only bounded internal states with a zero boundary would
not justify this conclusion.

**Finite-to-unrestricted and the actual game.** Adding
\(\lambda\log(2^ru/g^*)\) to the stationary log surplus leaves
\((g^*)^{1-\lambda}\), while adding \(\lambda\log(3^r u)\)
leaves \(g^*\). Bound each by the appropriate power of the
head's own proper-mask coupons; inequality goes upward. Both
integrals must be compared with **two**, as there is one
mandatory half per head. The resulting two strict negative mean
log drifts are exactly those used in the physical `13fa7b6`.
Transfer is done at one fixed rank before the arithmetic limit.

The unrestricted ideal equilibrium has finite relative entropy
and mean rank. In Part II its predictive densities form a uniformly
integrable martingale under past-law times raw-reference measure;
relative entropy controls this, conditional Jensen and Fatou give
the limiting mean, and \(Q(\log q_k<-t)\le e^{-t}\) controls the
negative tails. The good-boundary cost summed over earlier heads
is uniform in word length and rank cap. Fix the boundary quantile,
then the long word length, then clip interior arity. The simpler
independent entropy-conditioning proof in
`../joint-pressure/arity-approximation.md` gives full pressure
equality as well as the needed positivity equivalence. For the
likelihood-event route, use the event to lower-bound the raw mass
of the **whole rank-good set** prior to finite box approximation;
an arbitrary measurable event need not contain rectangles.

**Checks.** Clean default replays were
\(1760568300536/10^{12}\) and \(1935384351341/10^{12}\). A 64
mesh gave 1.775432318226 and 1.949817980656, and a separate
\(D=96,S=16\) mesh gave 1.765473513959 and 1.940142855330.
Finite independent tests covered 38,400 proper-mask cases and
27,600 outward deletion caps. `descending.py` is an additional
check on the end drift using the opposite orientation and fewer
coupons, with a certified geometric tail: its coefficient *after*
the half is \(989116831315603/10^{15}<1\). These fractional
bounds do not imply the bare rank-weighted moments converge.
