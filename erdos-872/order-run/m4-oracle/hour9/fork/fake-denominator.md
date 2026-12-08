# Why a raw deletion can be averaged despite a singular fake shape

This is a counting observation for a possible stop-to-pay *auxiliary*
router, not such a router. The obstruction at a fixed \(\alpha=q p_0\)
in `ancestor-holes.md` is real.

Fix a local budget \(X\), a marked E-bin tuple and its matching full
joint tuple of \(3r\) bin exponents. Call their normalized costs \(t\)
and \(s\), with \(t<s<1\), \(1-s\asymp\Delta/C\).
For the genuine \(d\mid E\) template at output \(v\), the extra
majority costs \(1-t-v\). For a fake two-head continuation, the
other \(2r\) joint bins cost \(s-t\). Add one dummy of cost \(1-s-3v\)
and a closing prime of absolute cost \(2v\). The fake terminal's
two high heads consume
\[
                 (s-t)+(1-s-3v)+2v=1-t-v
\]
in addition to the fixed \(E\); the remaining budget is the same
as the genuine template. For \(\Delta=9\) and sufficiently tiny
\(v>0\), the filler is between a light and a middle, and the \(3r+1\)
first head crosses at its last roughly-equal light if the light
perturbations are smaller than its remaining \(3v\). The last
prime \(2v>v\) is a separate head.

Inside fixed-ratio physical prime bins, the number of free fake
extensions of a pinned E tuple divided by its genuine-majority
extensions is bounded above and below by fixed powers of \(\log X\):
the powers of \(X\) cancel by the displayed identity, and the
difference in the number of free primes is \(2r+1\). For the original
globally narrow bins, the relative widths are inverse powers of
\(\log N\) as well. Rounding a fixed number of bin endpoints changes
the products by a bounded factor, or the same polylog when using a
finite neighboring-bin cover. The constant may depend arbitrarily
badly on fixed \(r,v\). Counting the allowed \(r\)-dimensional
choices of base bins and offsets, or bounded multiplicity of their
decodings, introduces at most \((\log N)^{O(r)}\) additional loss.
The shared child inventory at a common *nominal* output has the same
factor and must not be counted twice.

Thus a raw early/inactive deletion estimate of size
\(N Y_{\min}^{-\theta+o(1)}\) **on corresponding fake tuples**
would still be negligible on the genuine marked-value scale after
this conversion, even if a special \(\alpha\) was entirely spoiled.
The old prime floor \(Y_{\min}\) dominates every fixed power of
\(\log N\); the existing finite-word census admits
\(\exp(O((\log\log N)^2))=Y_{\min}^{o(1)}\) multiplicities at its
larger seed choice. This is only an average weighted deletion:
it is not a bound for each earlier concrete path. One must still
install the fake ordinary/mixed skinnies (despite their rectangle
ties), fix which value denominator pays every occurrence, and prove
that their additional responses and obligations do not spend a
second copy of a real turn.
