# A weighted Hamming burst despite expensive preemptive strikes

**Band theorem, not a strict minimax exponent.** Consider one
same-cost physical band with a fixed positive-density clean product
stock, all its required cheaper projections protected. Suppose its
individual ordinary after-stakes are frozen and the \(Q\) designated
corners on each clean donor are in \([a,A]\), \(a>0\), after a common
normalization. They have the same dedicated box cap \(B\), and
\[
                     Q>B(1+\log(A/a)).
\]
Then a fixed positive bonus over the separate dedicated coupons is
available, for arbitrarily small **fixed** input stock density.
In particular no inequality comparing that density to the *incidence
of all above-threshold vertices* is necessary. The other ordinary
types may have unrelated weights. As usual the local box/rounding
errors have to be made smaller than the resulting fixed bonus.

Here are the operational assumptions. A dedicated type \(j\) has
cap \(b_j\), \(\beta_j=b_j/(1+b_j)\), and a legal all-viable
box in any fixed positive-density subset at settlement, using its
fixed allowed packet family. Its box credits the \(b_j\) selected
slots of its own type; irrelevant down collateral can be ignored
formally. A singleton anchor can always be taken. The all-subset
test applies also to *P-down* proposed fallback corners with their
actual remaining S blockers, not only to virgin slots. Every
same-band S generator blocking a donor is on its list: below
we write the list as the \(Q\) marked slots, with no hidden
unpriced blocker. Additional listed blockers of bounded degree
can be included in the same high/low gap construction only if
the required no-gray condition is imposed on them too. Previously
prepared lower and sparse direct higher-strike errors have their
ordinary frontier accounting. The physical router must permit
the indicated ordinary replies; this theorem does not override a
mandatory response on a *different* mixed physical queue.

Write \(P_0\) for the original donor count, \(M\) for the narrowest
comparable designated marginal inventory, and \(D_1=O(P_0/M)\)
for maximum raw vertex degree. Distinct compatible same-band
vertices have pair codegree \(o(D_1)\), with the sum of the
maximum codegree over all relevant vertices settled in the
phase \(o(P_0)\). Full product stock in finitely many fixed
Hamming pools gives these estimates even after arbitrary thinning
of its donor edges. There are at most \(O(1)\) new formally
credited or spoiled designated corners per move. All little-oh
errors refer to the ambient board size tending to infinity after
the geometry, density, weight-range constants and rounding are
fixed. Normalize the unit of physical value so that the marked
range is \([a,A]\); the bonus is then \(\gg M\), with a possibly
very small constant.

## Make a genuine empty price gap for the tested donors

For one donor put \(F(s)=\sum_{w_i\le s}w_i\). Then
\[
              Q=\frac{F(A)}A+\int_a^A\frac{F(s)}{s^2}\,ds .
\]
Thus for some \(s\) one has \(F(s)/s\ge
Q/(1+\log(A/a))>B\), with uniform strict margin. Move \(s\)
slightly upwards within that margin. A sufficiently fine
**fixed** geometric threshold grid has more than \(Q\) disjoint
short neighborhoods in this permitted interval, so at least one
contains no donor weight. For fixed \(g,\delta>0\), \(g<\delta\),
the resulting threshold \(\tau\) has all its donor weights either
\[
 w\le(1-g)\tau\quad\hbox{or}\quad w\ge(1+g)\tau,\qquad
       \sum_{\rm low}w\ge(1+\delta)B\tau .
\]
For precision take \(d=Q/[B(1+\log(A/a))]-1\), choose
\(0<\delta<\min(d/10,1/10)\), and use a grid fine enough to fit
\(Q+1\) disjoint neighborhoods in
\([(1+2\delta)s,(1+3\delta)s]\). Take \(g\) below their relative
halfwidth and below \(\delta/2\). Then the previous low sum is
retained and exceeds \((1+\delta)B\tau\).
The grid reaches slightly above \(A\). Finite pigeonhole selects
one threshold for a fixed positive fraction \(\mathcal F\) of
the entering edges. The identities of the low signatures on
different donors need not be the same.

## Service expensive strikes without paying their incidence

For each vertex put \(z(v)=\beta_jw(v)\), and denote
\(\beta_B=B/(B+1)\). First clear all globally expensive vertices
with \(z>\beta_B(1+g/2)\tau\). In \(\mathcal F\) these are precisely
the high required vertices. Keep the raw potential
\[
 \Phi=\sum_{\substack{e\in\mathcal F\\e\cap S=\varnothing}}
                    2^{-|H_e\cap U|},
\]
where \(H_e\) are the expensive required blockers, \(U\) is
unclaimed, and unearned P collateral may stay formally unclaimed.
Initially \(\Phi_0\ge2^{-Q}|\mathcal F|\). Write \(h(v)\)
for the gain in \(\Phi\) on taking an expensive \(v\).

P chooses an expensive anchor maximizing
\[
                         J(v)=z(v)+\lambda h(v).
\]
Take a full box through it in its rounded \(w\)-class if available;
otherwise take the anchor alone. Define ordinary surplus by
charging each P-credited \(v\) a gain \((1-\beta_j)w(v)\)
and each S-hit \(v\) a loss \(z(v)\). A full box gains at least
\(z(v)\) less rounding, and the potential gain is at least \(h(v)\).
The next expensive S strike costs at most its previous \(J\) plus
\(\lambda\) times the summed pair codegrees of the acquired
corners with that strike. Indeed only edges containing both
can have increased its marginal; each edge contribution is at
most one. An unpaired initial S move costs only one maximum.

An S strike outside the expensive class which harms a tested
edge is **below the donor gap**:
\(z(v)\le\beta_B(1-g)\tau\). Its raw loss is at most \(D_1\),
whereas the expensive ordinary reply gains at least
\(\beta_B(1+g/2)\tau\) before errors. Thus \(\lambda D_1\le
g\beta_B\tau/2\) pays this preemption also. A gray strike not on
any tested donor has raw loss zero. An S pass is harmless.
All unrelated expensive types can use this rule with \(h=0\);
their numerical heights never enter \(Q>B(1+\log(A/a))\).
One still needs their usual aggregate rounding and packet accounting,
not a fictitious uniform bound on errors from an unbounded stake.

For each fixed price bucket the union of anchor singletons used
because no full same-bucket box was available is small. Otherwise
the settled all-subset test gives one unblocked allowed box all of
whose corners were such singleton fallbacks. At its first fallback
the other corners had not yet been credited, no S blocker of the
box existed, and its already settled proper guards were available.
That box should have been taken. The loss per failed positive
anchor is at most its ordinary \(z\); aggregate over finitely
many normalized buckets using the arbitrarily small full-box
density tolerance. This argument uses **actual** legal searches;
an arbitrary shrinking algorithmic whitelist does not suffice.
Small rounding and fallback expense, together with the codegree
estimate, gives at the end of the expensive phase
\[
           \mathrm{surplus}_{\rm high}+\lambda\Phi_1
                    \ \ge\ \lambda\Phi_0-\mathrm{errors}.
\]
High boxes incidentally downing a required low corner need not
credit it yet. A down corner is available to be formally credited
on the eventual burst, once only.

At this time \(\Phi_1\) counts surviving edges with every high
blocker P-down and every low one formally available. A joint move
on one of them gains at least \((1+\delta)\beta_B\tau\) in
ordinary surplus before S. No remaining S ordinary strike costs
more than \((1+g/2)\beta_B\tau\). One burst round retires at
most \(C D_1\) tested edges for a geometry constant \(C\), so
there are at least \(\Phi_1/(CD_1)-o(M)-1\) such rounds.
Choose also \(\lambda CD_1\le(\delta-g/2)\beta_B\tau\).
The bursts pay \(\lambda\Phi_1\) up to frontier errors, even
if very little of the original stock remained. Ordinary dedicated
cleanup earns its coupons on the rest. The final extra is at
least \(\lambda\Phi_0-\mathrm{errors}\), strictly positive on
the \(M\) scale. There is no need both to preserve a prescribed
heavy stock and to earn the ordinary surplus: S destruction of
it has already been paid for. An initially S-moving starter
changes only a bounded opening error.

## Paying the cheaper frozen layers as well

There is an alternative pairing particularly convenient before
the burst. For a frozen layer, classify vertices by ordinary type,
clone cap and rounded signed after-weight. On an S strike in a
class, answer *in that same class* with its greatest raw-edge
marginal anchor, then a full same-class box through it if possible,
else the singleton. At most one S strike per class is unmatched.
Ordinary ownership in that class is at least \(\beta_j\) of
its size minus its fallback count and a bounded endpoint error.
If a signed formal occupancy is needed, trim the P vertices to
at most \(\lceil\beta_j m\rceil\) out of \(m\) total. Both
signs now receive their rounded baseline up to the same errors.
Independent uniform trimming per class retains an expected
fixed fraction of the all-P edges: a tested full donor has at
most one vertex of each type, and every P vertex is retained
with probability at least \(\beta_j\). Some deterministic trim
achieves that count. This is not a claim of simultaneous flat
conditional occupancy on every untracked future fiber.

To verify the raw count, pair a later S strike in a class with
the anchor P chose at the *previous* response of that class.
The later vertex was available at that earlier choice; its
then marginal was no larger than the anchor gain. Its marginal
can subsequently increase only via P acquisitions in edges
containing both vertices. Such intervals are disjoint within
each class. Hence the total defect is bounded by initial
maximum degrees per class, plus the sum of compatible pair
codegrees per acquisition and class. For finitely many classes
and the product stock this is \(o(P_0)\). One can use
polylogarithmically many classes only with the corresponding
local sum still \(o(P_0)\). This preserves a positive raw
stock as well as the signed ordinary coupons under the stated
frozen-layer and physical routing hypotheses.

## Where freezing comes from and what is still missing

Distinct same-cost ordinary supports in one terminal can in
principle make each other's after-stakes change when settled.
For a *fixed finite* absolutely continuous family of high
profiles one can exclude all normalized within-terminal subset
sum differences of size at most \(4e\), where \(e>0\) is
arbitrarily small after the geometry is fixed. Nonidentical
subset sums are distinct almost everywhere; on a fixed-sum
slice the all-equal nonzero coefficient vector cannot give
zero. The excluded measure tends to zero by dominated convergence.
An individual marked root patch is full dimensional too: its
correlations are in a common *donor across different targets*.
Within any cost slice of width \(e\), a retained positive tag
is then incident to at most one current ordinary slot; while
settling that slice its positive after-contribution is frozen.
This elementary observation neither proves uniform retention
after arbitrary conditioning on outer data nor separates a
low mixed physical response by itself.

For an actual nonnegative expense \(E\) in a single marked
decision the conservative ghost starts at \(\beta W-E\), not
\(\beta(W-E)\). Going from pending to P changes it to \(W-E\),
with gain \((1-\beta)W\); S extinguishes the whole branch
with loss at most \(\beta W\). Thus one may in principle expose
nonnegative gross to the lemma, provided all the *full* inherited
expense is budgeted in the restart proof. The uniform comparison
of the actual conditional positive gross on the \(Q\) corners,
the opening of all their guards from the empty whole board, and
the seam-safe positive-pressure closure are separate conditions.
This note does not assert that the full game satisfies those
conditions.
