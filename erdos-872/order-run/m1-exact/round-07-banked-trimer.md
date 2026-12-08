# Rank-three banked pressure exceeds two at .603

**Directed all-history static certificate.** On prime/dimer/trimer
canonical paths,
\[
  P^\star_{\le3}(603/1000)\ \ge\ 200301301022060/10^{14}>2.
\]
The same lower holds for unrestricted root arity on the ideal
clone model. At every emitted node each external mask is paid by
a feasible integer allocation; a banked scalar renewal includes
every nonempty later subset as in [the rank-two proof](round-07-banked-dimer.md).
An integer game restart using this explicit witness still needs its
rank-three physical and signed-ledger justification.

The fixed Markov process has 32 previous states, 128 prime,
\(32\times4\) dimer, and \(8\times2\times2\) trimer emission
categories. For a trimer the successor retains the same composite
flag as a dimer and the appropriate coarse bin of \(4u\) (rather
than the dimer's \(3u\)); the retained policy, not the choice of
state counts, determines the law. The stationary dimer rate is
\(.03423157472606\ldots .03423157472609\), the trimer rate
\(.00323863089705\ldots .00323863089708\). Uniformly over rows,
\[
 \mathbb E[3^r u]<.483,\quad \mathbb E[2^r\sqrt u]<.675,\qquad
 \mathbb E[\log(2^r u)+\text{parent negative log coupons}]<-2.154.
\]
The strict surplus over one half per *complete* canonical root is
\(150650511030/10^{14}\) in mean log, checked by a rowwise
rational bias inequality. No pure-predecessor gap is imposed.

## Directed integrals and the finite policy

The [trimer region](round-06-rank-radar.md) has total atom sizes
\(a\ge b\ge z=1-u-a-b>u\). At fixed \(u\), put
\(\ell=(1-u)/3,\ w=\min(1/2,1-3u)-\ell\), \(a=\ell+ws\).
The \(b\)-width is exactly
\[
 \frac12\min(3a-1+u,\;u,\;1-3u-a).
\]
The mass lower on a cell integrates \(u^{1-c}du\) with directed
1000th-root integer inequalities, and uses the *lower* \(a\)-width
and lower \(b\)-width divided by \(u\) on its shape rectangle.
There is an exact \(u\)-grid break at \(1/6\). On each side
\(\ell,w\) are affine; at fixed \(s\) all three candidate width
ratios are fractional-linear and therefore attain their extrema
at endpoints. Monotonicity in \(s\) suffices for its two endpoints.
The limit at \(u=0\) cannot decrease this minimum: the second ratio
is one, the first is either identically zero at \(s=0\) or tends
upward, and the third tends upward. All denominators \(abz\) are
majorized by cell upper endpoints. For \(b\)'s upper/lower end
the code first encloses *all* defining affine pieces and *then*
takes the minimum: the possibly interior maximum of a minimum of
linear functions is not inferred just from its corners.

The fine integral uses 4096 prime, \(1024\times32\) dimer and
\(288\times48\times12\) trimer parameter cells. The 197548
nonzero lower cells are grouped into 10527 internal-cost cells.
Each group uses the **sum of its lower fine masses** and coordinate
extrema over all its fine cells. Grouping keys use floating
coordinates only to propose a partition: any grouping is safe
because actual integer minima, maxima and mass sums are used.
The ungrouped fine cells are used at the outer parent. The common
category masses of grouped and ungrouped files are checked for
exact equality. Keep bank values 1 and 2 and the reciprocal
resolvent, with nine dyadic \(v\)-ranges of 128 subdivisions.
The verification includes exact stationary connectivity, log
likelihood and row bias checks.

```
python3 multi_trimer.py
python3 multi_trimer.py .602
```

The uncompressed policy SHA-256 is
`d0e7cb4102ed198dd1e2810892d4ab8caa0cc172b7fbe8e9bd0ec15858201314`.
The optional `trimer_seed.py` and `banked_proposal.cpp` generated this
table using a non-directed coarse fit: the latter differentiates
stationary one-step likelihood and the minimizing bank branches in
reverse, then mixes each row toward its multiplicative entropy
update. Neither implementation is invoked by the certificate. A
negative result for a different exponent would only describe that
one lower witness, never a sign for the supremum.

## The rank-three handoff facts

Scan atoms in descending order. A head ends at the first \(r\)
with \(\sum_{j<r}a_j+2a_r>1\). All atoms of a complete head
exceed its remaining tail \(u\). In any feasible carrier containing
this whole head, adding another atom at least its smallest would
exceed capacity, so the same tuple is intrinsically the top head
and cannot be confused with a different complete candidate. A
multiaxis box containing all those distinct-bin atoms has an
ordinary corner containing the whole head. The mandatory draft
is once per whole ordered bin tuple, not three unrelated halves.

For the signed-gap filter, condition on \(u\) and the other roots.
A leading nonzero signed trimer offset has coefficient vector
\(v\in\{-1,0,1\}^3\). When \(v\) is constant nonzero it gives
\(\pm(1-u)\), which cannot cancel the whole smaller tail. Otherwise
\[
 v\cdot(a,b,z)=v_3(1-u)+(v_1-v_3)a+(v_2-v_3)b
\]
has a nonzero integer slope in an actual shape coordinate.
After restriction to finite interior shape rectangles with bounded
conditional densities, the same \(O(A/R_h)\) interval cost holds
uniformly for every target signed offset. There are at most
\(3^{\sum_{j>h}r_j}\) smaller offsets. The certified first drift
controls their union after the final small-prime separator, just
as for the dimer \(a-b\) swaps. The current proof of these facts
does not use a bare all-arity moment of \(3^ru\).
