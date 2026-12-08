# Prospective positive compounding and the remaining signed interface

This note takes the exact-U first-crossing clock as given. It separates
what can be compounded nominally from what the physical signed ledger
still has to guarantee.

## 1. Bounded backwards reward compounding

Fix a compact saturated alphabet of letters, a common template rank,
and conservative intrinsic prefix flags. All comparisons are with raw
nominal credited measures (or a verified common bin-stable scaling).
At a mark in a letter let \(k\) be the number of later active flags in
that letter. Put
\[
 B(k)=1+\min(G_0,\epsilon k),\qquad
 \Delta(k)=B(k+1)-B(k)\in[0,\epsilon].
\]
Use the future-in-letter factor \(B(k)\) and request the increment
\(\Delta(k)\) times the underlying positive reference. Multiply both
by all subsequent complete-letter boost factors. Telescoping the
additive requests inside the letter gives precisely \(B(\#\text{flags})\),
not a per-head uncontrolled exponential factor.

For every foreign branch at the current gate, the marked sibling
substitution preserves the absolute end \(U\), outside suffix
coordinates, and all subsequent local window geometries. The
conservative prefix proxy can decrease, so subsequent flags can
only be added, not removed. The future-in-letter factor and all
subsequent complete-letter factors therefore cannot decrease under
replacement. The positive conditional foreign upper divided by the
common marked lower is no worse than the previously proved raw
comparison. No ratio of products of future boosts has to be paid
in the wrong direction.

Within the standardized current sibling family the future factors
are common: the standardized siblings have the same rank proxy,
window output and outside suffix. Thus the common reference is
weighted by exactly its future factors. Its amplitude may differ
between different templates or outside contexts; the local
weighted-template theorem already allows this. The requested
relative gain can be uniformly small since the local fibre upper
ratio and tranche margins are uniform.

An exact-U invariant output slab cannot erase one sibling while
keeping the underlying foreign branch. A lower bound on the number
of flags is also monotone under replacement. Other beneficial
cuts must either be invariant (e.g. fixed previous conditions)
or retain all sibling lifts. In particular an exact head-count
or exact mark-count cut need not be upward closed. An arbitrary
new probability weighting can destroy the common reference even
if the support remains saturated.

Suppose a fixed positive fraction \(p_*\) of the baseline letter
sampling mass has at least \(c_*n\) active marks. With
\(\epsilon=G_0/(c_*n)\) that fraction attains the cap
\(1+G_0\), while each local request tends to zero as \(n\to\infty\).
Thus the nominal letter integral is amplified by at least
\(1+p_*G_0\). In a construction with a fixed bounded seam bill,
choose \(G_0\) to beat that bill, then choose a sufficiently long
letter to make the requests physically affordable. With fixed
letters the independent product enhances exponentially in the
number of letters. Exact U allows the usual later fixed-width
output slab to be chosen on this enhanced mass, losing a
polynomial factor only.

This is a positive-gross compounding calculation, not yet a
claim that the existing signed game realizes each local request.

## 2. The apparent selected-count obstruction is real for that proof

The local weighted Hamming potential theorem guarantees an
aggregate gain, not per-bin formal winner counts. The existing M3
mixed charge has prefix attenuation \(G_{1:h-1}\). If all Hamming
treated rows are credited with count cap one instead of their
ordinary coupon \(\chi\), write
\(\widetilde g_h/g_h\) for the resulting factor in head \(h\).
After dividing the mixed bill by the ordinary positive gross,
its term at first omitted head \(h\) is the original suffix
product term times
\[
                 \prod_{v<h}\widetilde g_v/g_v.
\]
For \(h\) close to the terminal reset, this prefix enlargement
is not damped by the negative **suffix** drift. It can be
exponential in the number of letters. The small positive gain
does not automatically pay it.

Nor can the aggregate local gain be trimmed to a nominal
per-class cap without another result. For an exact abstract
example take two \(m\)-slot classes of weights 2 and 1, both
ordinary coupon \(1/2\). Crediting all high and no low slots
earns \(2m>3m/2\), an aggregate strict gain. Trimming each class
to \((1/2+\varepsilon)m\) leaves at most
\((1+2\varepsilon)m<3m/2\) for \(\varepsilon<1/4\).
The same example works with coupons close to one by choosing
a proportionally smaller low deficit. This is not a counterexample
to the specific physical Hamming strategy; it disproves the
inference from its stated aggregate conclusion alone.

## 3. Prebooked future mixed fees can be uniformly small in every slot

The actual M3 proof has an alternative to selected-count exchange:
its **backward signed prebooking** induction, explicitly given in
`round-05-cutoff-game.md` after the signed mandatory suffix draft.
At a prefix before head \(j\), prebook the deterministic future
mixed charges on each raw target, rather than weighting actual
selected rows only after the fact.

For that target use the notation
\[
 R_h=\prod_{v\le h}u_v,\quad A=XR_D,\quad z_0=E/(WA),\quad
 b_h=2^{r_h}u_h/g_h.
\]
Its ordinary prospective main at prefix \(j\) is
\(2^{-(D-j+1)}W G_{j:D}\). The mixed charge at first omitted
head \(h\ge j\), before normalizing, is at most
\[
 2^{-(D-j+1)} \frac{KE}{t_h XR_{h-1}}\,
 G_{j:h-1}(2^{r_h}-1)2^{\sum_{v>h}r_v}.
\]
Summing and dividing by that prospective main gives exactly
\[
 K z_0
 \sum_{h\ge j}
   \frac{(2^{r_h}-1)u_h}{t_hg_h}
       \prod_{v>h}b_v
 \ \le\ K z_0 T_D.                                      \tag{1}
\]
This is a per-target uniform ratio, hence after summing any
ordinary slot's incident target weights it remains valid
regardless of the substrate's very rare marked preparation.
There is no division by the probability of a mark.

On the fixed compact letter alphabet the end-sums and whole
products have the established uniform negative drift bounds.
The ordinary terminal reset \(v\in[\beta,2\beta]\) gives
\(T_D\le C_{\rm letter}\beta\). Including the common positive
haircut (at the maximum head count), the ratio in (1) can
increase by at most \(1/\xi\); future Hamming boost factors
are at least one and can only improve this bound. With
\(z_0\le M_0/\xi,\ \beta=b_0\xi^2\), the relative future
prebooked mixed fee is at most
\[
                         K C_{\rm letter} M_0 b_0.
\]
Choose \(b_0\) after the fixed alphabet and debt cap, arbitrarily
small compared with the local common relative tranche margin.
Its terminal tilted price is only a fixed multiplicative
constant \(b_0^{1-c}\).

Consequently let \(w_v\) be positive prospective gross at a
Hamming slot (including downstream requested boosts), and
\(d_v^{\rm pre}\) its deterministic future prebooked mixed
liability. Then uniformly, even in every very small prepared
mark class,
\[
      0\le d_v^{\rm pre}\le\eta w_v,\qquad
      (1-\eta) w_v\le w_v-d_v^{\rm pre}\le w_v.             \tag{2}
\]
The strict high/low thresholds and common relative amplitude
persist under (2) if \(\eta\) is smaller than their fixed
margin. The Hamming theorem on these net weights can therefore
still pay the ordinary signed coupon and a fixed positive
fraction of its original gain. Choose the requested
\(\epsilon\) below that fraction. In the backwards
prebooking induction this discounts the future mixed fee by
the same \(\chi\) as the positive ordinary main, just as the
ordinary signed theorem does. The prospective boost is an
additional credit, not a multiplier on the negative fee.

This avoids replacing the mixed prefix coupon by one and
does **not** use a false per-bin occupancy conclusion. The
argument presumes the actual Hamming positive reservoir and
its physical chronology on the net prospective row are valid.
The existing M3 formula already treats actual previously
incurred, nonuniform old bans separately from these deterministic
future fees.

## 4. Inherited nonuniform bans: exact deletion interface

Uniform (2) is about the future prebooked fees, not arbitrary
unavailable identities inherited from earlier physical rows.
An inherited high-only ban can delete all of a rare common
marked fibre even when its gross positive reference was large
relative to other marked fibres. One cannot apply the
weighted Hamming proof to ghost donors.

Here is the useful local deletion price. In the Hamming
potential, remove an unavailable required vertex \(v\) and
all still tested incident edges. With maximum tested degree
\(D_g\), the loss of initial raw potential is at most \(D_g\).
The scaled price \(\lambda_g D_g\) is bounded by a fixed
multiple of the required vertex's gross weight \(w_v\),
from the common tranche lower bound. Thus
\[
       \text{lost ordinary reference plus potential}
                      \le (1+C)w_v                        \tag{3}
\]
per deleted required vertex. This is an additive loss
bound and is valid for arbitrary correlations in which
vertices are deleted.

A deleted complete ancestor row already loses all its
descendant prospective boosts; those are included in the
row's gross value. A deleted partial marked label can
remove many current-window slots, but all its affected
required slots lie in its own finite replaceable window.
Summing (3) over those incident slots gives a fixed
alphabet-dependent increase in the price of that high
label, provided every destroyed edge is charged to an
actually deleted required vertex or a separately paid
guard defect. The finite maximum number of slot incidences
is sufficient: this enlarges the bounded per-head
coefficient in the large-end \(S_D\) sum rather than
multiplying every later letter. Future boost factors in
these prospective row prices also occur in the denominator
of the enhanced main, so there is no product of all future
boosts in the wrong direction.

The physical qualification in the previous paragraph
matters. A blocked donor union need not itself be one
of its required vertices. In an abstract donor testing
two singletons \(\{a\},\{b\}\), an earlier prohibited
compound generator \(\{a,b\}\) can invalidate the whole
donor without deleting either singleton. A price book
charging only targets containing an individually deleted
required singleton cannot charge that edge loss. This is
not a counterexample to a complete old mixed/affine guard
theorem, but it shows why the incidence/routing hypothesis
cannot be inferred from the positive common fibre or
from an ordinary deleted-terminal price alone.

To complete the full signed macro proof, verify for the
actual guarded Hamming donor family one of:

1. every prior physical exclusion of a donor is already
   covered by its paid guard error, or deletes at least one
   required vertex, so (3) prices it before local play;
2. a separate weighted conditional bound for all
   uncharged blocked donors, small enough to pay out of
   the common positive initial potential.

Then (2) handles prebooked future mixed fees, (3) handles
arbitrary inherited exclusions, and the positive backward
boost computation of §1 can run with the M3 restart
ledger rather than inventing an independent lower-debt
machine. Without this physical deletion interface, the
remaining nonuniform inherited signed book is not proved
by either nominal saturation or the local weighted
potential result.
