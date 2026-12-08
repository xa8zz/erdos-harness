# From profitable full prime/dimer clone pressure to the two starter lengths

Let \(P_{12}(c)\) be the ideal **before-half** pressure on canonical
one- and two-prime heads, with the full integer product clone
capacity at each exterior support, as in M2 `f726f6b`, `b5b4580`.
There is no requirement that pairs be four heads apart here.
The claim is the implication
\[
  0<c\le .61,\quad P_{12}(c)>2
   \quad\Longrightarrow\quad
   L_i(n)\gg n/(\log n)^{c-\epsilon}\quad (i=1,2)
\]
for some \(\epsilon>0\). Equivalently the upper endpoint for the
game exponent is no greater than the crossing of this *specified*
static pressure in the range in question. M1's independent directed
sign `46550c9` now makes the corollary numerical:
\[
       L_i(n)\gg n/(\log n)^{121/200-\epsilon},\qquad i=1,2.
\]
We replayed its retained witness from a clean export: at `.605`,
`multi_dimer.py` gives log surplus \(100827509059/10^{14}>0\)
and before-half pressure \(200201655018118/10^{14}>2\), including
all exterior subsets. Its stationary dimer frequency is just over
3%. This is not an all-rank identification or an equality with
Shortener's optimal strategy. The same physical implication applies
to a fixed bounded-rank compact word witness if its stated angular
and end drifts hold. Below, rank two gets these drifts for free.

## Analytic restartable words for the full offer

Use the raw prime and dimer measures \(d\mu\) in
`round-06-composite-sewing.md`; \(r=1,2\). Write \(g_h^*\) for the
product of the ideal exterior coupons with smallest present atom
in head \(h\). The complete prefix is fixed, not cloneable: every
atom in it exceeds its remaining budget. At any ordinary exterior
support one chooses a feasible integer vector \(k\) maximizing
\(b=\prod k_i\) and offers \(b/(1+b)\), once.

M2's bounded-rank cut estimate `b5b4580` bounds the total negative
log cost of extra ideal coupons across **any cut** by \(C_r<\infty\),
independent of the two lengths. In brief, the first incomplete
head releases normalized slack \(\ge2^{-r}\). Splitting this
slack among the coordinates of a \(k\)-subset bounds \(1/b\)
by \((k2^r)^k\) times the product of their logs. The elementary
sums of the rank-\(r\) halving majorant decay like
\(2^{-k^2/(2r)+O_r(k+\log k)}\). Marking any coordinate past the
cut therefore costs \(O_r(\text{relative tail mass})\) per parent;
these relative masses sum geometrically over earlier parents.
Deleting cross coupons also shows submultiplicativity.

If \(P_{12}(c)>2\), a sufficiently long finite word of length
\(m\) has raw integrated ideal mass above \(2^m e^{2\eta m+C_2'}\)
for some \(\eta>0\), \(C_2'\) the rank-two cut constant. Restrict
to a finite union of compact interior word boxes retaining this
strict gain (decrease \(\eta\) if necessary). Give each box weight
proportional to a lower step density of its full finite measure
times its volume, sampling uniformly inside. Independently join
words; the bounded cut bill leaves positive log likelihood
surplus per head after mandatory halves. Randomizing the phase
of this periodic word law gives a stationary ergodic source;
one can instead keep whole periods and then average over the
phase in the ensuing sums. End partial periods cost only a fixed
amount. This is a probability measure for estimating raw volume,
not the opponent's law.

In fact all such positive-surplus stationary witnesses have the
two strong negative drifts needed here. For \(C^*=2^r u/g^*\)
and \(J=3^r u\), the entropy inequality against the product raw
measure gives
\[
 \eta+\mathbb E\log C^*\le\log\int(2^ru/2)\,d\mu,\qquad
 \eta+\mathbb E\log J\le\log\int(3^ru/2)\,d\mu .
\]
On \(m'\) heads, add the corresponding sum of log multipliers to
the log raw/auxiliary likelihood including the ideal coupons and
halves, and apply Jensen. The \(C^*\) factors cancel the coupons;
for \(J\) discard their product \(\le1\). Infinite-past versus
finite-start ideal coupons differ by at most one bounded cut
cost. Divide by \(m'\) and let it grow.

`check_full_menu_drift.py` gives the directed bounds, simultaneously
for \(c\le.61\),
\[
  \int(2^r u/2)\,d\mu\le561366432878/10^{12}<.57,\quad
  \int(3^r u/2)\,d\mu\le1912292680980/(2\cdot10^{12})<.96 .
\]
It upper-bounds \(u^{1-c}\) by \(u^{3/8}\) and evaluates upper
rectangles by integer eighth roots. In a pair shape integral use
its interval width divided by the minimum \(ab\), attained at its
outer endpoint. Up to \(u=1/4\) this is \((1/2)(1/2-u)\); after
that it is \(u(1-2u)\), decreasing. The same drifts apply after
any restriction of positive raw surplus; \(A^*=2^r u\le J\).

As in `round-06-composite-sewing.md`, extract fixed long profitable
compact baseline words with exponentially contracting whole products
of \(J,A^*,C^*\), fixed forward/backward product-sum quantiles and
bounded conditional split densities. Use ergodicity, then finite
rectangles. The ideal cut cost remains bounded at their new seams.
Thus arbitrary concatenations have uniform product contraction
across full baseline letters, apart from two bounded partial
letters. Append a single tiny ordinary reset only at the end of
a long macro. Across multiple macros these resets only improve the
\(A^*\)- and \(J\)-tails; there are always full baseline letters
between resets. Global affine squares below remove any need for
an additional \(\mathbb E[2^r\sqrt u]<1\) assumption.

## Genuine skinny and genuine near offers

Keep the complete-head drafts, genuine old mixed dyadic cells,
actual low ban prices and shared ordinary-footprint frontier of
`f027d8d`. A missing atom releases at least a quarter of the
first incomplete head budget \(Y_h\). Use the old aligned,
single-smallest-pivot, one-hole **ordinary** far service when
\(Y_h/s_{\min}>C\); in a proper high near support choose a maximum
feasible multiaxis vector subject to the band restriction below.
Here the physical support determines its peeled prefix and \(Y_h\).
The near capacity and number of variable axes are bounded by a
fixed \(K=O(C)\). The lost ideal log price of replacing far masks
at one pivot tends uniformly to zero: both the one-axis dyadic
loss and the ideal loss are at most \(O(s_{\min}/Y_h)\) per mask
by its released slack. The number per first omission is bounded
by a constant times the product of \(2^{r_v}\) up to the pivot.
Long spans therefore have a geometrically small \(A^*\) tail
on these baseline words; for bounded spans use \(O(1/C)\) on
each far mask. Take \(C\) to preserve the strict word surplus and
end contraction.

Partition **absolute prime log sizes** permanently into bands
\([e^{jL},e^{(j+1)L})\), by fine-bin label, not by macro. Permit
only a single band among the repeated axes of one genuine vector
or virtual carrier. A single repeated axis is always available.
All logs of a near support lie within factor \(C\) of its minimum.
Thus a lost ideal near choice has minimum within distance
\(\log C+o(1)\) on log-log scale of a band boundary. Every such
boundary has \(O_C(1)\) nearby head indices: head budgets halve
at each step, and an atom is at least \(1/4\) of its head budget.
There are \(O_C(1)\) near masks per pivot. On any interval of
\(m'\) preterminal compact heads, total lost log price is
\(O_C(1)+O_{C,\rm boxes}(m'/L)\), uniformly in the entering
absolute scale. Use the bounded compact head increments here;
the final reset pivot is comparable to its entering budget and
can cost another fixed constant. The estimate does not require
a favorable band shift or a common scale phase at restarts.
Take \(L\) large. This preserves positive log surplus and
geometric end-product decay with at most a fixed prefactor on
partial intervals. A particular letter at a band edge need not
itself contract. Use the worst allowed price for a pivot whose
bin lies within the boundary strip, so tiny shell exchanges do
not switch a claimed coupon.

## The global unscored guards, including old low contexts

Use the **same** affine packet construction, one immutable
template per fine bin, everywhere on the board. Set \(q\) to a
power of two of order \((\log n)^a\), with \(a\) large enough
that \(2^{\#\text{all earlier atoms}}/q=o(1)\): there are at most
\((2/\log2)\log\log n+O_D(1)\) atoms. Retain bins with
\(m_i\gg q^2+(\log n)^B\) for the fixed entropy needs, trimming
to whole squares. This costs \(o(1)\) reciprocal mass as in the
prior fine-bin estimates. In **every** proper high or mixed
ordinary footprint, including the top-prime prephase, install
all bounded one-band repeat signatures for projected future
offers. This includes a formerly low, nonminimum repeated bin
with still smaller singleton labels. Repeated-axis defects are
not additional old \(P_i\) skinny liabilities.

A signature chooses its packet sizes and a packet on each
repeated axis. A physical generator with two names in a bin
labels their unique affine line/channel and at most one packet
if it lies inside one. Different-band repeats cannot harm one
admitted carrier. For a nonempty repeat signature in a band
with upper scale \(s_B\), call its old footprint **remote** iff
the actual peeled first-omission budget \(Y_h>C_2s_B\), otherwise
**intermediate**. Take \(C_2\gg K^2\) later. All surviving
nonsingleton projections of a future donor know the very same
band. A strict subprojection retaining a repeat can only remove
complete prefixes, increasing \(Y_h\); hence remoteness is
downward closed. More strongly, for a fixed future donor, all
remote omission nodes precede all intermediate ones. Within
a node all such signatures have the same remote/intermediate
classification. This is the reason for the bands: separate
axis-dependent cutoffs do not imply that chronological fact.

**Remote physical union.** Vary only the *smallest repeated*
axis \(j\). Fix every ordinary label and all other full packets.
On each affine line of \(j\) group consecutive disjoint size-\(k_j\)
packets at aligned dyadic width: largest power of two fitting
the full actual physical remaining capacity in packets, truncated
by the line (allow its aligned final segment). Take the union of
eligible packets in that one group, with the other factors fixed.
Never take a union of Cartesian tuples along two variable axes.
The extra fixed packet labels use \(O(K^2 s_B)\) log, whereas
the missing head releases at least \(Y_h/4\). Thus capacity in
this variable is \(\gg_K Y_h/s_j\), subject to line length.

A full remote hit identifies its other packets and line. Inside
a virgin group omit one attacked constituent and claim the rest;
if the attack crosses its groups it cannot hurt one group there.
On a proper projection a divisor taking at most one variable
label lies inside one individually eligible tuple. If it takes
several variable labels, \(j\) stays its smallest repeated axis.
Removing other fixed factors can only increase its old aligned
width. All its attacking packets in the current group lay together
in the previously served coarser group if individually eligible.
This is the actual union heredity, including cross-packet pairs,
not an inferred rectangular hole. If a shadow or ordinary corner
was excluded, charge that earlier obstruction, not a second new
hole. A repeated generator missing an older completed head has
this same already-closed projection; only a generator containing
the full endpoint may enter its one lower authority.

For a fixed concrete set \(f\) of the ordinary labels outside the
repeat set \(T\), the entire remote packet cube has size
\(\asymp_K m_Tq^{|T|}\), \(m_T=\prod_{i\in T}m_i\). Relative
to its whole size, the total new remote holes are
\(O_K(s_j/Y_h+1/q)\): one per variable group and the last piece
per line. Same-footprint premature hits can also cost \(O_K(1/q)\)
on this **cube**, not necessarily at fixed other packets. On a
premature \(T\) hit advance one required proper-signature job
of its \(f\)-slice (including an actual original cell where
needed). The total distinct work with \(T'\subsetneq T\) in
that slice is \(O_K(m_Tq^{|T|-1})\). A below-signature hit cannot
simultaneously demand a response to a higher-signature union:
if it retains the variable axis its settled coarse group handles
it, otherwise it divides an individual candidate. At a remote
footprint the true skinny base is mixed or one-axis far, never
a genuine multiaxis near draft. On a targeted original-cell hit
use the actual ordinary reply and its attacking skinny. All
same-band lower far signatures needed for a crossing union are
settled in increasing repeat inclusion in its closure. Unrelated
slices may interleave.

If the whole ordinary footprint is still inactive, record one
attacking ordinary corner and use the usual strict cheaper-frontier
charge. Added productive slots per supported original skinny are
\((\log n)^{O_K(1)}\): each named label has \(O(q)\) packets per
channel and there are \(O((\log\log n)^K)\) bounded signatures.
Thus even across old low supports the original \(Y_{\min}^{o(1)}\)
raw census remains valid. Genuinely unused all-ghost slots need
no real turns.

**Remote sum for a future near box.** First count raw packet
tuples with all corners in any desired \(\delta\)-dense viable
ordinary set. To lift a projected remote deficit, condition on
the chosen packets outside its repeat set, including any of
their boundedly many retained *individual* endpoint choices.
The remaining whole varying cube is exactly the \(f,T\) cube
above. No fixed-other-packet conditional estimate is needed.
Sum its new holes over concrete submasks of this one target,
not all possible ancestors in the game. Per first omitted head
\(h\), the bound is \(O_K(2^{\#\text{atoms between}}s_j/Y_h)\)
plus the line/early term, which in total is
\(O_K(2^{\#\text{earlier atoms}}/q)=o(1)\).
Here \(s_j\le C s_{\min}\) for the final donor. For short spans,
remoteness supplies \(s_j/Y_h<1/C_2\) even over a very tiny
terminal reset. Long spans have the uniform geometric \(A^*\)
tail across baseline letters and macro seams. The outermost
ordinary prime has even larger omitted slack and its own mixed
overlays. Consequently choose \(C_2\) so the **total** remote
defect is smaller than one quarter of the raw positive affine
box density. This is before any intermediate factors are paid.

**Intermediate physical rows.** Apply M1 `2469097` and
`round-07-joint-shadow.md` on each intermediate ordinary
footprint/band, with all its width-one signatures and concrete
rows running the joint low-codegree draft. The band's finite
width makes the number of relevant intermediate nodes/masks
finite, independently of macro length: \(Y_h/s_{\min}\le
C_2 e^L C\). Even for extremely large fixed constants this is
not a power of \(n\). Different needed ordinary footprints of
the target are in settled order by its signed subset gaps and
proper-head separation; same footprint same-signature overlaps
are handled *jointly*, not by multiplying independent row
halves. Test each future external packet section against all
ordinary live sets and actual frozen previous status predicates.
The number of prospective contexts contributes at most a fixed
power of \(\log n\) to log test count, absorbed by the fine-bin
cutoff. The stopped-time draft and concrete-skinny test deletion
allow ordinary play to run concurrently. With \(q\to\infty\),
some true full \(b\)-corner donor remains in every top set, even
after the finite \(2^{-O(1)}\) intermediate factors.

## Signed cash, angular clearance, and the integer game

Every genuine near decision therefore earns \(\chi=b/(1+b)\)
on its current signed slot grid up to
\(O_K((\delta m_A+b)\max^+)\), \(A\) now its repeated axes.
The \(\chi\) factor can still be booked at the smallest present
atom for indexing \(g_h\). Fund this *multi-axis* top-set error
at the introduction of the **largest repeated atom**. Immediately
before its far filter or ban clearance, no earlier scored high
predicate sees *any* of the repeated variables: a previous near
predicate containing one would already have residual budget
\(\le C\) times its log; earlier far filters use only larger
identities. Exchange all the repeated labels through their
original bins on the saved prefilter/pre-ban inventory. The
round-05 voucher proof now bounds \(m_A\max^+\) by that
slice's gross discounted terminal inventory, with bounded shell
expansions. The near cone bounds the number of intervening
discounts and the number of such vouchers per atom by constants
depending only on \(C\) and the compact menu. Release them
irrevocably in terminal units including all subsequent positive
haircuts; do not re-discount or reassign old ghosts. Choose
\(\omega\) below the surviving per-head surplus first, then
\(\delta\) for these liabilities, then \(C_2\) and the global
affine reserve. The raw far cap and all prospective debits keep
the *undiminished* \(G\).

No other cash term changes from `f027d8d`: real mixed slots
still choose their low minimum, and exchanging it preserves
every scored high predicate, including a multiaxis choice.
Mandatory drafts are once per full canonical tuple. The old
\(Q_i\) multiplier remains \(2^{B-D}\); a high-only ban at
head \(h\) costs \(2^{-D}WG_{h+1:D}\). Thus use the same two
end-product bounds with \(b_h=2^{r_h}u_h/g_h\), common
\(\xi=(1-\omega)^{2D}\), and cap \(M_0/\xi\). Body products
contract and end sums are bounded as just proved. The last
ordinary reset \(v\asymp b_0\xi^2\) makes \(\kappa<\xi/4\),
at tilted cost \(\asymp\xi^{2(1-c)}\). Reject \(a-b\) swap
resonances by the uniform \(J\)-tail and bounded conditional
shape density before the shrink-slab pigeonhole, exactly as in
the composite sewing. All other first signed differences
dominate the residual by the compact \(t_h-u_h\) gap.

The band-edge loss bound is a **uniform lower factor relative
to the same compact sampling law** at every entering absolute
scale. For a fixed eventual large macro, one can pessimistically
charge the worst band penalties in the positive likelihood
estimate uniformly, leaving a common good probability law for
the angular rejection and one shrink slab. The gross relative
loss for the purchasing menu was bounded by the number of
flagged heads in the full word, not an assumption of independent
band phases. All actual near/capacity choices are based on the
nominal fine-bin indices; the pressure estimates apply uniformly
to any choices in these bins. Equivalently intersect the local
boxes at the **entering scale** with the finite set of boundary
strips and use the conservative flagged prices there. Their count
per fixed macro is bounded and they do not change the uniform
Mertens lower sums or shell estimates.

Finally \(e^{\eta'D}\xi^{1+2(1-c)}/O(D)>1\) for sufficiently
small \(\omega\) and one fixed large \(D\). The same ascending
Jacobian \(du/[u(1-u)]\) or \(du\,da/(uab)\), bounded increments,
Mertens renewal, top prime and endpoint bridge as `f027d8d`
give the stated strict two-starter implication. No certified
numerical value is used in the general implication; `46550c9` is
used only for its stated strict `.605` corollary.
