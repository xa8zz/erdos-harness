# Generic overload at arbitrarily low normalized slot cost

In the two-choice counterexample of `README.md`, let every light
\(A_i\) have one donor copy and every heavy \(V_i=w+a_i\) have
\(k\) copies, \(k\ge1\) fixed. Initially \(a_i=1\). For every
\(r\)-support of exactly \(\ell\) light choices, the common cost is
\(t=r+(r-\ell)w\), donor capacity \(C=r[k(w+1)+1]\), and
numerator \(k^{r-\ell}\). In particular
\[
                       C-kt=r+k\ell w>0.
\]
Thus the slot is **cheaper than \(1/k\)** in normalized units.

Set \(m=r-\ell,\ \alpha=\log(1+1/k)\), \(w+1\sim r\alpha/\ell\)
through positive integers. For integer heavy total \(km+j\), the
remaining light total is \(p=r+(k\ell-j)(w+1)\). Write \(B(n,d)\)
for the balanced integer product from `README.md`. For *all*
integer \(j\) with \(km+j\ge m\), including large negative \(j\),
\[
          B(km+j,m)\le k^m e^{\alpha j}.
\]
The successive ratios of \(B(n,m)\) decrease; the right-hand
ratio at \(n=km\) is \((k+1)/k\). The light product is at most
\((p/\ell)^\ell\). Maximizing the resulting continuous log bound
in \(j\) places its maximum at \(j=k\ell+r/(w+1)-\ell/\alpha\),
tending to \(k\ell\). Conversely the feasible choice \(j=k\ell\)
has exactly \(k^m e^{\alpha k\ell}\) heavy product for large \(r\)
and balanced light total \(r\). Therefore
\[
 \frac{\binom r\ell k^{r-\ell}}{b_E}
      \longrightarrow
 \frac{\ell^\ell}{\ell!\,(1+1/k)^{k\ell}} .
\]
At each fixed \(k\), this grows without bound with \(\ell\):
\(e/(1+1/k)^k>1\). The perturbation argument of `README.md`
applies at **each finite** rank: use a half-unit budget increase
and sufficiently small positive independent perturbations of
\(w,a_i\) to retain all integer caps with strict slack. The band
still costs less than \(1/k\). This is not caused by expensive
near-full slots, preexisting locks, or ties of different ranks.

For example \((k,\ell,r,w)=(2,13,1000,30)\) gives \(C=63000\),
\(t=30610<C/2\), and exact joint load \(>1.18748\).
`cheap_slots.py` exhausts **all** possible heavy totals on this
and three other cheap examples. A cheap tag can be exterior to
an omitted prime root by putting it in that root's residual.
Its many comparable constituents do not themselves form an
all-pure or all-rank-one/two canonical path; those restrictions
remain separate questions.

With clamped *real* counts the same nominal family behaves
differently. The optimal equal mass \(C/r=k(w+1)+1\) permits at
least one of every coordinate. The load is the binomial point mass
\[
  \binom r\ell p^\ell(1-p)^{r-\ell},\qquad
                 p={1\over k(w+1)+1}.
\]
The unbounded counterexample is therefore genuinely driven by
integer cloning. Unconditional literal integer offers fail; this
does not rule out a different adaptive strategy.
