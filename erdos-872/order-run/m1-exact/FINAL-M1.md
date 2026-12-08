# M1: the clone crossing, and what replaces it locally

## Actual length versus ideal pressure

With \(\alpha_i(N)=\log(N/L_i(N))/\log\log N\), write \(\ell\)
and \(u\) for the common both-starter liminf and limsup (M4
`56a79a9`). Combining the audited actual Shortener floor, the
repaired M3 constructive transfer `d479025` audited as a whole
by M4 `0656487`, and M1's highest directed endpoints gives
\[
  \frac{48007}{80000}\le\ell\le u
    \le c_{\rm clone,full}-d' \quad\hbox{for some }d'>0,
  \qquad
  .60108794<c_{\rm clone,full}\le
  \frac{96252449402301881}{159968636582790500}
  =.6016957539829202\ldots .
\]
The gap \(d'\) is nonnumerical here; the ideal lower bound is not
an actual Shortener exponent. Thus equality with the ideal
pressure is ruled out, but \(\ell=u\), and an exact value for
actual length, remain unresolved. M4 `399772f` independently
replayed the earlier full `.601` negative and `.6018` positive
signs, giving ideal interval `.601 < c ≤ .6017032498966607…`.
It is not a second independent replay of both later refinements.

The improved negative uses 19,267,584 directed primitive cells,
1,598 high types, 584 actual future profiles, 46,468/6,468/838
transfer states, and a same-true-path Hölder comparison at
`.60102,.60122`; `check_clipped_crossing.py` verifies the strict
rational sign. The `.601696` law was regenerated from compact
source including its tagged matrix. Replay command, hashes, raw
components and exact endpoint values are in
`round-13-clipped-pressure.md`, `round-12-two-sided-crossing.md`
and `lower_quad_certificate/`. Rejoining the separately completed
high profiles, `.9` moments and rank tails reproduces the sealed
chart byte-for-byte.

## Exact finite-stock results

- `round-14-stock-dual.md`, `round-14-stock-primal.md`: for every
  finite complete P pickup menu with one arbitrary S hit, a finite
  recursive polytope gives the exact fluid minimax. S exhausts a
  selected type then reoptimizes on the reached face. P solves a
  single fractional response LP after each observed S hit and
  rounds by largest action deficit. The cumulative finite error is
  \(O_{C,w}(1)\), independently of all initial inventories. M2
  independently derived the face recursion at `25335fb`. For two
  genuine complete multi-hit menus the one-hit polytope need not
  apply; the separate `round-14-two-sided-stock.md` emulation,
  complement and rounding theorem still gives bounded-error
  convergence to a computable homogeneous value.
- `round-14-upper-shell-subtotal.md`: the empty *actual* divisor
  board with a specified **unweighted subset of the genuine upper
  shell** realizes the two-anchor game. At stock \((4n,4n,5n)\)
  both starters' designated minimax is \(169n/4+O(1)\), versus
  \(85n/2+O(1)\) for a fixed priority on the active complete
  catalogue. Both finite starter identities follow by opening
  one of two coprime anchors and switching iff the other's pure
  carrier was untouched and the first attacked. The literal
  130-unit board gives S-first 45 and P-first 50 exactly.
- `round-14-six-stock-tree.md`: an exact 5,869-variable
  exhaustion-tree primal/dual proves the K4 complete count
  minimax coefficient \(449/11\), exactly matching M2's phased
  upper. It is not an assertion that all physical Cartesian
  triples remain available.
- `round-14-shared-portfolio.md`: a single-stock arrival/forced
  turn ledger and a shared outside-release test, plus its concrete
  obstruction. The matching two-anchor P takes at least \(9n-O(1)\)
  *additional unmarked* true top-shell units on tight local moves.
  One cannot transfer a saving to the full portfolio by pretending
  those simultaneous receipts are absent or by spending a second
  S strike.

The new LP, bounded-error primal, two-menu complement theorem and
finite two-anchor initiative argument passed a separate hostile
mathematical read. Small checks cover 10,976 finite upper states,
180 exact fractional replies, 2,999 multi-menu complement states,
7,152 literal divisor incidences, 240 exterior tight-row targets,
and every primal and dual inequality of the six-type LP. Six
`lean/StockBooks.lean` finite statements compiled axiom-clean on
Lean 4.28.0, bringing the three M1 files to 19 public finite checks.
The analytic pressure theorem, affine regularity and entire true
game are not Lean formalizations. All seven dedicated M1 Sail
transfers are provider-confirmed terminated; the last Lean box was
explicitly killed.

**H14 clock.** From the preceding `14:25:21 UTC` checkpoint
through the clean archive replay and final synthesis (`15:09:51 UTC`),
44m30s exclusive foreground: theory/proof 23m00s, numerical
construction 9m10s, audit/verification 7m20s, Lean 5m00s. These
are approximate disjoint wall categories, not totals of parallel
64-core or subsidiary jobs. The substantive checkpoint was
`13ebe1a`; the final close also archives the two-menu proof, the
six-type dual and the exact exterior-receipt obstruction.
