# A scalar renewal lower certificate for the actual divisibility game

**True minimax theorem, both starters.** Let \(b_*>0\) be the unique solution of
\[
 \int_0^1 t^{b_*-1}
 \frac{(1/2-t/(4\log 2))^{1+b_*}}{(1+t)^{b_*}}\,dt=1 .
 \tag{1}
\]
For every \(b<b_*\),
\[
       \min(L(n),L_S(n))\gg_b n/(\log n)^{1-b}.
\]
In particular \(b=4/13\) works, giving exponent **\(9/13=0.69230769\ldots\)**.
The numerical root of (1) is about 0.308482. This is an exact pressure
for the certificate below, **not** a matching upper bound or the true
critical exponent of the game.

Start with the [rank-free construction](round-01-rank-free.md). Two
changes matter: use the budget left after the actual fixed primes of
each projection, and carry the debt of prior blocker prices as a state
instead of charging every target the worst gap at every rank.

## 1. Batched projections with a sharp average price

Let \(H=\log\log n\); take the small primes between
\(Y=\exp((\log n)^\delta)\) and \(Z=\exp((\log n)^{1-\delta})\), with
fixed \(\delta>0\) to be chosen. Retain the same fine bins of ratio
\(1+\eta,\ \eta=(\log n)^{-10}\), writing \(s_i=\log A(p_i)\) for
the bin endpoint log. Let \(s_k=\log q\) for the last, large prime.
Targets again have a fixed number \(r=k-1=O(H)\) of increasing small
primes followed by \(q>n^{2/3}\), and original product in \((n/2,n]\).
Additional selection and weights below depend only on the small-prime
bin labels. They are unchanged by same-bin replacement in the expanded
shell \(F^+\).

Suppose consecutive occupied small-prime endpoint logs grow by at least
\(G>2\), fixed. At any positive suffix node with residual budget
\(x=n/\prod\alpha\), the next prime is at least \(x^{1-1/G-o(1)}\)
and the product of all lower primes at most \(x^{1/G+o(1)}\), uniformly,
by the geometric sum and shell argument of the rank-free proof. At the
root the small product is \(n^{o(1)}\). Fix \(c\) strictly between
\(1/G\) and \(1/2\). Thus the high child bins are disjoint from all
lower bins, and the combined early-spoilage error in a node is
\(O(x^{2c})\). Any prospective attacking divisor containing a child
can still affect just that child.

For a prephase cell with pivot bin endpoint \(A\), let \(f\) be the
product of *all* nonpivot fixed primes including the suffix. Reserve
\(\sigma=k\log\ell\) for the tag, with \(\ell\) chosen as in the
rank-free proof for each starting player. Define
\[
    L=\frac{\log(n/f)-\sigma}{\log((1+\eta)A)},\qquad C=L-1.
 \tag{2}
\]
Any batch of size at most \(L\) fits as an actual carrier. For an
expanded completion supporting this cell with pivot rank \(i\) and
omitted next rank \(h\), both \(p_i,p_h\) are outside \(f\). Hence
\[
      C\ge s_h/s_i-o(1) .                                      \tag{3}
\]
The tag error is \(O(H^2/\log Y)\); bounded overshell and endpoint
errors are \(O(\eta/\log Y+\eta\log n/(\log Y)^2)\), uniformly.
At the root use \(s_h=\log q\), *not* \(\log n\), in (3).
In particular \(C>2\) eventually (also at the root).

We need nested blocks under all relevant reductions of (2), but only
their **mean inverse size**. Fix an integer \(M\ge2\) and put
\[
  K_M=\left(\sum_{a=M+1}^{2M}1/a\right)^{-1},\qquad
  p_m=\frac{K_M}{m+1}\quad(M\le m<2M).
\]
Make a template of packets of lengths \(m\,2^D\), with
\(2^D\ge\log n\) the least such power of two. Use exactly
\(J/[m(m+1)]\) packets of type \(m\), for a fixed common multiple
\(J\) of all the \(m(m+1)\). Thus fraction \(p_m\) of the packet
*members*, not of the packets, have type \(m\). Trim every fine bin
to a multiple of the template length and repeat the template. This
discards at most \(O_M(\log n)\) primes per bin; total reciprocal
loss \(O_M(\log n/(\eta Y))=o(1)\).

Within each packet, recursively bisect integer intervals into floor-
and ceiling-halves. For capacity \(C\), cut at the common depth of
that packet type giving the largest real average size
\(B_m=m\,2^j\le C\) (negative \(j\) allowed). The top is larger
than \(C\); \(B_m>C/2>1\), and every actual block has size
\(\lfloor B_m\rfloor\) or \(\lceil B_m\rceil\), at most \(L\).
All blocks are nonempty. The number of blocks per bin member is
exactly \(\sum_m p_m/B_m\). It is at most \(K_M/C\): the normalized
quantity \(C\sum_m p_m/B_m\) is invariant under doubling \(C\).
Scale \(C\) to \(u\in[M,2M)\) and put \(j=\lfloor u\rfloor\).
Then that quantity equals
\[
 u K_M\left(\sum_{m=M}^j\frac1{m(m+1)}
       +2\sum_{m=j+1}^{2M-1}\frac1{m(m+1)}\right)
      =K_M\frac{u}{j+1}\le K_M .
\]
These partitions are nested where needed: if a later possible carrier
contains the attack and repeats its pivot bin, its fixed product is a
multiple of the attack's ancestral fixed product. Its capacity has
therefore only decreased, so its block lies inside the ancestral one.
A later smaller pivot instead leaves the old pivot fixed. Thus all the
rank-free legality, virgin-child routing, single prohibition, and
closed-cell immunity arguments go through without any new reply. Use
the same immediate local continuation through virtual claims.

For fixed \(M\), any \(K>K_M\) gives, by (3),
\[
       \#\{\text{blocks for } f,A\}/\#\{\text{bin members}\}
                   \ \le\ K s_i/s_h                              \tag{4}
\]
on every supporting expanded target, uniformly for large \(n\).
In particular \(M=128\) gives \(K_M=1.446763717\ldots<29/20\);
as \(M\to\infty,\ K_M\to1/\log2\).

## 2. The targetwise accounting lemma

Write \(w_0=1,\ w_1=1/2\). For each admissible target let \(w_j\) be
nonnegative and depend only on its first \(j\) bin labels (and the
singleton \(q\) at the last step). Suppose
\[
        w_h \le \tfrac12 w_{h-1}
            -\tfrac K4\sum_{i<h} w_{i-1}s_i/s_h.                 \tag{5}
\]
Then the actual game guarantees
\[
                    \sum_{t\in F}w_k(t)-o(n/\log n).
 \tag{6}
\]
There is **no** clipping of a negative right-hand side in (5).

Indeed use the rank-free induction with main value
\(\sum_{t\in F_\alpha}w_h(t)\) and inherited price
\(\sum_{t\in F_\alpha,\ e\subseteq t}2^{-(h-i+1)}w_{i-1}(t)\)
for a prohibition whose smallest residual rank in \(t\) is \(i\).
At \(i=h\) this pays exactly half the lost child's main value; at
\(i<h\) the price splits targetwise over children and halves. New
prephase projections have the same priority with \(2^{-(h-i)}\)
before the draft. In each block, take its maximizing skinny and
replace its pivot by **every member of the entire fine bin**, not just
by other members of its block. The injective images in \(F^+_\alpha\)
keep the bin labels, weights and ranks. For each fixed \(f,A\) this
gives the same upper bound for each block priority: the full expanded
weighted sum for this group divided by the number of bin members.
Summing the blocks introduces exactly the ratio (4). An expanded
target has \(2^{h-i-1}\) projections with minimum rank \(i\) among the
lower ranks; each corresponds to just one such group. After the
half-draft the total surcharge per expanded target is therefore at most
\[
 \sum_{i<h}\tfrac12\,2^{h-i-1}\,2^{-(h-i)}w_{i-1}K s_i/s_h,
\]
which is precisely the subtraction in (5). Priorities are nonnegative
and computable before play. The draft uses positive parts of child
guarantees, not a signed target value.

As \(0\le w_j\le2^{-j}\) and ratios are bounded, shell error is
\(O(k(\eta n+1))\) after summing sorted suffixes. An extra opener
prohibition costs \(O(x/Y)\); \(O(x^c)\) prephase cells can spoil at
most \(O(x^c)\) mass each. Summing over distinct nonleaf suffix products
as before gives \(O(n(1+\log n)/Y^{1-2c})=o(n/\log n)\). This proves
(6) for either starter.

## 3. Exact reduction of the certificate to one renewal integral

With positive weight after the \(j\)-th small prime, keep the normalized
debt
\[
       z_j=\frac{\sum_{i\le j} w_{i-1}s_i}{w_j s_j},\qquad z_1=2 .
\]
For the next small prime put \(t=z_j s_j/s_{j+1}\). Choose only
\(a\le t\le T\), with fixed \(0<a<T<1\) and \(K T<2\).
Then equality in (5) has the simple update
\[
    v(t)=1/2-Kt/4,\qquad w_{j+1}=w_jv(t),\qquad z_{j+1}=(1+t)/v(t).
\]
These states stay in a compact interval \([2,(1+T)/v(T)]\) and enforce
the uniform ratio \(s_{j+1}/s_j\ge2/T=G>2\). At the root
\(z_r s_r/\log q=o(1)\), so \(w_k=.49w_r\) satisfies (5) for large
\(n\). A merely absolute bound on old debt without division by
\(w_r\) would not suffice here.

In the coordinate \(y=\log(s_j z_j)\), a step of type \(t\) adds
\[
        d(t)=\log\frac{1+t}{t v(t)} .
\]
Both its amplitude \(v(t)\) and displacement \(d(t)\) are independent
of the old state. Limiting reciprocal prime measure for the next label
is \(d\log s_{j+1}=|dt|/t\). In particular the single-step mass with
distance discount \(b\) is
\[
 I_{K,a,T}(b)=\int_a^T v(t)e^{-b d(t)}\frac{dt}{t}
             =\int_a^T t^{b-1}\frac{v(t)^{1+b}}{(1+t)^b}\,dt.  \tag{7}
\]

Here is a direct arithmetic extraction from \(I_{K,a,T}(b)>1\);
no limit interchange in a minimax game is claimed. Put
\(U=(1-\delta)H\). Permit only chains with effective coordinate \(y\le U\).
Write \(d_{\max}=\max_{[a,T]}d\). If \(y\le U-d_{\max}\), all nominal
transitions lie within the small-prime range, because
\(\log s_{j+1}=y-\log t>\log s_j\) and
\(\log s_{j+1}=y+d(t)-\log z_{j+1}<U\). Uniform Mertens at all cutoffs
above \(Y\), bin displacement and template trimming give \(o(1)\)
discrepancy from Lebesgue measure in \(\log\log A\) on every subinterval.
The translated function \(v(t)e^{-bd(t)}1_{[a,T]}(t)\),
\(t=\exp(y-\log s_{j+1})\), has uniformly bounded variation.
Partial summation shows that the actual one-step reciprocal sum,
including its distance discount, is \(I_{K,a,T}(b)+o(1)>1\) uniformly.

Let the continuation mass include the empty path of weight 1, other
weights being products of \(v(t)/p_{\rm next}\). It is at least
\(\exp(b(U-y-d_{\max}))\): this is immediate in the final boundary
strip, and below the strip follows by summing the same bound at children
and using the preceding one-step inequality. This induction terminates
since \(d\) has a strictly positive minimum. Start the first prime in
\([\delta H,\delta H+1]\) in log-log coordinates, of constant reciprocal
mass with \(w_1=1/2\). We have found weighted small-prime mass
\(\gg\exp(b(1-2\delta)H)\). Each sorted chain has a unique trajectory;
there is no multiplicity of paths for a fixed tuple. Choose one length
\(r\) by pigeonhole among \(O(H)\) possibilities. For each resulting
product \(m\le Z^r=n^{o(1)}\), dyadic PNT gives
\(\gg n/(m\log n)\) eligible final primes. Applying (6) loses only
the subexponential factor \(O(H)\) and a constant top-prime weight.

**Pressure and strict margins.** In the continuum certificate, for
fixed compact \([a,T]\), the same induction gives the lower growth
rate at every \(b\) with (7) greater than one. If (7) is below one,
the distance-discounted sum over all chain lengths is a convergent
geometric series; mass through distance \(U\) is \(O(e^{bU})\).
Thus the unique root, when positive, is its exact pressure. For (1)
the integral is continuous and strictly decreasing for \(b>0\),
with limits \(+\infty\) and 0, since \(d(t)>0\). Given any \(b<b_*\),
take \(b<b'<b_*\), then \(K>1/\log2\) sufficiently close to this
limit and \(a>0,T<1\) sufficiently close to 0 and 1 to keep
\(I_{K,a,T}(b')>1\). Pick \(M\) with \(K>K_M\), then
\(\delta>0\) with \(b'(1-2\delta)>b\); this absorbs the pigeonhole
loss. The increasing \(M\) and \(n\) cutoffs do not need to be exchanged:
all construction parameters are fixed before \(n\to\infty\).

## 4. Pure-integer witness for \(b=4/13\)

Take \(K=29/20,\ T=49/50,\ M=128\). Set \(B=4096,\ S=10^5\).
In (7) change variables \(u=t^{4/13}\), so the integrand times
\(4/13\) is \(v(t)(v(t)/(1+t))^{4/13}\), decreasing. Use right
endpoints \(u=j/B,\ 2\le j\le4070\), omitting everything else; this
is a compact interval with positive lower endpoint. For each \(j\),
let \(z\) be the least integer with \(z^4 B^{13}\ge j^{13}S^4\).
Put \(A=40S-29z,\ D=80(S+z)\), and let \(w\) be greatest with
\(w^{13}D^4\le S^{13}A^4\). Then
\[
 I_{K,a,T}(4/13)\ \ge\
 \frac{13\sum_{j=2}^{4070}Aw}{4B\cdot80S^2}
   =\frac{13120901865992427}{13107200000000000}>1,
\]
for \(a=(1/B)^{13/4}\). The final endpoint obeys
\(4070^{13}50^4\le B^{13}49^4\).
`check_renewal.py` reproduces this with integer powers and comparisons.
By strict continuity some \(b'>4/13\) still passes; choose \(\delta\)
as above to obtain the stated \(9/13\) bound without an epsilon loss.

## 5. A sharp entropy obstruction for all nested block hierarchies

This is **not** an upper bound on the game. It establishes that the
constant \(1/\log 2\) in the uniform block-count comparison is optimal,
even allowing unequal or nonbinary splits.

Consider \(N\) atoms with a family of nested partitions at capacities
\(c\in[A,B]\): decreasing the capacity refines the partition, each part
has size at most \(c+1\), and write \(h(c)=\#\text{parts}/N\).
Suppose \(h(c)\le K/c\) throughout. Take \(c_i=A\rho^i,\ 0\le i\le l\)
with \(B=A\rho^l,\ \rho>1\). For a uniform random atom, the entropy
of its part at capacity \(A\) is at least \(\log(N/(A+1))\); at \(B\)
it is at most \(\log(KN/B)\). Refining a size-\(s\) part into \(d\)
children increases this entropy by at most
\((s/N)\log d\le (s/N)(d-1)\log 2\). Consequently
\[
 \log\frac{B}{K(A+1)}
 \ \le\ (\log2)\sum_{i=1}^l(c_i+1)
               [h(c_{i-1})-h(c_i)]
 \ \le\ K\log2\,[\rho+(l-1)(\rho-1)+1/A].
\]
For the last inequality telescope the \(c_i\) terms and use
\((c_{i+1}-c_i)h(c_i)\le K(\rho-1)\).
On capacity ranges with arbitrarily large multiplicative ratio \(B/A\)
and \(A\ge1\), let \(l\to\infty\) then \(\rho\downarrow1\); uniform
\(K\) must be at least \(1/\log2\).
The packet construction reaches this infimum. On a single tree with
singleton leaves and immediate splitting at the integer size threshold,
the finite identity \(\sum_{c=1}^{N-1}\#\text{parts}(c)=
\sum_{\rm internal\ nodes} s(d-1)\ge N\log N/\log2\) gives the same
entropy charge.

**Boundary.** Equation (1) describes the uniform-price construction and
its debt-chosen spacing, not the best use of these moves. A price that
varies with the capacity or the actual history, a strategy not requiring
universal nested partitions, or simultaneous children need not share
this pressure. No matching Shortener strategy is given.
