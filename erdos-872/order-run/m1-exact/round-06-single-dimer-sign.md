# Sparse two-prime roots make even the one-pivot pressure exceed two at .61

**Exact combinatorial/analytic sign, not yet a full-board exponent.**
Allow single-prime and two-prime canonical roots. At *every* exterior
support clone only its smallest atom; there is no multidimensional
batch in this calculation. At \(c=61/100\), even with **at least four
prime roots between dimers**, the all-rank path pressure *before*
the mandatory root half satisfies
\[
                 P_{\rm one,pair,gap4}(.61)
              \ \ge\ \frac{200036778615296}{10^{14}}>2 .
\]
A finer residual grid gives \(200054203230254/10^{14}>2\).
The rational Markov witness has stationary dimer frequency between
\(.02492588935165\) and \(.02492588935168\). Thus restricting to
2–3% dimers still preserves the strict asymptotic sign by typical
words. The geometric margin is small but **no depth truncation,
unpriced unknown subsets, floating sign, or multiaxis capacity**
is involved. M2's independently verified \(>2\) at .61 used
stronger multiaxis offers; that alone does not yield this result.

## Word measure and all-rank scalar resolvent

The single root has residual \(u\in(0,1/2)\), atom \(a=1-u\)
and measure \(u^{-c}\,du/(1-u)\). The two-prime root has ordered
atoms \(a\ge b=1-u-a>u\), \(a\le1/2\), and measure
\[
 u^{-c}\,\frac{du\,da}{ab},\quad
 0<u<1/3,\quad (1-u)/2<a<\min(1/2,1-2u).
\]
The endpoint equalities have zero measure. All members of each head
exceed the total lower remainder. A subset containing the whole
head is carried to the next root's own budget; a pure full root
pays its one compulsory half. Group all other subsets by their
**first omitted whole root**; a dimer permits three proper partial
head choices (empty, \(a\), or \(b\)). Every factor
\(\theta=k/(1+k)\) now uses the single-smallest-pivot capacity.

After part of a first omitted head has been selected, measure the
available capacity in units of the residual, \(t=1+1/v\).
Specifically \(v=u/(\text{sum of the omitted head atoms})\le1\).
For the finite-state Markov proposal below let \(F_s(v)\) be the
expected total *negative log coupon* of every nonempty subset of
future atoms starting at this capacity and previous state \(s\).
For the next root with atom set \(D\), for each nonempty
\(S\subseteq D\) define
\[
 k(t,S)=\left\lfloor
          \frac{t-\sum_{x\in S\setminus\{\min S\}}x}{\min S}
                    \right\rfloor,\qquad \ell(k)=\log(1+1/k).
\]
If its next state is \(s'\), the exact positive renewal is
\[
 F_s(v)=\mathbb E_s\left[
   \sum_{\varnothing\ne S\subseteq D}\ell(k(t,S))
     +\sum_{S\subseteq D}
            F_{s'}\!\left(\frac{uv}
                    {1+v\sum_{x\in D\setminus S}x}\right)\right].
\]
The first sum stops at this root. The second includes the empty
and complete head selections and stops later; this partitions all
finite nonempty future subsets by their last used root. Each
continuation argument is \(\le v/2\). The total parent cost is:

* for a prime, \(F_{s'}(u/(1-u))\);
* for a dimer, \(\ell(\lfloor1/a\rfloor)+\ell(\lfloor1/b\rfloor)\)
  plus \(F_{s'}(u/(1-u))+F_{s'}(u/a)+F_{s'}(u/b)\).

This one-dimensional monotone capacity function avoids exponentially
large digit histories. It continues through **every future rank**.
For an initial global majorant \(F_s(v)\le D_s v\), use
\(\ell(k(t,S))\le v\min S\) since \(\sum_Sx\le1\), and each
next argument is \(\le uv\). The code verifies the positive
linear majorant starting at \(D_s=4\) in all states and tightens
it by 60 descending, upward-rounded updates. This bounds every
finite iteration from zero and hence its infinite limit.

## Fixed auditable witness

`dimer_gap4_policy.txt.gz` contains nonnegative **integer row weights**.
Its uncompressed SHA-256 is
`2e07ca3b4d3fafca24c7c851b6b61d92e2405d8a8f015b21e416b0b0a6dda9dd`.
The header is `8 4 128 32 4 2`: eight last-root parameter bins, gap
counter capped at four, 128 prime output categories, and \(32\times4\)
dimer output categories; the last memory flag retains which half
of the prior coarse parameter range occurred. The replay checks
that forbidden dimer transitions have zero weight, all rows are
nonempty, and the state chain is irreducible and aperiodic. Floating
optimization in `dimer_gibbs.cpp` proposed the table but is not used
by the verifier.

The fine integration uses 4096 prime cells with endpoints
\(u_i=(i/4096)^3/2\) and uniformly spaced 1024 dimer-\(u\) cells.
Each dimer interval in \(a\) is divided into 32 equal relative
subintervals, with both boundaries moving with \(u\); endpoint
corners give valid extrema of \(a,b\) on each rectangle. The
break at \(u=1/4\) is an exact \(u\)-grid edge. Let \(m_j\) be
the directed lower mass of a fine cell, and \(M_C=\sum_{j\in C}m_j\).
The proposal first picks a coarse category \(C\) with probability
\(p_{sC}\) equal to its integer weight divided by the exact row
sum. It picks \(j\in C\) with probability \(m_j/M_C\), then uses
the true measure normalized within that cell. The true one-step
likelihood divided by the proposal likelihood is therefore
**at least** \(M_C/p_{sC}\), not an uncomputed quadrature density.
The state update depends on the prior discrete flags and the coarse
category's type/\(u\) bin, not on the dimer split beyond that.

Mass arithmetic uses integer 100th-root bounds for
\(u^{39/100}\). Prime masses lower-bound \(1/(1-u)\) at the
left endpoint. Dimer masses integrate \(u^{1-c}\) exactly up
to directed power errors, and lower-bound
\((\text{width}/u)/(ab)\) using upper atom endpoints and minimum
\(\text{width}/u=\min(1/2,(1-3u)/(2u))\). Zero-mass lower boxes
are safely dropped.

`dimer_sign.cpp` upper-bounds \(F_s\) on 12 dyadic ranges with
256 subdivisions each. A root cell uses upper atom sizes for
immediate prices, upper \(u\) and lower omitted mass for next
arguments, rounding *up* to the next residual grid point.
Below its first point use \(D_s v\). Every dependency has smaller
grid index, checked at runtime. The code also takes the better of
its two valid upper bounds. \(\log(1+1/k)\) uses the positive
series for \(2\,\mathrm{atanh}(1/(2k+1))\), rounding all terms
and the remaining geometric tail upward, or \(1/k\) for large
\(k\). All root costs and expectations are evaluated with integer
or 128-bit arithmetic from actual cell bounds.

Finally compute each state's lower mean log likelihood minus
its upper **all-rank** parent price and \(\log2\). A floating
Poisson iterate only proposes integer state biases. Exact rowwise
comparisons, with the soft state bias \(h(s')-h(s)\) added, give
minimum log surplus \(18389307648/10^{14}>0\). The log bounds
are directed rational \(\mathrm{atanh}\) series after scaling into
\([1,2]\). Under the stationary chain the bias telescopes, and
Jensen on n-digit words gives the claimed pressure using
\(e^x\ge1+x\). Initial/terminal finite coupon truncation omits
future charges and is favorable.

The same checked rows give
\[
 \sup_s\mathbb E_s[3^{\mathrm{rank}}u]<.460,\quad
 \sup_s\mathbb E_s[2^{\mathrm{rank}}\sqrt u]<.654,\quad
 \sup_s\mathbb E_s[\log(2^{\mathrm{rank}}u)
                     + \text{all parent coupon log cost}]<-2.24.
\]
The last statement concerns the **parent** grouping; by stationarity
the same *stationary mean* total log charge is obtained grouping by
the last pivot. These bounds are for the specified sparse Markov
law, not a universal arithmetic resource limit.

```
python3 dimer_gap4.py
python3 dimer_gap4.py 384
```

Both commands use stock Python and `g++`; the second changes only
the residual grid. To recreate the optional floating proposal:

```
g++ -O3 -std=c++20 dimer_gibbs.cpp -o /tmp/dimer-gibbs
M1_HIST=2 /tmp/dimer-gibbs 1024 192 12 384 8 4 .61 1 4 1 10 128 32 4 /tmp/policy.txt
```

The proof relies on the retained integer witness rather than
bit-identical transcendental calculations in that optimizer.
