# Nonnested backward covers beat the sharp laminar-price certificate

**True minimax, both starters.**
\[
       \min(L(n),L_S(n))\gg n/(\log n)^{24/35}.
\]
The gain \(11/35=0.3142857\ldots\) exceeds the
[uniform laminar certificate's limiting gain](round-01-renewal.md),
not merely a previously chosen set of its constants. The old entropy
barrier is correct; here the collections are **not partitions**. We
do not have a matching Shortener bound or an exact game exponent.

## 1. The weighted chain and its new geometry

Keep the sorted small-prime chain and large \(q\), shell, thin bin
labels \(s_i=\log A(p_i)\), \(s_k=\log q\), and
\(x=n/\prod\alpha\) at an open suffix, as in the preceding proof.
Set \(w_0=1,\ w_1=1/2\), let \(R_j=(\sum_{i<j}s_i)/s_j\),
\(z_j=(\sum_{i\le j}w_{i-1}s_i)/(w_j s_j)\), and
\(u_j=(1+R_j)/z_j\). Start with \(z_1=2,\ u_1=1/2\). Set
\[
 K=13/8,\quad T=6/5,\quad t=z_js_j/s_{j+1}\in[a,T],\qquad
 v(t,u)=\frac12-\frac{K t}{4(1+t u)}.
\]
The next small-prime step is admitted only in this interval for \(t\),
and multiplies \(w\) by \(v\). With \(u=u_j\),
\[
    R_{j+1}=tu,\qquad z_{j+1}=\frac{1+t}{v},\qquad
    u_{j+1}=\frac{v(1+tu)}{1+t}.                               \tag{1}
\]
The identities follow from the definitions; \(v\ge1/80>0\). Since \(w\)
at least halves on every step in the sense \(w_j\le w_{j-1}/2\), the
most recent term in \(z_j\) is at least 2 and the rest at least
\(4R_j\). Therefore \(0<u_j\le1/2,\ R_j\le T/2=3/5\), and \(z_j\le176\).
The step always increases \(s\) by at least \(2/T>1\). It need not
increase it by a factor above 2.

For original and expanded completions at rank \(h\),
\[
    \log x=(1+R_h)s_h+O(1+k\eta).
 \tag{2}
\]
At the root \(R_k=o(1)\), by the \(n^{o(1)}\) small-product cutoff.
So the largest remaining prime is above \(x^{.62}\) and the product of
all the others below \(x^{.38}\), uniformly. This child window is still
jointly disjoint from all lower bins. At the root take \(w_k=.49w_{k-1}\):
the relative top-step debt tends uniformly to zero.

## 2. Backward containment without nesting

Use two distinct small tag primes \(\ell_0,\ell_1\) absent from an
initial Shortener move (2 and 3 if Prolonger starts). Two can be found
below \(2\log n\) eventually: the primorial there divided by the largest
prime there still exceeds \(n\). The root opener is
\((\ell_0\ell_1)^k\), incomparable with that initial move. For bin support
of size \(0<s<k\) use one of the two tag vectors
\[
    (k-s-1+c,\ k-s-c),\qquad c\in\{0,1\}.
\]
Skinny proper suffix openers take \(c=0\); exact leaves have **no tag**.
Tags at strict subset supports dominate tags at strict supersets
coordinatewise and exceed them somewhere. Tags of two colors at equal
support are incomparable. Reserve \(\sigma=k\log(\ell_0\ell_1)\) for
all carriers. Discard a fine bin with fewer than \((\log n)^2\) primes,
at total reciprocal cost \(O((\log n)^2/(\eta Y))=o(1)\); no packet
template is needed.

At fixed suffix \(\alpha\), fixed product \(f\) including that suffix,
and minimum pivot bin \(A\), write \(a_+=\log((1+\eta)A)\). Put
\[
    W=\left\lfloor\frac{\log(n/f)-\sigma}{a_+}\right\rfloor,\qquad
    D=\left\lfloor\frac{\log x}{1.61\,a_+}\right\rfloor+1 .
\]
For a bin containing \(N\) primes use windows starting at
\(1+jD,\ j=0,1,\ldots\), with width \(W\), truncated at the right end
of the bin. Window \(j\) has color \(j\bmod 2\). Process each
positive window as its own cell in the priority queue, retaining
its viable pivot values. Every proposed carrier fits by its width.
Equation (2) gives \(s_h\ge(1-o(1))\log x/1.6\); a supporting
expanded target also has both the omitted \(p_h\) and the pivot \(p_i\)
outside \(f\), so the real width before flooring is at least
\(s_h/a_++1-o(1)\). The strict \(1.61\) margin, with \(s_h/a_+\)
bounded away from 1, gives \(W\ge D\). Also \(W<2D\) since
\(f\ge\prod\alpha\) and \(1.61<2\). Equal-color windows do not overlap.

The following three cases replace all laminarity assumptions.

1. For a possible future proposal *at this node* with a strict
   superset of the attacking bin support and the same pivot, its fixed
   product contains \(f\). Its width is therefore no larger, while
   \(D\) is **the same** (it depends on the node and bin, not on \(f\)).
   Its entire window fits in the old window at the same start.
2. At a strict descendant with the same pivot, its fixed product also
   contains the new high child \(p_h\). The real width has fallen by
   at least \(\log p_h/a_+\ge D-1\); hence its integer width is at most
   \(W-D+1\). *Every* contiguous interval of that width fits in
   some old window, by using the last old start at or before its first
   member. This also works at bin boundaries. If instead the future
   pivot becomes smaller (at this node or a strict descendant), the
   old pivot is a singleton fixed prime, so pointwise window coverage
   suffices. A skinny opener similarly needs only pointwise coverage.
3. A future carrier of equal support at this node is itself in an
   unprocessed window. A first divergent child at two different nodes
   remains impossible for a common threat by the high-window separation.

In particular, given a relevant prephase reply omitting the high child,
examine the old windows jointly containing **all** its attacking
pivot values. If any such positive window is unprocessed, record one
skinny prohibition as before; its priority is at most the one just
processed (apart from the opening-turn allowance). There is no charge
for each overlapping window. Otherwise, any future strict-support
proposal containing that attack would imply by cases 1–2 that there is
an old window containing its needed attacking primes jointly. Every
one of these was viable there by the original extension and hereditary
prohibition argument; thus that window was positive, processed, and
its old tag dominates the future tag. The reply would be illegal.
Case 3 rules out a future equal-support proposal. This explains why
processing overlapping cells in an arbitrary priority order is valid.
For attacks containing the high child use the unchanged one-child
routing and deferred-pass scheduler.

Prolonger's own proposals cannot be blocked by an earlier proper
Prolonger divisor: strict support inclusion reverses tag inequality;
at equal support and fixed values, same-color windows are disjoint and
different colors have incomparable tags. These color tags are necessary:
after exclusions, two overlapping windows can otherwise leave nested
nonempty retained subsets. The root tag handles any potentially harmful
pure-tag reply. Two-tag multiples of a proposal give the usual virtual
protection, not an extra score.

## 3. Price the cover, not its overlap count

Each skinny lower product occurs in at most two positive windows;
early replies can therefore spoil \(O(x^{.38})\) children, each of
mass \(O(x^{.38})\), for \(O(x^{.76})\) error.
For a fixed \(f,A\), replace a maximizing pivot of each window by
*every* bin member into the expanded shell, preserving all the bin-based
weights and trajectory restrictions. Each window's priority is
bounded by the same group sum divided by \(N\). There are at most
\(N/D+1\) windows. On each supporting expanded target,
\[
       \frac{1}{D}+\frac1N \le
       K\,\frac{s_i}{(1+R_h)s_h}.                               \tag{3}
\]
Indeed \(1/D<1.61a_+/\log x\); use (2), the strict slack to \(13/8\)
and \(N\ge(\log n)^2\), uniformly even at the root.

The [weighted accounting lemma](round-01-renewal.md) now gives
after-half subtraction \((K/4)\sum_{i<h}w_{i-1}s_i/
((1+R_h)s_h)\) per target: the number \(2^{h-i-1}\) of lower
projections at smallest rank \(i\) is unchanged, while (3) includes
all window multiplicities for their fixed group. Relative to
\(w_{h-1}\), the subtraction equals \(Kt/[4(1+tu)]\).
Thus (1) certifies the claimed weight. As before the opener charge is
\(O(x/Y)\), the shell error totals \(O(k(\eta n+1))\), and the summed
geometry error is \(O(n(1+\log n)/Y^{.24})\).

## 4. A finite exact dual for the remaining continuous state

Use \(y=\log(s z)\) as before. At old state \(u\), a step adds
\(d(t,u)=\log((1+t)/(t v(t,u)))\) and moves to \(u'\) in (1).
For \(b=11/35,\ \phi(u)=1+7u/50\), the step operator has
\[
 \frac1{\phi(u)}\int_a^{6/5}t^{b-1}
       \frac{v(t,u)^{1+b}}{(1+t)^b}\phi(u')\,dt
 \ \ge\ \frac{482390727}{482099200}>1
 \quad (0\le u\le1/2).                                         \tag{4}
\]
Here \(a=(1/2048)^{35/11}\). A reproducible rational proof:
partition \(u\) in 64 intervals of width \(1/128\), and \(t^b\) in
intervals of width \(1/2048\), retaining right endpoints \(j=2,\ldots,2168\).
The integrand in \(t^b\), after factoring \(1/b\), is
\(v(v/(1+t))^b\phi(u')\). Its numerator increases with \(u\) and
decreases with \(t\): for the last factor use
\(u'=[1/2+(u/2-13/32)t]/(1+t)\).
Use the left state endpoint for that numerator and the right endpoint
for the denominator \(\phi\). Round \(t=(j/2048)^{35/11}\) upwards
to a multiple of \(10^{-5}\), and the positive power
\((v/(1+t))^{11/35}\) downwards at the same precision. Round each
positive summand down once more at that precision. Exact integer
power comparisons in `check_overlap.py` give (4), not a sampled
floating-point estimate.

For a rigorous separation, that same script bounds the old limiting
laminar integral at \(11/35\) **above** by
\(1372301794003/1408000000000<1\). Use \(1/\log2>36/25\), replace
the constant by \(36/25\) to increase its integrand, then integrate
in \(t^b\) with 256 left endpoints rounding \(t\) down and the
remaining fractional power up.

The arithmetic extraction is the preceding proof with \(\phi\)
inserted: below the final boundary strip, uniform Mertens and partial
summation approximate the tilted one-step reciprocal sum by the kernel,
uniformly in \(u\) and \(y\) (all functions have uniformly bounded
variation on compact \(t,u\) ranges and \(v\ge1/80\)).
Undo the tilt by backward induction with lower bound proportional to
\(\phi(u)e^{b(U-y)}\); \(\phi\) stays bounded above and below. The
strict margin in (4) allows a slightly larger \(b'\), since \(d\)
is bounded on the compact integration range. Choose small fixed
endpoint losses with \((1-2\delta)b'>11/35\), pigeonhole a single
small-prime count, and append \(q\) by the dyadic PNT. This gives
the displayed true-game theorem. No finite proof of an optimal
\(\phi\), no value of the full continuum game, and no improvement
of the half-draft in this construction are claimed.
