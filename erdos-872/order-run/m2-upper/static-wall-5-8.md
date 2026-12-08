# The full-board pure-prime paths rule out every static clone test at \(5/8\)

This strengthens [last round's \(2/3\) obstruction](all-subset-obstruction.md)
for exactly the same generous class: all divisor subsets, optimal
label-symmetric static unit-budget charges, a pure-prefix half per
level, no cutoff, separate support phases if wanted. It is a method
obstruction, not a game lower bound.

At a prime parent let \(u\le1/2\) be its residual log fraction. If the
next prime node has residual fraction \(v\), the leading smaller prime
has mass \(a=u(1-v)\), and its remaining tail has mass at most \(r=uv\).
These variables are not independent when *priced*; retain \(v\).
Given only \(u,v\) and the all-prime condition, the \(k\)th elementary
symmetric sum of the still smaller factors is at most \(A_k r^k\) with
\(A_k=1/\prod_{j=1}^k(2^j-1)\), by the finite-tail proof in the
previous note with \(b=1/2\).

The leading singleton contributes at most
\(\log(1+1/\lfloor1/a\rfloor)\) in log loss. Remaining singleton losses
are at most \(5r/4\). For a \(k\)-subset of the small tail use the
clone inequality with \(m_i=1+\lfloor(1-r)/(kx_i)\rfloor\), giving
total rank-\(k\) loss at most \(A_k(kr/(1-r))^k\). For subsets that
also use the leading prime, hold its single copy fixed and instead use
\(m_i=1+\lfloor(1-u)/(kx_i)\rfloor\): their loss is at most
\(A_k(kr/(1-u))^k\), for every \(k\ge1\). The fixed prefix and the
omitted next prime are treated exactly as in last round's cloning
proof. For \(0\le z\le1/2\),
\[
 \sum_{k\ge2} A_k(kz)^k \le (9/4)z^2 .
\]
Indeed the first three coefficients are \(4/3,27/21,256/315\).
Thereafter the term ratio, starting at rank four, is at most
\(3(k+1)z/(2^{k+1}-1)<1/4\). Thus writing \(y=r/(1-u)\),
\(z=r/(1-r)\), a safe survival *lower* factor at this parent is
\[
 h(u,v)=\frac{\lfloor1/a\rfloor}{1+\lfloor1/a\rfloor}
          \exp[-5r/4-y-(9/4)(y^2+z^2)].
\]
The pure-prime one-step measure is \(d\mu_c(v)=v^{-c}dv/(1-v)\).
The lower kernel on a function of the current step is
\(Kf(u)=\int h(u,v)f(v)\,d\mu_c(v)\). Multiplication along restricted
prime paths bounds the optimistically discounted pressure from below
by its exponential growth. At the final prime node there is no unpaid
tail, so one may lower-bound the terminal factor by a positive constant.

At \(c=5/8\) put \(v=s^8/2\). On 256 cells the mass numerator integrates
exactly as \((8/3)2^{-3/8}d(s^3)\). Use the left denominator bound,
the largest possible \(a=u(1-v)\), and the largest \(r,u\) in each
rectangle. Round exponent losses upwards, take the odd Taylor
lower bound to the exponential, and round each matrix entry downward.
Five power steps merely *choose* an integer vector \(f>0\); the exact
entrywise test finally gives
\[
       \min_i (Kf)_i/f_i \ge
       20124444917134383/10^{16}=2.0124444917134383>2 .
\]
Consequently the normalized depth test with one root half per step
cannot contract. More precisely the test excludes *every depth*: if a
depth did contract, submultiplicativity for the full static product
would force asymptotic growth \(<2\), contradicting this lower rate.
Alternatively a fixed-depth policy allowed to vary prices can be
repeated; the clone obstruction bounds every such repeated path. The
strict sign persists just below \(5/8\). Run `clone_transfer_wall.py`.

There is an independent, simpler diagnosis for Round 1's *explicit*
mixed-band costs at \(c=.63\). Keeping the leading prime and bounding
the rest geometrically gives log loss at most
\[
 \log(1+1/\lfloor1/a\rfloor)+
 (1+\lfloor1/r\rfloor)\log(1+1/\lfloor1/r\rfloor)r+
 (4/3)r^2+r^3/2+a(4r+8r^2/3+5r^3/4).
\]
For rank \(k\ge2\) this grants the larger of \(4(k-1)!\) and \(k!\)
times the product. Sum pure-tail ranks using \(A_k\): beyond quadratic
the coefficient series is at most \(r^3/2\) at \(r\le1/4\). For
terms with the leading prime, beyond the two explicit ranks the series
is at most \(5r^3/4\). The consecutive ratios starting at \(k=3\)
are at most \((k+1)r/(2^{k+1}-1)\) for pure terms and
\((k+2)r/(2^{k+1}-1)\) with the fixed leading prime.
Taking the worst \(v\) and integrating in \(u\) gives
**2.008339409 > 2** by `prime_chain_ceiling.py`. Above-square-root
*exterior* offers cannot affect these paths at all: their entire
exterior support lies in a tail of total size \(u<1/2\). Endpoint
closure does not remove a clone merely because the donor was not
maximal—any legal donor extends to a legal maximum.
