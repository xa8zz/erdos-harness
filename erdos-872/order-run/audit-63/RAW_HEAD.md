# The full canonical head law: an elementary density bound

The lower-bound arguments need the raw measure of all finite heads, its
small-residual and large-rank tails, and in the strict comparison a *density*
bound, not just a CDF bound. Here is a direct proof of all four. It avoids
the discrete Schinzel–Szekeres count, a Buchstab limit, and differentiation
of a convolution. It does not identify the discrete quotient distribution.

Write the head in **increasing** order \(0<x_1<\cdots<x_r\) and let
\(u=1-\sum_i x_i>0\). Read it from largest to smallest. At the first
atom exceeding the residual *after* spending that atom, stop. Thus the
last atom read is \(x_1>u\); the earlier ones obey
\(x_i\le u+\sum_{j<i}x_j\). Disregard zero-volume ties. The raw
law on the disjoint union of these ordered regions is
\(\rho=\prod_i dx_i/x_i\), with no factorial.

## 1. Stopped Markov chain

Set \(R_i=u+\sum_{j\le i}x_j\), \(s_i=R_{i-1}/x_i\). Then
\[
 0<s_1<1,\qquad 1\le s_{i+1}\le1+s_i,\qquad
 x_i=\frac{R_i}{1+s_i},\qquad R_{i-1}=R_i\frac{s_i}{1+s_i}.
\]
Conversely these formulas starting at \(R_r=1\) give the original head:
the upper bound on \(s_{i+1}\) is exactly the order constraint. Taking
the triangular Jacobian in descending \(i\) gives
\[
 d\rho=\prod_{i=1}^r\frac{ds_i}{1+s_i},\qquad
 u=\prod_{i=1}^r\frac{s_i}{1+s_i}.
\]
Pick \(s_1\) uniformly on \((0,1)\). At state \(s\), stop with probability
\(1/(1+s)\); continue with subprobability density \(dt/(1+s)\) on
\([1,1+s]\). The path density including its final stop is exactly the
one displayed. Since \(s_i\le i\), survival through step \(j\) has
probability at most \(\prod_{i=1}^j i/(1+i)=1/(1+j)\).
Thus \(\rho\) is a probability on **finite** heads.

In fact the continuation operator \(T\) satisfies, for \(f(s)=1+s\),
\[
 \frac{Tf(s)}{f(s)}
  =\frac{2s+s^2/2}{(1+s)^2}\le\frac23
\]
by \((s-2)^2\ge0\). Hence \(\Pr(r>j)\le\mathbb E f(s_1)(2/3)^j\),
giving a rank exponential moment.

## 2. The residual density is at most 10

For rank one, \(u=s_1/(1+s_1)\) gives the density
\(1/(1-u)\le2\). For rank \(r\ge2\) fix \(s_2,\ldots,s_r\) and put
\[
 t=s_2,\qquad V_j=\prod_{i=2}^j s_i/(1+s_i),\qquad V_1=1 .
\]
Change \(s_1\) to \(u=V_r s_1/(1+s_1)\). The density contribution
in \(du\) is integrated against
\[
   (1+s_1)\prod_{i=2}^r\frac{ds_i}{s_i}
    \ \le\ 2\prod_{i=2}^r\frac{ds_i}{s_i}
\]
and requires \(V_r\ge2u\), \(1\le t\le2\), and
\(t-1\le s_1=u/(V_r-u)\le2u/V_r\).

Now write \(s_2(t)=t,\ s_{i+1}(t)=1+w_i s_i(t)\) for \(i\ge2\),
\(0\le w_i\le1\). The triangular Jacobian gives
\[
 \prod_{i=2}^r ds_i/s_i=dt\,dw_2\cdots dw_{r-1}/s_r(t).
\]
For fixed \(w\), all \(s_i(t)\) are nondecreasing, and
\[
 1\le \frac{V_r(t)}{V_r(1)}\le t .
\]
For the upper bound multiply
\(s_{i+1}(t)/s_{i+1}(1)\le (1+s_i(t))/(1+s_i(1))\)
for \(2\le i<r\), and retain the final factor
\((1+s_r(1))/(1+s_r(t))\le1\). Consequently \(V_r(1)\ge u\)
on the support, and the available \(t\)-interval has length at
most \(2u/V_r(1)\).

Use a single infinite sequence of independent uniform \(w_i\)'s to
represent the different rank integrals (the empty product for rank 2).
Tonelli bounds their total density by
\[
 4u\,\mathbb E\sum_{\substack{r\ge2\\ V_r(1)\ge u}}
                    \frac{1}{s_r(1)V_r(1)}\le 8.
\]
Indeed these \(r\)'s form an initial segment and, evaluating at \(t=1\),
\[
 \frac{1}{s_r V_r}
 \le 2\left(\frac1{V_r}-\frac1{V_{r-1}}\right)
 =\frac{2}{(1+s_r)V_r}
\]
because \(s_r\ge1\). The sum is at most \(2/u\), path by path.
This proves the asserted bound on a version of the density.

## 3. Uses and scope

For \(0\le c<1\), \(d\nu_c=u^{-c}d\rho\) has finite total mass and
\(\nu_c\{u<z\}\le10z^{1-c}/(1-c)\). It has a positive exponential
moment of \(-\log u\) by increasing \(c\) slightly. It has a positive
rank exponential moment by Hölder, taking \(p>1\) with \(pc<1\)
on the \(u^{-c}\) factor and using §1 for the conjugate exponent.
These are exactly the raw regularity inputs in
[the renewal proof](RENEWAL.md) and [the strict proof](STRICT_ANALYSIS.md).
The density bound also applies to the small-atom continuation of a
partially read head: at budget \(w\) drop the ceiling on its new
largest atom for an upper bound, then rescale the density by \(1/w\).
This does not assert bounded conditional density after arbitrary
selection by Shortener. No part of this argument is a Lean theorem.
