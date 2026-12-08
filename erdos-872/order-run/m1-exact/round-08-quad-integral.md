# Four-atom Gibbs inputs without worst-corner mass loss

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
