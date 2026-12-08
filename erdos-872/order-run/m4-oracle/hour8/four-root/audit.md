# The true both-starter lower crosses 0.602

**PASS** M1 `662dd4e`, with the decreasing-\(c\) corollary in `e6249f2`.
The independently audited M3 implication `977652c` converts this
ideal lower witness into a lower game length for both starters:
\[
 \limsup\alpha_i\le c_{\rm clone,full}\le
 {97933803506830257\over162690806682078500}
 =.601962738424471\ldots .
\]
At the rational on the right the direct likelihood lower can be zero;
at the strict decimal upper `.601962738425` it is positive.

* **True-law cell mass.** The reverse variables
  \(t_4=1+z,\ t_i=2+s_i(t_{i+1}-1)\) parametrize the four-head
  order and first stopping, not four independent ordered atoms.
  In the density \(z^{1-c}(1+z)^{c-1} f(t_1)g(t_2)g(t_3)\),
  \(\log f\) and \((c-1)\log(1+z)\) are convex; \(\log g\) is
  increasing concave and must use *lower chords*, not the value
  at its mean. Harmonic means of lower endpoints are safe.
  Product reference coordinates give the means of multilinear
  \(t_i\); Jensen applies to the joint sum of logs without
  assuming the resulting \(t_i\) independent. The same checks
  for ranks 1–3 preserve residual-density tilt, the trimer shape
  chord and the enclosing means of its last two factors.
  A separate exact first-crossing/order check covered all 196,608
  rank-four cell centers.
* **Shading.** With lower raw mass \(m_i\) and shaded coefficient
  \(m_i'\le m_i\), the proposal samples a category, a cell
  proportional to \(m'_i\) inside it, and the *true* conditional
  law there. Its category credit is the directed lower mean of
  \(\log(m_i/m'_i)\), on top of \(\log(M'_j/p_{sj})\) in
  consistent units. This credit belongs only to log likelihood.
  Grouped body cells preserve category mass exactly and take
  coordinate envelopes.
* **Every tagged depth.** The strict upper count of future atoms
  \(N(x)=\#\{a>x\}\) uses ceilings of atom uppers and a floor for
  \(x/u_{\rm hi}\); the small-atom mass \(M(x)=\sum_{a\le x}a\)
  uses lower atom endpoints, upper atom masses, outer \(u_{\rm hi}\)
  and a ceiling for \(x/u_{\rm lo}\). All queries move up the
  threshold grid. For bank \(p\) with capacity ratio \(h\), the
  condition \(p\lfloor h/x\rfloor\le m\) is precisely
  \(x>h/(\lfloor m/p\rfloor+1)\). The code queries the count at
  a *lower* threshold and its small-tail mass at an *upper* one.
  The negative-slack case divides by the **lower** residual and
  rounds down, as required. `tag_probe.py` compares 2,052 actual
  compiled count/mass pairs to an exact two-state infinite digit
  law, including boundary equalities, off-grid thresholds and
  widened intervals. The body accounts for at least two future
  atoms; one future atom is tagged for each historical nonempty
  mask, or each proper outer mask. An enlarged old bank beyond
  retention uses reciprocal upper divided by its whole product.
* **Drift and tilt.** The grouped test has no subtraction of
  shading likelihood from the physical end debt. An independent
  category-only coarser bound also gives raw end drift below
  \(-1.1514\) without any tagged-CDF credit. Keep the entire
  `.602` proposal fixed when changing \(c\); the only difference
  is \(-(.602-c)E[-\log u]\). A zero lower endpoint in a cell
  cannot be substituted into a logarithm. The temporary
  \(10^{-64}\) floor has a directed remainder by the proposal/raw
  density cap and unrestricted rank-at-most-four `.852` moment.
  The separate replay gives \(E[-\log u]\le325381613364157/10^{14}\).

**Numerical evidence.** The nominated serial invocation
`python3 multi_quad_tag.py .602 192 9 4096 72` reproduced log surplus
\(12124231562/10^{14}\), before-half pressure at least
\(200024248463124/10^{14}\), and the three row upper drifts
`.48825084149265, .67932660478598, -2.1379978680337`.
We retained the generated raw cost matrix and likelihood credit
separately; SHA-256 of the uncompressed records:

```
p      81d4ca4fcfadb47d54d9c14b4cce982d2f7682af116af46384c6d3b891a3a7ab
out    e31ca8caafe17f6ebd480a3eda042838536110b1637dda5bf885bd22fe937ebe
bonus  99f76596a0166fc145bb42f29e8fb7c8d73ef37596a826f243d62207162986b7
```

`stationary.py <directory-containing-p-out-bonus>` solves the integer
balance system by Bareiss elimination, verifies all 128 exact rational
stationarity equations and positivity/normalization, and prices the
likelihood by its own 34-term rational logarithm endpoints. The
result independently certifies before-half pressure at least
**\(200024248463162/10^{14}\)**, dimer/trimer/four-head probabilities
`.0348742711086436, .00375876776303555, .000300701421021969`.
Use `gzip -dc` on this audit's two compressed records and M1's
`multi_602_quad_policy.txt.gz` to prepare that directory. Neither
this finite witness nor its full-menu transfer settles equality of
the game exponent with the clone crossing.
