# A sharp linear carrier-rank threshold for omitted-head pure paths

**Result.** Take \(d\) positive suffix log sizes \(x_i\le2^{-i}\),
\(\sum_i x_i\le1/2\). For nonempty \(J\subseteq[d]\) let \(b(J)\)
maximize \(\prod_{i\in J}k_i\) over integer \(k_i\ge1\) with
\(\sum k_ix_i<1\). Define \(b_M\) with the extra condition
\(\sum k_i\le M=Cd\). For every fixed \(C_0>e\) and \(C\ge C_0\),
\[
 0\le\sum_{J\ne\varnothing}
 \left[\log(1+1/b_M(J))-\log(1+1/b(J))\right]
 \le K(C_0)/C.                                            \tag{1}
\]
The constant is uniform in \(d\) and all the allowed sizes. For
\(1\le C\le e\) this sum is **unbounded** as \(d\) grows, even with
the dyadic envelope. The asymptotic order \(1/C\) in (1) cannot
uniformly be improved. This is a theorem about the cloning ledger,
not the original asymptotic exponent. It is specifically a
**multi-pivot Cartesian box**, not a single cloning pivot.

**Proof.** For rank \(r=|J|\), \(h=\lfloor Cd/r\rfloor\), set
\[
 k_i=\min\{h,\lceil1/(2r x_i)\rceil\},\qquad
 w_i=\max\{1/h,\min(1,2r x_i)\}.
\]
These are admissible counts: \(r h\le M\) and their cost is strictly
less than \(1/2+\sum_{i\in J}x_i\le1\). Consequently
\(1/b_M(J)\le\prod_{i\in J}w_i\). A cap can bind only when \(J\)
contains some \(i\) from \(T=\{i:x_i<1/M\}\); otherwise the cost
constraint itself implies total count \(<M\). On \(T\),
\(w_i\le 2r/M\), whence \(\sum_{i\in T}w_i\le2r/C\). Marking one
such small coordinate and dropping the nonnegative full-price
term, the rank-\(r\) contribution in (1) is at most
\((2r/C)e_{r-1}(w)\), with \(e_j\) the elementary symmetric sum.

Use the generating-polynomial estimate
\[
 e_{r-1}(w)\le e^{1-r}(1+e/h)^d
       \prod_{i=1}^d(1+e\min(1,2r x_i)).
\]
The last product is \(O(r^2)\): the first
\(\lceil\log_2(2r)\rceil\) factors cost at most 4 each; the sum
of the remaining \(2rx_i\)'s is at most 1. To bound the middle
factor put \(y=M/r\ge C_0>e\). Then
\(\log(1+e/\lfloor y\rfloor)\le e/y\).
Indeed use \(\lfloor y\rfloor\ge y-1\) and \(t=1/y\). The derivative of
\(et+\log(1-t)-\log(1+(e-1)t)\) is nonnegative for \(0\le t\le1/e\),
since \((1-t)(1+(e-1)t)\ge1\); the expression vanishes at 0.
Thus the rank sum is bounded by
\[
 (O(1)/C)\sum_{r\ge1} r^3\,\exp((e/C_0-1)r),
\]
which proves sufficiency.

For necessity, \(\log(1+1/b_M)\ge1/(2b_M)\) and AM–GM gives
\(b_M(J)\le(Cd/r)^r\). For \(r\le\sqrt d\) one has
\(\binom dr\gg d^r/r!\) with an absolute constant. Stirling gives
the lower bound \(c\sum_{1\le r\le\sqrt d}(e/C)^r/\sqrt r\) on the
capped sum; it tends to infinity for \(C\le e\). The *uncapped*
sum stays uniformly bounded for the entire dyadic family: using
the same ceiling counts without \(h\),
\[
 \sum_{|J|=r}1/b(J)\le (2r)^r e_r(2^{-1},2^{-2},\ldots)
   =\frac{(2r)^r\,2^{-r(r+1)/2}}{\prod_{i=1}^r(1-2^{-i})}.
\]
Its rank sum converges. Thus the difference diverges as claimed.
Finally with \(d=1\) and \(x_1\downarrow0\) the difference tends to
\(\log(1+1/\lfloor C\rfloor)\), giving sharp \(1/C\) order.

**Link to the labelled knapsack.** Under successive pure-prime
roots \(u_j\in(0,1/2)\), a subset's full initial prefix has each
of its factors forced to one copy: doubling its \(h\)-th factor
before the first omission would cost at least 1. After the first
omitted prime the local sizes are \(x_i=u_j\cdots u_{j+i-1}
(1-u_{j+i})\) and satisfy precisely the two hypotheses. Thus on
each of the \(d\) omitted-head suffixes the loss from restricting
*global* carrier rank to \(Cd\) is \(O(1/(C-1))\), reserving
at most \(d\) labels for the initial prefix. Prefix-only singleton
coupons are unchanged. The entire product is changed by at most
\(\exp(O(d/(C-1)))\). This controls one genuine barrier in trying
to make M1 `792fdb0` quantitative: a working box now has at most
\(2^{Cd}\) protector faces. It does not prove that one family
contains enough integer targets, or that all families can be priced
simultaneously on an actual-score game.

The \(O(d/C)\) total log loss is not usually \(o(d)\) for one
fixed \(C\). On every pure path, just take the global subsets
\(\{1,\ldots,j-1,i\}\) with \(i-j\ge3\log_2 d\). Their full
residual capacities are at least \(2^{i-j}-1\); their capped
capacities are at most \(Cd-j+1\). The sum of the uncapped log
costs on this family is \(o(1)\) by the geometric tail. Summing
the capped costs over the \(d-j-O(\log d)\) available \(i\)'s
and taking a Riemann sum gives the uniform lower
\[
  d\left[1-(C-1)\log\frac C{C-1}+o(1)\right]
    \sim d/(2C)\quad(C\to\infty \text{ after }d\to\infty).
\]
Thus choosing a large constant **after specifying the desired
per-level precision** matters; a single constant does not
preserve the limiting pressure exactly.

`clone_cap.py` compares the full and capped integer optima and a
second independently constructed feasible product in 2,916 small
knapsack instances. For \(d=7,x_i=2^{-i-1}\), the total log losses
at \(C=2,4,8,16\) are 1.26451122, .20928264, .04199236 and
.00721804 respectively. The finite tests are not used in (1).
