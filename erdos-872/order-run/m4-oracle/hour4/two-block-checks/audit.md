# M3 470630c: independent one-third Bellman certificate

The numerical sign **passes in all 100 state rows**. The section-1 debt
identities give the real recurrence \(B'/B=D/(t v)\), with
\(D=1+t\) ordinarily or \(D=1+t+R/2\) in the macro. Thus each prime
mass is tilted by \(v(t v/D)^{1/3}\). With fixed old \(B\), the ordinary
log-prime variable is \(\log B-\log t\). For a macro the second is
\(\log B-\log t+\log R\), so the absolute two-variable harmonic Jacobian
is \(d\log t\,d\log R\); there is no \(1/2!\) or additional factor for
the second prime. The admissible ratio already fixes the order.

The routines import no submitted code. They share the nine specified
potential values and the state bins (part of the numerical claim);
they implement directed interval propagation, different arithmetic
precision, possible destinations, fractional powers, and sums from the
transition definitions, not by reading any matrix row. In particular the
macro **upper** retention used for the potential destination subtracts
a lower bound on its tax, rather than using the coarse gross cap
\(\chi/4\).

* `independent.cpp` integrates in \(z=t^{1/3},R\). The coarse
  \(0.002\)-by-\(0.01\) grid on the paper's compact ranges gives
  \(\min_j (T\phi)/\phi\ge100871669841365/10^{14}=1.00871669841365\),
  on row 94 (\(u\in[.470,.475]\)). The separate finer grid also drops
  every cell whose possible clone-floor quotient changes: it gives
  \(100985652299895/10^{14}\) on row 91.
* `second_chart.cpp` uses a different physical coordinate, including for
  macro boxes. Put \(a=1\) ordinarily, \(a=1+R/2\) in the macro, and
  \(w=(t/(t+a))^{1/3},\ x=1/R\). Then
  \(t=a w^3/(1-w^3)\). Since the log Jacobian is triangular in
  \((w,x)\), the tilted weight is exactly
  \[
  \frac{3v^{4/3}}{1-w^3}\,dw
  \quad\hbox{or}\quad
  \frac{3v^{4/3}}{1-w^3}\,dw\,\frac{dx}{x}.
  \]
  The alternate chart keeps only constant-floor boxes whose entire
  interval has \(v\ge .001\). On its \(0.0005\)-by-\(0.001\) grid
  the minimum is \(100923698862879/10^{14}\) in row 77
  (\([.385,.390]\)); 150,058 ordinary and 90,839,961 macro state/cell
  incidences survived.
* `strict-100.csv` additionally requires a \(10^{-4}\) clearance on
  \(ut\le.199\), both macro \(R\) inequalities, and from **both**
  integer boundaries of \(1+R+ut-.01\). Even with that clearance the
  minimum is \(100904002805952/10^{14}=1.00904002805952\) (row 93,
  \([.465,.470]\)); the 150,045 ordinary and 90,818,947 macro state/cell
  incidences are genuinely interior in the parameters where bins change.
  This run and the primary coarse run were also run with undefined-behavior
  checking; no violation was reported.

All computations use integer scales \(10^7\) for an interval endpoint,
\(10^{14}\) for an integral. Every positive cube-root lower bound
\(k/10^7\) is found by integer Newton iteration and verified by *both*
exact 128-bit cube-product comparisons around the true quotient. The
largest numerator in summing weights fits signed 128 bits (under
\(10^{32}\)); row sums fit signed 64 bits. At every destination interval
both endpoints **and all interior knots** are checked, with directed
rounding; the input potential denominator is always rounded up. The
eight potential slopes in order are
\[
1527/12500,\ 1601/12500,\ 7283/62500,\ -8393/62500,\
-5108/15625,\ -12597/31250,\ -6531/15625,\ -2537/6250 .
\]
They have only one change of sign. Destination clamping to \([0,1/2]\)
is safe: ordinarily \(0<v\le1/2,\,1+ut\le 1+t\); macros have \(v\le1/4\)
and \(1+R+ut\le 2(1+R/2+t)\).

The signed surplus does not rely on a point with vanishing retention or
an unbounded step: in the second chart \(w\ge1/2000,\ v\ge1/1000\), so
\(B'/B=(w^3v)^{-1}\le8\cdot 10^{12}\). In fact
\((1009/1000)^{4000}>8\cdot10^{12}\) by exact integer comparison,
so even the strictly interior alternate-chart rows are still supercritical at
\(b=1/3+1/4000\), before endpoint and game transfers.

The two extra-pivot slope inequalities in §4 independently pass on the
whole \(0\le A_{\rm old}/s\le199/1000\): the small-row expression has
intercept \(163/25100\) and slope \(69/6275>0\); the big-row minimum
at the upper endpoint is \(767/134000\). Both exceed \(1/200\). The
shared macro has at least the same slack and the ordinary minimum is
\(152301/502000\). The role-window cutoffs also pass the direct
fractional endpoint comparisons in `validate.py`. This is an audit of
the **kernel sign, compactness and stated numerical slopes**, not an
independent proof of the physical schedule.

Reproduction:

```bash
g++ -O3 -std=c++20 independent.cpp -o independent
./independent > independent-100.csv
./independent 1000 200 1 > trimmed-100.csv
g++ -O3 -std=c++20 second_chart.cpp -o second_chart
./second_chart > alternate-100.csv
./second_chart 2000 1000 1000 > strict-100.csv
python3 -B validate.py
```

As a separate after-the-fact check, the untouched submitted program
prints \(1007679383749/10^{12}\) on row 94, as claimed. Neither its
rounded masses nor its eigenvalue is used in the independent proofs.
