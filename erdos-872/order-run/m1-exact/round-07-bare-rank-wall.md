# The unweighted all-arity debit moment diverges

For any \(1/2\le c<1\), summing over all ordered canonical roots,
\[
       \sum_{r\ge1}2^r\int_{\mathrm{rank}\ r}
                   u^{1-c}\prod_i\frac{da_i}{a_i}=\infty.
\]
The same follows for \(3^r\). This is an obstruction to the
**bare** sufficient all-law drift test, not a divergence under a
profitable path law, and not an obstruction to a fractional
entropy test with intrinsic coupon costs retained.

Set \(R_0=1,\ R_i=1-\sum_{j\le i}a_j,\ x_i=a_i/R_{i-1}\) and
\(t_i=1/x_i\). The triangular coordinate Jacobian is
\(\prod da_i/a_i=\prod dx_i/x_i=\prod dt_i/t_i\) as a positive
measure. The first crossing is the last atom exactly when
\(1<t_r<2,\ t_i\ge2\ (i<r)\). Ordering \(a_i\ge a_{i+1}\) says
\(t_i\le t_{i+1}+1\); these are all constraints. Also
\(u=\prod_i(1-1/t_i)\). Thus prepending one earlier atom from
the current smallest-to-largest state \(t\) has kernel
\[
 Tf(t)=2\int_2^{t+1}(1-1/s)^{1-c}f(s)\frac{ds}{s}.
\]
Restrict every prepended \(s\) to \([2,14]\); because \(c\ge1/2\),
replace its power by the lower bound
\(\sqrt{1-1/s}\ge2(s-1)/(2s-1)\). Subdivide into \(1/128\)
cells, take only complete cells below \(t_{\rm lo}+1\), lower
bound the numerator at the left endpoint and \(1/s\) at the
right, and round each mass down. `python3 bare_rank_wall.py`
proves the resulting positive integer matrix has
\[
              \rho\ \ge\ 1057580638/10^9>1
\]
by one positive vector and exact row ratios. A positive-measure
interval of final \(t_r\) near 2 can reach the first selected
cell; its integral times the repeated kernel grows at least
geometrically. An infinite-rank transfer must therefore use
more than the raw \(\int 2^r u\) bound. All finite stationary
witness drifts in [`5957122`](round-07-banked-trimer.md) are
computed directly and unaffected.
