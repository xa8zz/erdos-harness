# Compact stationary witnesses at every profitable single-pivot pressure

**Analytic extension.** One explicit iid law certifies \(5/8\), but
the stopped-block and two-end argument is not restricted to that
law. Let \(0<c<\log(2/\log2)/\log4\) and suppose the *full* pure
single-pivot pressure \(P(c)>2\). There is a compact stationary
ergodic word law with positive tilted surplus, negative log drift
for both end-price and affine-line series, and \(u\le U<1/2\).
Consequently the same hybrid/packet analytic sewing applies. To
obtain an integer-game corollary one still needs the weighted
game ledger for the hybrid.

Let \(Z_n\) be the \(n\)-digit full single-pivot partition function
*before* the per-digit half. It is submultiplicative by truncating
crossing coupons, hence \(Z_n^{1/n}\to P\) and \(Z_n\ge P^n\).
The integer coupon of every subset ending at pivot \(i\) after
first omission \(j<i\) has negative log at most \(x_i/(1-u_j)\),
where \(x_i\le\prod_{v=j}^{i-1}u_v\). Summing over all
\(2^{i-j-1}\) choices of intermediate digits gives
\[
   \sum_{\text{this }j,i} -\log\chi \ \le\
                   \prod_{v=j}^{i-1}(2u_v).
\]
This bound remains true right up to \(u_v<1/2\); one does not
assume a uniform \(U<1/2\) at the start of this argument.

Fix small \(\epsilon>0\). Under normalized \(Z_n\)-weighted words
the terminal sum \(S=\sum_{l=1}^n\prod_{v=n-l+1}^n2u_v\)
is at most \(\epsilon n\) with probability tending to one.
Indeed the products decrease in \(l\); \(S>\epsilon n\) forces
the product at \(m=\lfloor\epsilon n/2\rfloor\) to be at least
\(\epsilon/2\). Removing all cross coupons and suffix coupons
upper-bounds the bad mass by
\[
 (2/\epsilon)^\lambda Z_{n-m}
        \left[\int_0^{1/2}(2u)^\lambda
                         u^{-c}\frac{du}{1-u}\right]^m .
\]
The bracket tends to zero as \(\lambda\to\infty\). Choose it
below \(P/4\); then divide by \(P^n\) and use the pressure limit
at \(n-m\). The bad fraction is exponentially small.

For sufficiently large but fixed \(n\), restrict those good words
further to a compact digit interval \([a,U]\subset(0,1/2)\),
preserving at least \(Z_n/2\) total weight by absolute continuity.
Draw these words iid with density proportional to their *actual*
finite partition weights. Insert after every word an independent
separator digit drawn from the normalized true digit measure on
\([1/(2n^2),1/n^2]\); enlarge the fixed compact interval to include
it. The unnormalized separator mass is \(n^{-O_c(1)}\).

In a concatenation the logarithmic charge of spans ending at the
next separator from within its own word is \(\le\epsilon n\), by
the terminal sum. All other cross-word endpoint pairs include
at least one separator *in their cost product*. For distance \(h\)
in crossed separators their per-word count is
\(O((n+1)^2)\), and their factor is at most \((2/n^2)^h\).
Summing costs \(O(1)\) per word. This also bounds spans starting
at a separator or ending there from an earlier word. These cases
are why a worst-case universal bound on \(S\) was not used.

Over each period the unnormalized path likelihood relative to
the word law is thus bounded below collectively by
\((Z_n/2)n^{-O_c(1)}\exp[-\epsilon n-O(1)]\) per period,
before compulsory halves. For \(\epsilon<\log(P/2)/3\) and large
\(n\) this gives positive surplus after all \(n+1\) halves.
Randomizing the phase of the periodic block-iid source yields a
stationary ergodic process (the period shift is a cyclic permutation
over an iid period process). Alternatively keep the phase fixed
and take integer numbers of periods in the slab argument. The
compact hybrid dyadic far replacement, finite cap and service
errors may now be taken strictly smaller than the resulting
fixed margin.

**The required drifts follow from surplus itself.** Write
\(s=-\mathbb E\log u\) and \(l=\mathbb E[-\log g]\) for the
effective, bounded-below triangular coupon process and let
\(M_0=\int_0^{1/2}du/(1-u)=\log2\). By nonnegativity of entropy
rate relative to the normalized measure \(du/[M_0(1-u)]\),
the log tilted mass per digit of this witness before halves
is at most \(\log M_0+cs-l\). Positive surplus forces
\[
        cs>\log(2/\log2)+l .
\]
Thus \(\mathbb E\log(2u/g)=\log2-s+l<0\) when \(c<1\);
\(\mathbb E\log(2\sqrt u)=\log2-s/2<0\) under the stated
\(c<\log(2/\log2)/\log4\). The first drift bounds the two price
ends, and the second makes \(\sum_j2^j\sqrt{R_{j-1}}\) finite
almost surely without requiring an iid first-moment bound.
Stationary quantiles and the residual-slab construction of
[`round-05-gibbs-sewing.md`](round-05-gibbs-sewing.md) then apply.
The range covers every \(c\) near the numerical one-pivot root
around .618; for weaker larger-\(c\) conclusions one may use a
smaller profitable \(c\) by monotonicity.
