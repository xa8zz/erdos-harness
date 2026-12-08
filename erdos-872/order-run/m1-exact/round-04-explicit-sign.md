# Quantitative signs for the optional two-rank strategy

These signs use M3's [`470630c` optional two-block strategy](https://github.com/xa8zz/erdos-harness/blob/470630c/erdos-872/order-run/m3-lower/round-04-two-block.md).
They depend on the validity of that game proof; this is not a separate
audit of it. All statements below concern its actual policy rather
than the all-subset static pressure.

**Without altering M3's geometry,** the certified tilted row ratio at
gain \(1/3+1/800\) is at least \(1000170358631/10^{12}>1\).
Thus the same strict-margin argument gives both actual lengths
\(\gg n/(\log n)^{1597/2400}\). Indeed on each *retained* integration
box bound \(B'/B\le 2^q\) by an integer shift using the lower \(v\),
upper \(d\), and exact lower \(t=z^3\). For additional tilt
\(\epsilon\), multiply the previously certified box integral by the
downward bound \(1-(7/10)q\epsilon\), using
\(e^{-x}\ge1-x,\ \log2<.7\). Nonpositive terms can be omitted.

**Shifted groups.** In the macro condition use
\[
 R\ge1.005(1+ut),\qquad R+ut\le4.995,\qquad ut\le.199 .
\]
All of M3's distinct role intervals still hold: \(r\ge1.005(s+A)\),
so \(s+A<.499X,\ r>.501X\); the upper \(R+ut\) and old-tail cuts
are unchanged. In the \(\{r\}\) low queue use pitch
\(P_1=(s+A)/1.20\) and charge \(J=1.21\); the other two queues
still use \(P_0=X/2.008,\ K=2.01\). These pitches guarantee
ordinary backward containment: \(r>P_0,\ s>P_1\) with strict
log-scale slack. Only a later **cloned** small-high group might
need a \(k'+1\) span instead of a \(k'\) span.

The [one-residue argument](round-04-role-seam.md) charges at most
one extra endpoint per bad \(k'+1\) group, with bad-group density
among original labels at most
\(\big(\sum_{j\ {\rm bad}}1/D_j\big)/(k'+1)+o(1)\). Here
\(D_j=1+\lfloor P_j/z\rfloor\) for the prospective pivot log \(z\)
with conservative bin endpoints. Count the sacrificed endpoint
as one inherited **singleton \(s'\)** ban in the actual child.
The child is another macro (ordinary children never clone);
its price per extension for this ban is \(Q_{s'}/4\).
Selecting the offset by averaging works simultaneously for all
profiles using this fixed pivot bin: the relevant two old grids
and the current \(k'=\lfloor X_{\rm child}/z-.01\rfloor\) depend
only on the actual parent prefix and bin, not on the lower
completion. More formally average each weighted incidence over
the offsets, or bound the worst-case number of bad groups per
bin by the offset average and exchange the lost endpoint over the
whole original fine bin in the enlarged shell. The latter bound
uses bin-stability of \(Q_{s'}\) and the remaining trajectory, not
regularity of the actual previously banned labels. This strategy
uses the original complete bins with ordinary ghost bans rather
than first restricting all lower prime pools.

Only the previous macro can have a bad grid: all ordinary high
gaps have the old half-budget slack, and any intervening full
ordinary or macro block spends more than the final pivot log. At
the previous macro the empty-support spare is
\(r+s-P_0>A/2\). Only \(\{s\}\) when \(r-P_0<z+o(s)\), and
\(\{r\}\) when \(s-P_1<z+o(s)\), can be tight. Upper bound \(z\)
by \(A/2+o(s)\); use the following enlarged bad indicators:
\[
 I_0=1_{\,r-P_0<A/2+.001s},\qquad
 I_1=1_{\,s-P_1<A/2+.001s}.
\]
Older real supports of a divisor of this pure carrier can have no
fixed lower prime except those already in the completed prefix;
thus the applicable fixed-support grids are exactly those above.
Within a bad group, deleting an endpoint makes every subset lie
in an everywhere-safe \(k'\)-interval, including after an interior
S hit. Truncated ends cost \(o(1)\) on the fixed parameter windows.

In the ascending recurrence of M3 let \(E=\sum_i Q_i s_i,\ W>0\)
be the already built prefix. Use \(Q_{s'}z\le E\),
\(k'+1\ge3\), \(1/D_j\le z/P_j\) (with the previous shell slack).
The induced child-main loss before the new high drafts is at most
\((E/12)(I_0/P_0+I_1/P_1)\). This deterministic loss is known
from the bin parameters before any of the outer high drafts;
the new \(s\) groups need not discount it. The outer \(r\) pair
selection and final full-handle draft halve it twice, just as they
do old \(Q\)-book holes in M3's proof. A safe change to the macro
\(v=W'/W\) is therefore the additional subtraction
\[
                  (t/48)(c_0 I_0+c_r I_1).
\]
It does not change the old or new \(Q_i\) updates. With that term
included, the directed finite sign at \(1/3+1/500\) is
\(\mathbf{1000046087076/10^{12}>1}\). This gives
\(997/1500\) in place of \(1597/2400\) if the shifted-interface
argument is accepted. No optimality of either number is claimed.

```
git fetch origin erdos-872-order-m3-lower
python3 optional_sign.py 1 800
python3 optional_sign.py 1 500 shifted
```

The script reads M3's exact integer certificate at its immutable
commit, asserts every source substitution is unique, and compiles
the adjusted minorant with warnings as errors. The altered integrals
use the same nine-knot positive test function; no fitted root is used.
