# Prior marked-tail guards: local row bound and antecedent obstruction

Let \(X\) be the physical log budget of the marked parent. In units of
\(X\), the prescribed completion is \(d\mid E\mid p\mid Y\). Write
\(P=E\cup\{p\}\), \(R=|P|\), and let the whole outgoing tail have mass
at most \(V'\). Its raw label cube is a product of full fine-bin pools
for a fixed regular nominal profile. The mass statement below is for
this cube (or bin-stable weights), not an adversarial subfamily of it.

## The existing local far service does give the desired row bound

Before the local marked band of cost \(t=\sum P<1/2\), the majority
\(d>1/2\) cannot occur in a local physical support. Any earlier support
whose truth depends on an outgoing label has the form \(H\cup S\),
where \(H\subseteq P\), \(\varnothing\ne S\subseteq Y\). For \(V'\) below
the smallest marked cost and the far threshold, its smallest atom is
in \(S\), the support is far and its available one-pivot budget is at
least \(X(1-t-V')\). The aligned one-hole group width is
\(\gg 1/\min S\). Relative to the whole pivot pool, there are at most
\(K\min S\) fresh holes, up to the terminal-group/bin rounding error.

This is exactly the **actual** M3 pure far row, not a change to its
pivot or an added turn. The row fixes every other label in that
support. On an active hit it serves that same group immediately.
M3's grouping and proper-divisor heredity make a previously ineligible
corner an old hole rather than a second virgin loss. The formal sieve
is introduced at the first node with budget at most the far constant
times that atom's log, after the contributing far guards have settled.
In particular no local scored predicate before the band can involve
this tail pivot as a near variable: its minimum would be no larger,
while the local budget has not yet peeled \(d\). A later introduction
may depend on intervening larger identities, but not on any smaller
identity. See M3 `round-05-cutoff-game.md` (matched pure far service and
inactive prehits), `round-05-near-socket.md` §2 (filter time), and
`round-06-composite-game.md` (roll with complete-prefix peeling).

Fix **any** concrete marked tuple. For each support, also fix the
other tail labels in the support (and all outside labels if desired).
The fraction of pivot labels excluded is bounded above as just
described; average over the product cube, then union-bound supports.
This gives the uniform absolute loss
\[
 K\,2^R \sum_{\varnothing\ne S\subseteq Y}\min S
 \;+\;\text{rounding and inactive-prehit errors}.
\]
This proof does not need mutually independent hole sets, an adaptive
subfamily discrepancy theorem, or the inverse Hamming donor density.
In particular the marked tuple can be chosen **after** the holes have
been observed. On the good profiles of `good-suffix-clocks.md`, the
sum is \(\le K_0 V'\), so \(V'\asymp a2^{-Kr}\) with fixed large enough
\(K\) suffices for this local guard, independently of the horizon and
of the density of the ready marked tuples. The purely nominal bound
already has no arity factor. It does not say that every single outgoing
assignment survives; one actual hole refutes such a statement.

Direct hits to inactive future types are different from the one-hole
settlement rule. M3 charges them by the preceding frontier, giving a
small aggregate raw error, not a deterministic pointwise bound on each
ready marked tuple. For a **fixed finite regular menu**, one can first
fix \(r,V'\) and the positive density of the prepared family, and then
take the physical board large enough that the exceptional raw mass is
negligible even when divided by that density. Bin rounding and all
finite profile errors must be ordered the same way. This does not
require \(V'\ll\rho\); it is not an error bound simultaneous over
unbounded physical menus or horizons.

## Regular full-box version

In a regular footprint \(H\times S\) with a full optimal integer
shape, let \(b_H b_S\) be its volume and \(D_H\) an upper bound on
\(b_H\). After assigning one copy to every label, let \(A>0\) be the
slack. If \(k=|S|\), assign \(1+\lfloor A/(k y)\rfloor\) copies on
each free cost \(y\), one on each fixed side. This fits and proves
\[
 b_S\ge D_H^{-1}(A/k)^k/\prod_{y\in S}y.
\]
Thus the matched anchored-row bound, **if** its regular box and
same-clock routing hypotheses are met on this footprint, has first
loss at most \(1/(1+b_S)\) of eligible row mass, plus its raw error.
Sum using \(\sum_{|S|=k}\prod y\le (V')^k/k!\). For \(e V'/A<1/2\)
the bill is \(O(D_H V'/A)\) per \(H\). In the ternary unit pin chart
\(\sum_{H\subseteq P}D_H\le 2^R 2^C=\exp(O(r))\): in cost units
every label costs at least one, there are at most \(C\) copies, and
\(\log_2 n\le n-1\). This alternative does not need the good suffix
bound, but the **full unrestricted** shape and adequate anchored
row service cannot be inferred for the actual one-band or old-minimum
footprint. The local far argument above does not require either.

## Earlier ancestors: the outgoing atom is safe only when it is free and smallest

For an earlier support which does contain an outgoing \(Y\)-atom,
the same conditional far argument applies if its actual minimum is a
free outgoing atom and its remaining capacity after peeling gives
the claimed one-pivot width. At first omitted ancestor head \(h\),
write its possible smallest omitted cost as \(\eta_h X_h\), with
\(X_h\) the entering budget, and let \(N_h\) count ancestor atoms from
there to the marked parent. The loss bound of such masks is at most
\[
 K\,2^{N_h+R+1}\frac{X}{\eta_h X_h}
       \sum_{\varnothing\ne S\subseteq Y}\min S .
\]
The count of possible fixed subsets includes the optional \(d\).
This covers any fixed compact antecedent and any larger fixed
identities, with its actual coefficient, or an unbounded antecedent
only if its analogous backward allowance is bounded. A forward Gibbs
tail bound does not prove that backward allowance conditional on a
rare ready mark.

The new trouble occurs already with no \(Y\) in the support. Put the
marked parent after a majority ancestor \(a\) with tiny incoming
reset \(v\). The legal proper ancestor footprint \(\{d,p\}\) omits
\(a\), hence is processed before selecting \(a\) and before the
local marked band. At that footprint the minimum is the **fixed
marked pin** \(p\), not the free majority label \(d\). Take one pin
identity \(p_0\). In each concrete \(d\)-row let the one formal/S hole
in its \(p_0\)-group be \(p_0\). This is permitted in every aligned
group (and can be realized by one active strike in each of those
rows with a matched response there). Every row in M3's direction
loses at most \(1/B_p=O(vp)\), yet the ready tuple with pin \(p_0\)
loses **every** \(d\)-completion. All other mark faces can be ready:
the offending skinny includes \(d\), so ownership of \(P\) or its
proper faces does not prohibit it. A formal filter at \(p\) is
allowed to depend on the larger \(d\)-identity, which is exactly
why decreasing-pivot chronology does not rule this out.

This can spoil a positive fraction \(1/B_p\) of marked pin labels,
by choosing the same one residue in every \(d\)-row; it is not just
an isolated rounding exception. It defeats a claim conditional on
an arbitrary rare ready family drawn inside that residue. It is a
counterexample to inference from the existing directional service,
not to a new policy that also banks the transpose, or one that
chooses a jointly prepared \(d\)-context. To remove it one needs,
for example, a fresh ancestor-free gate, a justified joint
preparation at fixed \(d\), a legitimate row service with marked
tuple fixed and \(d\) free on these ancestor types, or an aggregate
charge making that **incoming** bad mass smaller than the prepared
reserve. None of those follows from making the **outgoing** \(V'\)
smaller. Repeating a nonminimum \(d\) is not a plug-in replacement:
the current old-width divisor/route proof repeated the smallest
ordinary atom, and an actual full-box rule needs its own clean
lower projections, eligibility and primary-book proof.

## Inherited old lows

If an older booked \(z\) is smaller than every currently free atom
in a support, the true mixed cell varies \(z\), fixing the other
labels. Its one-hole rule permits \(z_0\) to be the lost identity
in the active group for every assignment of the free labels.
With \(z_0\) fixed or an existing inventory supported entirely on
that residue, its conditional loss on the free labels is one.
Even without this pivot inversion, a bound measured on full raw
rows cannot bound relative losses on an arbitrary inherited subset
of those rows; the subset can consist precisely of the allowed holes.

If old lows *are* free in a genuinely bin-stable rectangular
inventory, can be exchanged through their whole bins, and their
losses are first-incidence events with the requisite physical
aligned width, the same Fubini argument counts their fresh holes in
the direction of the actual minimum. That bound includes the old
support multiplicities and old-low logs/fees, not just \(2^rV'\).
M3's existing signed proof instead keeps the \(P_i\) prebooks,
exchanges the old low minimum only in its permitted expanded shell
and does not discount arbitrary incurred debt by a new far cap.
Neither that global book nor the local raw-tail estimate gives a
per-ready-fibre statement for arbitrary inherited stock.

Bottom line: the actual local pure far chronology gives the desired
row-wise outgoing bound on a fresh regular marked tail. It does not
close the antecedent majority-filler or arbitrary inherited-low
comparison.
