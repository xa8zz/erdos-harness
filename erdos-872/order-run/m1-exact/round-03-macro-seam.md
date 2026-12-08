# Exactly what sews in the fresh-block clone law

**Formal pure-prime pressure.** For the coordinate-by-coordinate integrand
in [the clone-pressure law](round-03-clone-pressure.md), write
\(F_j(\mathbf u)=\prod_{i=1}^jH_i\) for a path of length \(j\). There
is an absolute \(C<\infty\), uniform in both lengths and every
\(u_i\in(0,1/2)\), such that at every cut
\[
 e^{-C}F_d(\mathbf u_{1:d})F_t(\mathbf u_{d+1:d+t})
       \ \le\ F_{d+t}(\mathbf u)\
       \le F_d(\mathbf u_{1:d})F_t(\mathbf u_{d+1:d+t}).
\]
Indeed an omitted coupon in the factor at position \(i\le d\) uses
a tail subset \(J\) of relative positions with \(\max J>d-i\).
For a \(k\)-subset, \(-\log\theta(J)\le(2k)^k\prod_{j\in J}x_j\);
here \(x_j\le 2^{-j}\). The sum over subsets beyond distance \(h\)
is at most
\[
 2^{-h/2}\sum_{k\ge1}(2k)^k\,
 \frac{2^{-k(k+1)/4}}{\prod_{j=1}^k(1-2^{-j/2})}
        =O(2^{-h/2}).
\]
Use one distant coordinate for the first factor and all the half-exponents
for the elementary symmetric sum. Summing \(h=d-i\) proves the claim.
Integration gives the same two-sided sewing inequality for \(Z_j(c)\),
hence \(0\le d^{-1}\log Z_d(c)-\log P(c)\le C/d\). Thus a constant
boundary tax is enough in the **static model**. This is independent
of whether that tax is attainable strategically.

`macro_restart.py` rigorously encloses the **unrestarted fresh-block**
amplitude \(Z_d(2/3)/2^d\) at \(d=1,2,3\). Set \(u=z^3/2\);
the integration weight becomes \(3\,2^{-1/3}\,dz/(1-z^3/2)\).
Use 24 equal \(z\)-cells, directed bounds on each cell mass, on
each clone cost, on integer pair capacities and on all products of
coupons. All comparisons and final bounds are integer arithmetic:

| depth | lower | upper |
|---:|---:|---:|
| 1 | 1.382787188909 | 1.432453595716 |
| 2 | 1.680222066196 | 1.833312117430 |
| 3 | 1.970918016197 | 2.285336414481 |

Therefore a true restart with *uniform retained weight* at least .596
at depth 2, or .508 at depth 3, would pay even at \(c=2/3\).
This is a sufficient conditional diagnostic, not a lower bound for
the integer game.

**Why terminal fractional capture does not imply restart.** Take
distinct-pool prime labels \(r\asymp N^{.64},s\asymp N^{.20}\) and
a third pool \(x,y\asymp N^{.06}\). The \(r,s\) are canonical pure
roots in succession, \(r>\sqrt N\), \(s>\sqrt{N/r}\); all the double
extensions \(rsxy\) fit. There are actual reachable positions with

* every \(rs\), every \(rx\), and every \(sxy\) in \(D\);
* every \(rsx\) live;
* **every** \(rsxy\), \(x\ne y\), in \(U\).

First claim the listed down-generators, using harmless prime S
replies. To make a P seed \(v\) an actual maximum when it is not
already down, multiply by an auxiliary prime in \((N/(2v),N/v]\)
outside the target pools. These filler sizes have exponent .16
for \(rs\), .30 for \(rx\), and .68 for \(sxy\); they introduce no
unwanted target factor or collision with a dummy reply in \((N/2,N]\).
Then S plays every \(rxy\), with \(x\ne y\), using harmless large
prime P replies. It is a true *minimum*: \(rx,ry,xy\) are all down,
and the various \(rxy\)'s are incomparable. P and S fillers can
always be distinct where needed, since the prefix takes only
\(O(N^{.84+o(1)})\) turns. One can reuse an auxiliary factor in
different P seed extensions. It is the large dummy moves, not the
auxiliary factors, that must be globally distinct. The poison takes
only \(N^{.76+o(1)}=o(\#\{rs\})\) relevant S moves. In particular
a raw “early spoils per old handle” bound of \(o(1)\) is not enough.

This is a **statewise obstruction**, not a forcing strategy from
the opening: P could proactively store the missing \(rxy\) coatoms.
It even allows all double extensions without the first root and every
single extension in the full-root layer to remain healthy. The script
checks alternate actual maximum/minimum legality on a finite example
with \(r=50021,s=179,N=150rs\) and five pivot primes, verifying all
ten double-extension kills. A strategic sewing theorem must control
the missing coatoms by their completion weight, not only by cardinality.
