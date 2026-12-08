# An exactly priced growing family, and why it cannot locate the exponent

Let the rootless squarefree knapsack use primes above
\(B=\lfloor\log\log N\rfloor\). Write \(r<s\) for the two smallest
eligible primes and \(T=rs\). Score **every** vertex having a prime
\(p>N/T\); all other vertices are still legal on the full board.
This is the largest simple cutoff guaranteeing that each satellite
cofactor is just 1 or a prime. For either starter the actual minimax
down-mass on this growing target family is
\[
 \left(\frac12+\frac{\log2}{4}+o(1)\right)\frac N{\log N}.
\]
There are \((1+\log2+o(1))N/\log N\) targets. The result is a
solvable partial objective at growing \(B\), not a candidate for the
whole-board order: its logarithmic saving exponent is 1.

Indeed \(T\sim B^2\) by PNT. Put \(C=\{q\text{ prime}: B<q<T\}\).
For large \(N\), \(N/T>T\) and
\(\prod_{q\in C}q\le\exp(O(T))<N\). Every scored vertex is \(p\)
or \(pq\), \(q\in C,\ pq\le N\), with unique \(p>N/T\). P can
vaccinate any subset of \(C\) at once without touching an outer
fiber. After this shared core is assigned the satellite game
separates, exactly as in `satellite-exact.md`.

Write \(\Phi(A)\) for the sum of rooted star means for down-prime
set \(A\subseteq C\). Donating **all** of \(C\) to P without using a
turn dominates the real P-start game. Actually spending P's first
turn to vaccinate it gives the reverse bound at the other starter.
Both are within \(O(|C|+1)\) of \(\Phi(C)\), by the temperature
bound \((|C|+3)/4\) (or by the exact draft). For S-start, she may
kill \(r\) and then generously donate the rest to P for an upper
bound. Conversely it suffices to compare all starts on minimal
primes: after a prime \(q\in C\), P can vaccinate \(C\setminus\{q\}\);
after an outside prime P can vaccinate the whole core and lose at
most the one exceptional fiber of weight \(|C|+1\). The drop
\(\Phi(C)-\Phi(C\setminus\{q\})\) is largest at \(r\): the first
prime occurs in a superset of all later primes' stars, and also
collects the larger \(1/2\) first-leaf marginal. Thus S-start equals
\(\Phi(C\setminus\{r\})+O(|C|+1)\).

Let \(P(x)=\pi(N/x)-\pi(N/T)\). The star formula gives
\[
 \Phi(C)=\tfrac12P(1)+\tfrac14\left(\sum_{q\in C}P(q)+P(r)\right).
\]
For the target cardinality replace the first coefficient by 1,
the sum coefficient by 1, and omit \(P(r)\). PNT uniformly for
\(q\le T\) and the reciprocal-prime estimate give
\(\sum_{q\in C}1/q=\log\log T-\log\log B+o(1)=\log2+o(1)\).
The total lower-end correction \(|C|\pi(N/T)\) is
\(O(N/(\log T\log N))\); \(P(r)=O(N/(B\log N))\), as is the
change from deleting \(r\). This proves both stated constants.
No shrinking-interval PNT or strict generic-profile separation
is needed.

**Finite certificates.** At any cutoff with affordable core
product, the same strict-marginal tests as `satellite-exact.md`
can force exact opening vaccination and then the *integer*
sorted draft. `satellite_rough.py` checks those tests, not a
numerical fit. `quotient_primes.cpp` sieves prime counts
\(\pi(\lfloor N/q\rfloor)\) using the usual descending quotient
recursion: at prime \(p\) subtract from each argument \(v\ge p^2\)
the previous count at \(\lfloor v/p\rfloor\) minus the count below
\(p\). The only domains needed are \(1,\ldots,\lfloor\sqrt N\rfloor\)
and \(\lfloor N/i\rfloor\) for \(i\) in that range. The coarse
certificate does not apply across every small-\(N\) roughness
step: if the core product increases past \(N\), do not force
an unaffordable batch.

| \(N\) | \(B,T\) | scored vertices | exact P-first | exact S-first |
|---:|---:|---:|---:|---:|
| \(10^5\) | 2,15 | 14,048 | 6,372 | 5,367 |
| \(10^6\) | 2,15 | 114,885 | 52,188 | 44,013 |
| \(10^7\) | 2,15 | 970,942 | 441,625 | 372,816 |
| \(10^8\) | 2,15 | 8,406,679 | 3,827,078 | 3,233,104 |
| \(10^{11}\) | 3,35 | 6,077,136,218 | 2,700,401,178 | 2,453,687,865 |
| \(10^{12}\) | 3,35 | 55,402,098,650 | 24,633,913,624 | 22,389,944,741 |
| \(10^{13}\) | 3,35 | 509,057,624,437 | 226,467,576,354 | 205,889,299,521 |

The nominal \(Y=12\) result at \(10^7\) has a different target set
and is reported separately. At \(B=3,T=35\) all nine core primes
have product 33,426,748,355, so \(10^9\) and \(10^{10}\) are not
validated by the same batch certificate.

All 165 exact \(\pi(\lfloor N/q\rfloor)\) inputs in
`satellite-prime-counts.csv` also agreed with the separately
packaged `primecount` program.
