# Why a clipped growing pure window plus a bounded suffix misses 5/8

A uniform window with \(d=\eta H\) and \(u_i\in[\epsilon,1/2]\)
controls a genuine positive fraction of the \(\log\log N\) depth.
It does **not** yet have enough central targets to prove a lower
\(N/\log^{5/8}N\), even if P somehow captured every target and one
appended a bounded number of unrestricted terminal primes.

Set \(L=\log N,\ H=\log L,\ \lambda=\log(1/\epsilon)\) and suppose
\(\eta\lambda<1\), as needed just to keep the clipped bottom pools
uniformly large. Write \(R_i=\prod_{j\le i}u_j\). At each pure step
a prime \(p_j\) uses \(1-u_j\) of the current log budget; for the
actual prefix product \(m=\prod p_i\) one has \(\log(N/m)=LR_d\).
Floors can instead be avoided by keeping the continuous budget
\(N/m\) at intermediate prime choices. Replacing it by its floor at
each step changes the normalized relative-log endpoints by
exponentially less than the bounds below. Since \(LR_d\ge
L^{1-\eta\lambda}\), **all** bare prefix integers lie below
\(N\exp(-L^{1-\eta\lambda})\).

For a final prime to place \(mq\in(N/2,N]\), its count for a given
prefix is uniformly \((1+o(1))N/(2mLR_d)\) by PNT at
\(N/m\ge\exp(L^{1-\eta\lambda})\). Unique decreasing prime order
holds on the central shell up to immaterial boundary ties except
that a residual prime near \(N/m\) is still smaller than the last
strict pure root. Summing \(1/(mR_d)\) over the prefixes changes
variables at each parent \(X\) via \(u=1-\log_Xp\). The one-step
factor is
\[
 I_\epsilon=\int_\epsilon^{1/2}\frac{du}{u(1-u)}
    =\log((1-\epsilon)/\epsilon).
\]
Uniform PNT/partial summation on the clipped interval gives
\(\sum_{p} (p u)^{-1}=I_\epsilon+o(1)\), uniformly in all working
parents: iteration gives \((I_\epsilon+o(1))^d\), sufficient for
the log exponent. The classical effective PNT here is much
stronger if a multiplicative \(1+o(1)\) on the final product is
needed. With at most \(k\) final prime factors, \(k\) fixed, the
standard elementary almost-prime count is
\(O_k(X(1+\log\log X)^{k-1}/\log X)\) for \(X=N/m\), giving only
an extra \(L^{o(1)}\) factor on the entire target count. For an
upper bound multiple representations also cause no difficulty.

Consequently these prefixes with any bounded-rank suffix supply
at most
\[
 N\,L^{-1+\eta\log I_\epsilon+o(1)}
 \ \le\ N\,L^{-1+1/e+o(1)} .
\]
When \(\log I_\epsilon\ge0\), use \(I_\epsilon\le\lambda\),
\(\eta<1/\lambda\), and \(\sup_{\lambda>0}\log(\lambda)/\lambda=1/e\).
A negative \(\log I_\epsilon\) already gives the bound. The
best possible saving exponent from *just counting* the family is
therefore at least \(1-1/e=0.63212055\ldots>5/8\). The stronger
uniform-box conditions normally leave a still shorter horizon.
Overlap between blocks, unbounded terminal complexity, unclipped
paths and composite roots are not ruled out; this is a precise
obstruction to one particular way of gluing the proven windows.
