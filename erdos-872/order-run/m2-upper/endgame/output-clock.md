# First-crossing output clock: absolute synchronization without a reservoir

This is a replacement for the fixed-head-count local substitution. It
addresses the **common absolute output and physical cutoff interface**,
not the separate angular and signed-inventory hypotheses.

## 1. Choose the window by residual, not head count

Fix the rank and perturbation patch of the fractional-pin template.
Use normalized coordinates at the gate (after the incoming tiny
ordinary reset). Let \(E\) include the common fractional pin, and let
\(a=\min E>0\). Its total is sub-half. The marked intrinsic
three-head chart \(d\mid E_0\mid p\) has intrinsic remaining budget
\(V'\) in a fixed interval \([A,B]\subset(0,a)\), with
\[
       B/A>1,\qquad \log(1/A)=O(r+\log r).
\]
The interval is chosen tiny enough that the sum of all new missing-prefix
cross-mask log prices against **any** later normalized tail is bounded
by the published all-rank tiny-residual estimate. It retains uniform
pin lattice clearance and post-band price \(e^{-L_0}\).

Choose a local threshold \(q<A/4\) with \(\log(1/q)=O(r+\log r)\).
From the complete entering prefix, the window ends at the **first
complete canonical residual \(U<q\)** in these local units. Every
canonical head halves its entering budget, so its head count is at
most
\[
             N=1+\left\lceil\log_2(1/q)\right\rceil.
\]
Every \(E\) atom in a completion has already occurred before this
exit: no atom of size at least \(a>q\) can fit in the outgoing budget.
This is a deterministic physical clock and is independent of any
marked/foreign interpretation. The head count is not fixed.

For every foreign branch at this clock, retain its exact normalized
outgoing \(U\), and all absolute coordinates strictly outside the
window. Its marked counterpart is the existing three-head chart with
\(V'\in[A,B]\), followed by **one ordinary canonical prime** of
size \(V'-U\) in entering-gate units. Its relative residual is
\(U/V'<1/4\). All three marked intrinsic heads have outgoing budgets
at least \(V'>q\), and the last prime crosses below \(q\) for the
first time. Thus the marked window has exactly the same clock output
\(U\), not merely the same normalized tail.

The replacement leaves the absolute following suffix unchanged.
It also leaves the sum of log residual increments unchanged, even
if the complete-head count changed.

## 2. Uniform conditional positive stake comparison at exact \(U\)

Write all following densities against \(dU\), with the marked
labels and normalized entering prefix fixed. Common marked coordinate
Jacobian factors are omitted on both sides.

### Raw foreign upper

The raw absolute-coordinate integral through the intrinsic head
containing the last \(E\) has density
\[
                     g(V)\le C_0a^{-2}
\]
by the M3 `round-09-residual-interface.md` bound. The intrinsic
exit \(V<a\) may already be below \(q\), in which case \(U=V\)
and this is the desired density. Otherwise the remaining budget
before each possible first crossing is at least \(q\).

A normalized raw canonical root has residual density \(h\le C\).
Consequently, conditional on any preceding history at local entering
budget \(w\ge q\), its new absolute residual has density
\[
                   \frac1w h(U/w)\le C/q.
\]
All earlier raw root integrals have total mass at most one, since
the raw canonical root law is a probability measure. There are at
most \(N\) possible first-crossing opportunities. Integrating
\(g(V)\) over \(q\le V<a\), and adding the no-further-head case,
gives the uniform bound
\[
   g_{\rm foreign}(U)
        \le C_0a^{-2}(1+CaN/q),\qquad 0<U<q.              \tag{1}
\]
This is an **absolute final-residual density** bound, with no
power of \(\log(1/U)\) and no \(1/U\) loss. The first-crossing
clock is essential: all its pre-exit budgets have a fixed positive
minimum \(q\).

Restrictions on the foreign menu, finite compactness, actual prior
prefix, or retained outside suffix only decrease this upper.
Its variable number of mandatory halves also can only decrease
the positive upper.

### Marked lower at the same \(U\)

The raw marked majority filler has density \(dV'/d\), since
\(d=1-\sum E-V'\). The ordinary final prime contributes
\(dU/(V'-U)\) at fixed \(V'\). The two free coordinates are
triangular in these variables. Hence the standardized marked
density at every \(0<U<q\) is bounded below by
\[
  \int_A^B \frac{dV'}{d(V'-U)}
       \ \ge\ \int_A^B \frac{dV'}{V'}
       \ =\ \log(B/A)>0.                                  \tag{2}
\]
The four actual mandatory halves cost \(2^{-4}\), uniformly.
The new final reset's pivot is smaller than \(V'<a\); all
new masks missing any intrinsic-prefix atom and meeting any
post-intrinsic suffix have total log bill \(O(1)\) by the
tiny-\(V'\) estimate. The masks with complete intrinsic prefix
reduce to the ordinary prime's own missing-prefix cross bill,
also \(O(1)\) (choose \(q/A\) sufficiently small).

The fixed fractional-pin theorem bounds the foreign intrinsic
post-band survival by the marked intrinsic survival times a
constant. Their common pre-band marked-only offers have the same
integer prices. At a good incoming rank gate the newly exposed
upstream bill is bounded uniformly; the first two heads after
the upstream cut are the incoming reset and majority filler,
and the tiny incoming reset itself has a direct all-rank bill
bound. All later parents strictly outside the window have the
same absolute entering budget and atom coordinates on the
two branches. Their coupon products are identical.

Most importantly the residual tilt is \(U^{-c}\) on **both**
branches, by telescoping the raw root laws. Multiplying (1)--(2)
by this same factor and the respective conservative intrinsic
and cross bills gives
\[
 \log\frac{\text{positive foreign density at }U}
               {\text{positive marked density at }U}
       \le O(r+\log r)                                    \tag{3}
\]
uniformly down to \(U\downarrow0\); no restriction to a final
relative slab is needed. The same bound holds after integrating
any matching set of \(U\)'s and matching outside continuations.
It is a positive-gross comparison, not a signed inherited
debt comparison.

### Actual perturbation strips

The fractional-pin proof (`fractional-pin.md`, §5) has only
one exceptional perturbation region: the no-optional intrinsic
exit near the upper tick \(V=a\). Small \(V\) itself is not
exceptional in that proof. Use that version, not a proof which
also discards an unhandled lower \(V\)-strip.

Let the exceptional upper strip have width \(\tau\ll a-q\).
Then \(V>q\) on the entire strip. The first-crossing conditional
kernel there is bounded by \(CN/q\), regardless of \(U\).
The raw contribution of the strip is at most
\[
                    O(a^{-2}\tau N/q)
\]
uniformly at exact \(U\). Even dropping all its intrinsic
survival prices, this is paid by taking \(\tau\) sufficiently
small after fixed \(r,A,B,q,L_0\) and then decreasing actual
perturbations further. There is no hidden interchange with
\(U\to0\).

If one instead uses an intrinsic theorem requiring a discarded
lower strip \(V\downarrow0\), the immediate output \(U=V\)
on that strip has no small conditional mass factor at fixed
\(U\). That version would need an additional argument. The
fractional-pin upper-only exception is exactly what permits
this simpler clock.

## 3. A residual-clock parser invariant under substitution

Use a recognizable incoming ordinary tiny-reset head (its
normalized residual lies in a fixed marked interval). Scan the
complete heads in descending order. Upon an eligible incoming
reset, open a potential window with the first-crossing clock
of §1, then skip \(L_{\rm buf}\) immutable complete heads
before looking for the next reset. Here
\(L_{\rm buf}\) is a sufficiently large fixed multiple of \(N+r\).
Inside a window, incidental reset heads do not start another
window. Potential window boundaries depend only on the
intrinsic complete-prefix parse, not on whether an unseen
completion contains \(E\). The good-rank gate condition is
evaluated at the start, on its actual preceding complete
prefix. A window without a locally promotable E has no
substitution choice.

Substituting any locally promotable window:

* preserves its entering absolute budget and exact exit \(U\);
* preserves the first-crossing parser at that exit;
* preserves every later immutable head and every later
  potential window, including its normalized geometry, its
  absolute coordinates, and its local template parameters.

There is no need for a hidden fixed-length source word or a
mode code. The gate ordinal after every completed window is
unchanged. At any physical row, its already known complete
prefix can be parsed with this rule. Its future marked/foreign
mode does not determine the active gate. A possible support
does not become a new generator simply because its own
remaining completion would use a different number of heads.

### Good-proxy monotonicity with variable head counts

Using the **actual** head distance from a previous window
would not be monotone when that window shrank. Instead measure
conservative distances by counting immutable heads and a
minimum length one for every intervening potential window.
For an ancestor inside a previous potential window, use its
distance from that window's end. The large immutable buffers
ensure these distances are within a fixed factor of the
original actual distances, apart from an immaterial fixed
near-gate constant.

For an old potentially promotable window, use
\[
        P=\max(r+O(1),\ \max_{\text{head in window}}r_h).
\]
This dominates all its actual single-head ranks and those of
any standardized replacement, and is nonincreasing under
replacement. The M4 ancestor estimate uses a sum of three
consecutive ranks, so three times this proxy is sufficient;
the **total** rank of a long window is not needed as a
surrogate for that estimate. For immutable heads use actual
ranks. A conservative linear-slope rank envelope built from
these proxies is an actual prefix property, and prior good
flags cannot become bad. The artificial \(r+O(1)\) inflation
of previous windows is absorbed in a fraction of the slope
allowance by \(L_{\rm buf}\gg r\); the near-current-gate
constant \(K\) can be chosen independently of \(r\).

Saturate iteratively using the actual rank envelope, since
replacing an earlier window can unlock a later gate.
Existing future nominal boosts never disappear. This remains
true after an outer absolute output-slab restriction: it is
now literally invariant under every substitution. Future
multipliers therefore need no separate output-only
reconditioning or reservoir.

### Positive supply of scanned marker starts

The scan can be made to visit a prescribed marker by a raw
positive guard block. Take more than \(N+L_{\rm buf}\)
ordinary rank-one heads none of whose residuals qualify as
incoming resets, then an incoming tiny reset, the standard
intrinsic three marked heads and its one first-crossing reset.
Regardless of the scan state entering this guard, by its end
any earlier potential window and immutable skip period are
finished; the prescribed incoming reset is scanned.

The good-past event can be imposed at the start of this
whole guard block by the fixed-grid invariant rank-proxy
refresh argument of the earlier closure audit, with sufficient
spacing and a stricter slope than the scanner uses. Ordinary
upstream ranks then obey the conservative scanner envelope
at the marker; the guard guarantees that no nearby previous
replaceable window inflates its rank proxy. To see the
distance comparison, replacing every earlier window length
by one removes at most \(N-1\) heads per immutable buffer
of length \(L_{\rm buf}\). At an ancestor in a previous
window the further loss of up to \(N\) heads is also
absorbed by its immediately following buffer. Thus a
rank envelope of slope, for example, one quarter of the
scanner's slope implies the latter envelope, with spare
allowance for the artificial rank floor.

This reduces the supply issue to the already proved fixed
lattice conditional positivity of a **finite raw-positive
block jointly with a good-past invariant rank envelope**;
it does not assume that an adaptive scanned start is
independent of the equilibrium process. A guard marker at
such a site is sufficient, not necessary, for a scanned
good mark. With stationary maximizing ergodic equilibrium,
the joint event has positive stationary frequency.

In a long finite base letter, parsed windows meeting either
end may be excluded by a fixed guard/buffer end margin.
For all interior windows the decoder uses only earlier
complete heads of that base letter. A preceding-letter seam
must initialize the same scan by a fixed immutable guard,
or one may parse from the macro's complete prefix and
score only the guarded marker positions. No new hidden
per-target label is used.

For repeatable letters with an intrinsic boundary, make each
letter consist of a **fixed number \(J\) of potential
first-crossing windows**, including their ordinary scan gaps
and immutable buffers. This number is preserved by every
replacement, so the complete-prefix parser also determines
the letter ordinal. This avoids a hidden original head
count. It does not require imposing a bound on stationary
gaps between reset signatures at every site.

The positive guard block synchronizes any two scanner
histories. Given the infinite stationary ergodic word, run
the scanner from the last prior synchronizing guard. Guards
have positive frequency, so this is an intrinsic stationary
ergodic scanner process almost surely. The scanned reset
frequency is positive, and the positive guarded good-mark
frequency is a subset of it. Starting at a finite left
boundary changes nothing after the first synchronizing
guard. Hence the stopping length of its \(J\)-th completed
window, plus its buffer, is \(\Theta(J)\) almost surely,
and the number of good marks is \(\Theta(J)\).

One may extract base letters at these intrinsic stopping
lengths rather than at deterministic head counts. The stop
event is determined by the finite complete prefix. Its
density relative to the raw product law on its particular
length is just the ordinary finite-word Q density times
the stop indicator. The stationary likelihood, energy,
whole-rank and log-contraction limits therefore apply
along these stopping lengths as well. Restrict to a
deterministic length range \([cJ,CJ]\), then take a finite
rank and compact cutoff at fixed \(J\). To choose bounded
end-product quantiles independently of large \(J\), use
the finite stationary prefix/suffix product sums at the
scanner's positive-frequency terminal events: the
proportion of bad terminal events with a large end sum is
arbitrarily small by ergodicity and the corresponding
stationary Palm quantile. Average the stopping index over
\([J_0,2J_0]\) and choose one with positive joint good-end
mass. The initial sums are ordinary stationary quantiles;
the whole-product good event holds with high probability
for all sufficiently large stopping indices. This is the
same fixed-quantile order as M3's fixed-length extraction.
A separate fixed ordinary separator/guard can be included
at each seam; its small fixed price is amortized by the
positive long-letter surplus. The resulting alphabet has
bounded but variable head count and a deterministic
window-count boundary.

## 4. Output and negative drift survive full window saturation

Take a fixed base compact word (or compact macro family)
with all ordinary M3 output-cutoff conditions. In particular,
write \(R_{\rm pre}\) for its absolute residual immediately
before the single terminal ordinary reset. Assume every
scored window is before that reset and fully enclosed.

Because a replacement preserves its exact outgoing budget,
the full \(R_{\rm pre}\) and the terminal reset are
unchanged. The original restriction to any common absolute
output slab is therefore exactly invariant, no matter how
many windows are saturated. A new high atom in a replacement
is greater than its own canonical outgoing budget, which
is at least the window's outgoing budget, itself at least
\(R_{\rm pre}\). So it remains a high atom under the same
global high/low cutoff. The shared low sum and final
buffered cutoff gap are unchanged. This is precisely
the physical high/low separation needed for old mixed-cell
ownership. There is no new ambiguous owner from the
changed local head count.

In particular one can choose the conventional **fixed-width**
preterminal \(-\log R_{\rm pre}\) slab by pigeonhole *after*
computing the prospective positive enhanced mass of the
concatenated compact letters. Its number of slabs is
\(O(D_{\max})\). Every locally saturated marked/foreign
fibre is contained wholly inside or wholly outside the
chosen slab, since its absolute output is unchanged.
The chosen slab therefore retains the already established
fibre bounds and future bonus consistency exactly. No
broad slab, extra compensating reservoir, or exponential
terminal spread payment is necessary. The ordinary last
reset with tiny relative residual, and the existing common
\(\xi\) haircut, have precisely their original M3 roles.

The local replacement has rank \(r+O(1)\), while the foreign
window already contains all \(r\) marked bulk atoms and the
pin. Thus the total rank increases by at most a constant,
not by \(O(N)\). Its total \(-\log R\) is **unchanged**.
Away from the thin perturbation strip its new nominal
energy is bounded by the old plus a constant: use the
intrinsic pin comparison, the new reset's uniform missing
prefix bill, and the then-good upstream bound. This gives
an \(O(1)\) increase in the log \(J\)- and \(b^*\)-products
per replacement. Because the immutable buffers have length
\(L_{\rm buf}\gg r\), even charging this constant at
every potential window has normalized cost \(O(1/L_{\rm buf})\).
For the thin intrinsic strip use the conservative fixed
\(F_{\rm mark}^{\max}\) charge and choose its stationary
probability sufficiently small after the rank is fixed.
These are negative-drift charges; they are not paid by
the tiny positive Hamming surplus.

The maximum head count of a modified fixed base family is
finite. Use the individual actual \(2^{-D}\) mandatory
halves in its signed lower book; where the M3 main haircut
uses \((1-\omega)^{2D}\), a common conservative choice at
the maximum \(D\) suffices. A variable-D macro is
intrinsically decoded at its common absolute cutoff:
all its high atoms exceed the shared buffered threshold,
all its lower continuation fits below it. Canonical heads
are then also intrinsically decoded inside that section.
Thus ascending generation cannot count the same target
twice by choosing another head count for this macro.
The exact renewal and signed book with variable D must
still be checked in the full physical theorem; the output
and cutoff issue itself no longer requires a simultaneous
head-count filter.

## 5. Compact fibres and arithmetic

At fixed finite base rank/length and compact coordinates,
split into intrinsic canonical incidence charts and strict
first-crossing charts. The local map to retained absolute
prefix, fixed \(E\), exact \(U\), and unchanged outside
coordinates is a coordinate projection after replacing one
additional atom coordinate by \(U\). Such an additional
atom always exists because \(E\) has sub-half total mass.
The new marked coordinates \((V',U)\) have nonsingular
triangular raw measure as in (2).

For every projected base fibre include the entire common
marked \(V'\)-interval and all siblings. This is a genuine
full-dimensional support, not a measure-zero equality
constraint: \(U\) varies over the projected base set.
At finite fine bins one uses the corresponding projected
nominal residual cells with strict clearance at \(q\)
and the outer cutoff. It is important not to thin new
marked siblings separately by a later arbitrary rectangle
selection. One can cover projections by sufficiently fine
common cells and include every sibling lift; the ordinary
strict cutoff margins absorb their small endpoint errors.
The output-only argument does not claim that arbitrary
angle trimming has this invariance.

## Conclusion

The fixed-head-count Mellin comparison can be repaired
with variable short/long clocks and extra log powers, but
this is unnecessary for the absolute output obstruction.
A first-crossing local residual clock has an arity-uniform
foreign final-density bound, admits a uniform four-head
marked lower on every same \(U\), and makes the outside
absolute coordinates, future output eligibility, and
single terminal buffer invariant under every substitution.
The fractional-pin proof's upper-only perturbation strip
is essential to the simplest exact-U form.

The separate angular preservation and inherited signed
inventory problems remain. In particular this note does
not turn the positive comparison (3) into a claimed
unconditional signed physical game theorem.
