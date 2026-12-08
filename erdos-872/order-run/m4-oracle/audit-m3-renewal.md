# Independent blind audit: M3 `011b014`

**Clean pass.** The certificate supports
\(\min(L(n),L_S(n))\gg n/(\log n)^{9/13}\). Its scalar pressure is for
the specified lower-bound scheme, not a characterization of unrestricted
play. This was a human-readable proof and computational audit, not Lean.

**Capacity and hostile phase choice.** If a later viable carrier can
contain an attack and repeats its smallest bin, the later nonpivot product
is a multiple of the attacking cell's nonpivot product, including the
old suffix. Equation (2) therefore has smaller or equal capacity in the
same pivot bin. Both moves use the same immutable packet tree: a repeated
pivot lies in a subblock, not another shifted grid. If the later pivot
is smaller, every later skinny contains the old attacking skinny; if the
attack has two old pivot primes, neither can be repeated outside the new
pivot bin. The closed-cell/virtual argument from the first audit
therefore applies unchanged. For \(t\in F^+\), \(f p_i p_h\le(1+\eta)n\);
subtracting the reserved \(k\log\ell\) and the pivot's own cost gives
\(C\ge s_h/s_i-o(1)\) uniformly, since \(s_i\ge(\log n)^\delta\).
The largest integer part has size at most \(\lceil B_m\rceil\le C+1=L\).
If S starts, \(\ell\nmid y\) gives an incomparable root opener;
\(k\log\ell=O(H^2)\) and the extra root reply is already priced.

The \(K_M/C\) bound is **not** the price of each individual block.
Shortener may systematically choose the worst phase. Fix \(f,A\), and
within *each* block take its worst original skinny (ties fixed). For that
one choice, each original completion can replace its pivot by *every*
retained prime in the entire fine bin. These images are in the expanded
shell, retain bin labels and rank, and the preimage is unique given that
block's chosen pivot. Thus every block priority is bounded by the **same**
whole-bin expanded mass divided by the bin size. Summation uses the
deterministic number of blocks, not an assumption about which phase S
attacks or which skinnies survive earlier replies. Per-target subset
multiplicity, inherited discounts and half-draft produce exactly \(K/4\).
Trimming a multiple of the template is harmless although the template's
constant is huge: \(M,J\) are fixed before \(n\to\infty\).

**Debt, cutoffs and strict exponent.** With
\(D_j=\sum_{i\le j}w_{i-1}s_i\), the added debt gives
\(D_{j+1}=w_js_{j+1}(1+t)\). This reproduces both
\(v(t)=1/2-Kt/4\) and \(z_{j+1}=(1+t)/v(t)\), and advancing
\(\log(z_js_j)\) costs \(d(t)=\log((1+t)/(tv(t)))\). For \(T<1\)
and \(KT<2\), the states stay compact, \(d_{\min}>0\), and the implied
spacing \(s_{j+1}/s_j\ge2/T>2\) separates all possible child windows.
The effective root cutoff itself yields
\(D_r/(w_r\log q)\le(3/2)(\log n)^{-\delta}\), enough for the .49 final
factor. The bounded-variation one-step summand has uniform Mertens
error \(o(1)\). In the last \(d_{\max}\)-wide strip the empty continuation
already gives the needed lower bound; below it all candidate next labels
are in range. The positive step size makes induction finite and leaves
only \(O(H)\) lengths. With a fixed chosen length \(r=O(H)\),
\(\log(Z^r)/\log n=O(H e^{-\delta H})\to0\); the dyadic PNT produces the
final prime uniformly.

I independently computed the Riemann minorant using integer fourth
roots and thirteenth roots; rounding \(t\) up and the fractional power
down both decrease the endpoint contribution. The last admissible index
is 4070 and the rational sum is exactly
\[
13120901865992427/13107200000000000=1.001045369415\ldots>1.
\]
There is room for the exponent loss rather than merely an epsilon
statement: on the stated compact interval \(d_{\max}<30\), so taking
\(b'=4/13+1/40000\) retains at least
\((1-30/40000)I(4/13)>1\). Then \(\delta=1/100000\) gives
\(b'(1-2\delta)-4/13>0.0000188\), absorbing the length pigeonhole.

**Verification.** `audit_renewal.py` independently checked 512 random
rational capacities for all 128 packet types, 1,020 actual nested
floor/ceiling partition pairs and 4,000 rational debt updates. Its
hostile mode deliberately selects maximally harmful real integer moves
from a bounded sample in each of three classes. On the six 864-target
balanced-packet fixtures, it chose 36 singleton, 36 within-packet and
36 cross-packet attacks from 44,683 legal probes. All 1,560 actual P
moves passed the legality checks, including 701 fat claims; 23 compound
prohibitions occurred. This tests implementation/mechanism, not the
asymptotic theorem. All 42 submitted schedules and 10,240 debt updates
also replayed. Two additional blind reviews, respectively on packets
and renewal, found no contradiction.

```
mkdir -p /tmp/renewal
for f in check_renewal check_rankfree; do
  git show 011b014:erdos-872/order-run/m3-lower/$f.py >/tmp/renewal/$f.py
done
uv run --with sympy python audit_renewal.py /tmp/renewal
```
