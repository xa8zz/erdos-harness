# The same full-board strategy certifies \(59/100\)

**True minimax upper, for independent audit.** The prime/pair/triple
strategy and limiting argument in [the \(7/12\) proof](round-03-seven-twelfths.md)
give
\[
                     L(N),L_S(N)\ll N/(\log(2N))^{59/100}.
\]
No change to the strategy, lower bound, or method ceiling is asserted.
Only the price bound for rank-four-and-higher roots is sharper.

Write \(a\ge b\) for the first two factor log sizes, \(R=1-a-b\).
On \(a\le1/2,\ a+2b\le1\) neither prefix has yet crossed.
The weighted measure of completions whose current root has rank at
least four is exactly
\[
           R^{-c}\,F_c(\min(1/2,b/R))\,da\,db/(ab).
\]
Here \(F_c(s)\) is A2's capped weighted root mass (largest fraction
at most \(s\)). Indeed the remaining ordered root is constrained
by largest prime size \(b/R\); to contribute rank at least two it
must *also* have largest prime fraction \(\le1/2\), which excludes
exactly the prime roots. This uses only the current root, not the
unknown descendant. See [A2's capped kernel](../a2-upper/round-02-divisor-coupons.md)
for the recursion and the existing directed lower table.

All as-yet unknown atoms—including the later terminal-tag factors—are
bounded above by \(t=\min(b,R/2)\): the next root factor is at most
both, and the later factors are smaller still. Keep exact singleton
prices on \(a,b\), use smooth singleton prices on the rest. Compress
mass \(R\) into copies of \(t\) and one remainder as before. Let the
resulting upper price be \(h(a,b)\), including **all** pair and triple
offers since rank is at least four. From the baseline composite price
subtract the integral of \((H_4-h(a,b))_+\) against the displayed
measure. No rank-two or rank-three correction is changed.

For a wholly valid grid cell, with endpoints indexed by \(l,h\),
the code uses \(R_l=1-a_h-b_h,\ R_h=1-a_l-b_l\),
\(\min(b_h,R_h/2)\) as the cap and \(R_l\) as the mass for the
synthetic tail: deleting mass and allowing more concentrated atoms
both give an **upper** price. The exact head coupons and their
interactions are evaluated at \(a_l,b_l\). The subtracted mass uses
the *lower* cap table at \(\min(1/2,b_l/R_h)\), the lower weight
\(R_h^{-c}\), and \(1/(a_h b_h)\). An extra unit below the upper
fixed-point encoding of \(H_4\) is taken before subtracting and all
credit arithmetic rounds downward. Dropping every uncertain box is safe.

```
python3 global_triples.py .59 --grid 960 --bins 24 --cap-grid 4000 --require
python3 global_triples.py .59 --grid 1440 --bins 40 --cap-grid 12000 --require
```

The first run subtracts at least \(0.0227922763997\) and has
\(\max(Bf/f)\le1.997832876495523\). The second subtracts at least
\(0.0231974808734\) and has exact bound
\[
 \frac{2217210082114984429475367}{1113048844622000000000000}
     < 1.9920150790 < 2.
\]
The \(7/12\) run still needs no capped-root table (`--cap-grid 0`).
This is a deterministic rational sign test, not the separate population
estimate of the ideal clone pressure.
