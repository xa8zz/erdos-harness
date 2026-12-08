# Four-atom Gibbs inputs without worst-corner mass loss

**Directed sign at \(c=.602\):**
\[
   P^\star_{\le4}(301/500)\ \ge\
           \frac{200024248463124}{10^{14}}>2 .
\]
At `192 9 4096 72` the exact log surplus after the compulsory
half is \(12124231562/10^{14}\). The three row upper bounds
are `.48825084149265`, `.67932660478598`, `−2.1379978680337`
for \(3^ru,2^r\sqrt u,\log(2^ru)+\)raw parent coupon cost.
The stationary rates are 3.487427110863%..3.487427110866%
dimers, .375876776302%...375876776305% trimers, and
.030070142101%...030070142104% four-atom heads. These are
results of the integer Gibbs verifier, not a particle estimate.
Together with the independently audited unrestricted transfer
`977652c`, the sign gives a strictly smaller than `.602`
both-starter saving exponent; this new arithmetic certificate
is a separate blind-audit object from that transfer.

The independent `384 10 8192 112` refinement on the **same law**
finished with log surplus \(27563899939/10^{14}\), hence
\(P^\star_{\le4}(.602)\ge200055127799878/10^{14}\).
Its three drift bounds are `.48825084149265`, `.67932660478598`,
`−2.13815710060399`. With the identical fixed-law slope below
this gives \(c_{\rm clone,full}\le
97926083672641757/162690806682078500=.601915287469215\ldots\).
The blind audit `25a1029` independently verified the first grid
and slope; this refined arithmetic is not a second blind review.

The **same probability law**, kept fixed when changing \(c\),
also gives the explicit refinement
\[
 c_{\rm clone,full}\le
 97933803506830257/162690806682078500 < .601963.
\]
Only the true log likelihood changes, by
\(-(.602-c)\mathbb E[-\log u]\) per root. `tilt_slope.py` gives
\(\mathbb E[-\log u]\le325381613364157/10^{14}\) by exact
category weights and a stationary upper bias test. For a fine
cell use its integer lower \(u\) endpoint or \(10^{-64}\) as
a temporary floor. The omitted \(\log(10^{-64}/u)_+\) is at
most \(4(10^{-64}/u)^{1/4}\). In every state the proposal density
relative to the true `.602` root measure is at most
\(\max_{s,j}10^{16}p_{sj}/M'_j\), because \(m'_i\le m_i\).
In rank \(r\) each ordered atom exceeds \(2^{-r}\): each of the
first \(r-1\) failed crossings leaves at least half its incoming
budget and the last atom exceeds half of that residual. Hence
the raw rank-\(\le4\) moment at `.602+1/4` is at most
\(\sum_{r=1}^4 2^{r^2}/(1-.602-1/4)\) by integrating \(u\)
and dropping restrictions on the other \(r-1\) unit coordinates.
This proves the tiny tail allowance, including cells with \(u=0\)
as an integration endpoint. It is not a claim that every
individual sampled digit is bounded away from zero.

`multi_quad_tag.py` constructs an auditable fixed-law lower witness
using the [all-depth tagged renewal](round-08-tagged-renewal.md).
Its integer transition table has SHA-256
`81d4ca4fcfadb47d54d9c14b4cce982d2f7682af116af46384c6d3b891a3a7ab`
uncompressed. There are 128 previous states; the previous root's
prime/composite flag and size bin and the preceding root's coarse
size flag fix its transition rows. Rank-four emissions have
\(8\times2\) categories for two reverse-coordinate bins; their
successor coarse index depends on the first. All four ranks
can follow each other. The conditional probability of a fine
cell need not be proportional to its raw lower mass.

## Cell lower masses

Put \(e=1-c\). Integral endpoints of \(r^{e+j}\) use integer
power comparisons as in the dimer certificate. For a prime use
Jensen on \(1/(1-u)\). For a dimer the exact \(a\)-width is affine
on each side of \(u=1/4\). Absorb the width into the reference
measure on \(u\) and use the uniform relative shape coordinate
\(s\). Its means \(E a,E b\) come from the two exact one-dimensional
moments and \(E s\): the shape coordinate enters affinely.
Jensen for \(-\log a-\log b\), then exponentiation, bounds
\(E[1/(ab)]\) below by \(1/[(Ea)(Eb)]\).

For the trimer let \(w\) be the \(a\)-width, \(s\) its relative
coordinate, and \(h=\frac12\min(3a-1+u,u,1-3u-a)\) the \(b\)-width.
Use reference \(u^{1-c}w(u)\,du\), then the remaining shape
factor is \(h/u\). At each endpoint \(s_0,s_1\), a lower value
of \(h/u\) is obtained at the two \(u\)-endpoints as in the
earlier sign. At each fixed \(u\), \(h/u\) is concave in \(s\).
Thus its **linear chord** between those lower values throughout
the \(s\)-interval is a valid mass minorant, not the smaller of
the two values. Each of the two chord terms gives a triangular
law on \(s\), with known mean, independent of \(u\). Compute
\(E a\) exactly up to directed endpoint errors. Concavity of the
minimum of affine functions in \((u,a)\) upper-bounds \(E h\)
by the value at their means. Separate concavity in \(u,s\)
lower-bounds it by the bilinear interpolation of corner values
at the two means. For the uniform last shape coordinate \(y\),
\[
 E b=E[(1-u-a)/2]+E[h]E[y],\qquad
 E z=E[(1-u-a)/2]-E[h]E[y].
\]
Use upper bounds on those means in the lower \(1/[(E a)(E b)
(E z)]\) factor from log Jensen. Boundary bands with zero width
at a single endpoint are no longer wholly discarded.

For four atoms take the reverse variables from
[the bare-rank calculation](round-07-bare-rank-wall.md):
\(t_4=1+z,\ 0<z<1,\quad t_i=2+s_i(t_{i+1}-1),\
0<s_i<1\) for \(i=3,2,1\). These are exactly the canonical
ordering and first-crossing conditions. The cell density is
\[
 z^{1-c}(1+z)^{c-1}\,f(t_1)\,g(t_2)g(t_3)\,dz\,ds_1ds_2ds_3,
 \quad f(t)=t^{c-1}(t-1)^{-c},\quad
 g(t)=(1-1/t)^{1-c}.
\]
Indeed the two internal change-of-variable widths \(t_i-1\)
cancel against their respective native densities; the final
width \(z\) combines with the integrable last-root singularity.
For the product reference \(z^{1-c}dz\) and the three shape
uniforms, the independent multilinear recurrence gives \(E t_i\)
from \(E z\), which is enclosed by powers. Since \(\log f(t)\)
and \((c-1)\log(1+z)\) are convex, their exponentiated averages
are bounded below by values at the respective means. As \(\log g(t)\)
is increasing concave, use its chord on each support interval,
then bound its weighted geometric mean by the weighted harmonic
mean of directed endpoint \(g\)'s. Applying Jensen to the sum
of these logs proves the displayed cell minorant without assuming
independence of \(t_1,t_2,t_3\).

The fourth residual is at most \(z/(4+z)\): each \(t_i\le t_4+4-i\)
and \(\prod(1-1/t_i)\) telescopes at those maxima. This gives
the categorywise residual bound used in all three drift checks.

## Fine conditional shading and signed credit

For raw lower cell masses \(m_i\) at fixed scale, choose **any**
integer \(0<m'_i\le m_i\). In category \(j\) draw \(i\) with
probability \(m'_i/M'_j,\ M'_j=\sum m'_i\), and then draw the
true raw law normalized inside that fine cell. The one-step
log-likelihood lower, averaged over the chosen cell, gains
\[
  \log(M'_j/p_{sj})+
       \sum_{i\in j}(m'_i/M'_j)\log(m_i/m'_i)
\]
with the common mass scale understood. `root_shade.py` proposes
integers using an inexpensive local energy proxy, but the only
credited amount comes from exact integer ratios and directed lower
logs. This credit belongs to **likelihood**, not to the physical
parent coupon cost or the end-debt drift. Grouped body cells use
the exact sums of the shaded masses and coordinate envelopes; the
outer parent and tagged-atom CDF see the full fine cells.

```
python3 multi_quad_tag.py .602
python3 multi_quad_tag.py .602 384 10 8192 112
```

The values asked for in the second invocation are residual-grid
subdivisions, dyadic bands, CDF subdivisions and integer-layer
cutoff, respectively. Every run prints its actual lower bound;
an unprofitable row alone does not upper-bound the pressure.
