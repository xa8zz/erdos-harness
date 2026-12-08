# Common-fibre extraction and the substitution-closure interface

This note separates a positive finite-letter extraction from the remaining
common-output and angular restrictions in the physical M3 macro. It also
audits the proposed standardized-window substitution closure. It is not a
new minimax exponent.

## 1. Record clocks give uniform good-cut prefix and suffix banks

Work at the unrestricted ideal clone crossing with the after-half
partitions \(Z_n\), so \(Z_n\ge1\), \(Z_{n+m}\le Z_n Z_m\), and
\(\log Z_n=o(n)\). There is a fixed \(A<\infty\) with
\(Z_{n+1}\le A Z_n\) by prepending one root and dropping cross prices.
Choose any small \(\delta>0\), and call \(n\) a record when
\(e^{\delta n}Z_n\) is a running maximum. Then
\[
                 Z_{n-k}/Z_n\le e^{\delta k}
\]
at each record, and there is positive lower density of records as in
`endgame/good-suffix-clocks.md`: the running log maximum grows at
least \(\delta n\), and a new record increases it by at most
\(\delta+\log A\).

The raw root measure has an exponentially decaying rank tail,
say \(\nu(r>R)\le C e^{-\alpha R}\), by M4's rank moment argument.
Fix \(\epsilon,\delta>0\) with \(\epsilon+\delta<\alpha/6\);
also take \(\delta\) small enough for \(I_Ce^\delta,I_Je^\delta<1\)
with the M3 directed drift integrals \(I_C,I_J<1\).
Use \(Z_k\le C_\epsilon e^{\epsilon k}\) (subexponential
partition growth at the crossing). At a record \(n\), splitting
before and after the root at distance \(k\) from the end gives
\[
 \Pr_n(r_{n-k}>K+k/6)
 \le C'_\epsilon e^{-\alpha K}
                e^{(\delta+\epsilon-\alpha/6)k}.
\]
Here we dropped cross coupons and bounded the one-root rank
tail by its raw mass. In particular every record partition
has an arbitrarily high fixed fraction of its mass on
end-good words, for large fixed \(K\), where
\[
                     r_{n-k}\le K+k/6\quad(k\ge0).          \tag{1}
\]
This also controls the three-rank sums in M4's ancestor estimate:
\(r_j+r_{j+1}+r_{j+2}\le3K+(n-j)/2\).

It is useful to have *two* record clocks rather than insist that a
chosen total length itself be a record. By convolution of the
positive-density record set, there are arbitrarily large total lengths
\(n=l+m+4\) having \(\gg n\) pairs of records \(l,m\).
Indeed the records in \([0,N]\) give \(\gg N^2\) pairs and
\(O(N)\) possible sums; one with \(\gg N\) pairs necessarily
has sum \(\gg N\). Exclude any fixed number of near-boundary
positions and thin to spacing at least four (or any other fixed
separation needed by the mark).

These \(n\) are quasi-records with a fixed constant:
\[
                       Z_{n-k}/Z_n\le C_0 e^{\delta k}.      \tag{2}
\]
For proof choose one such \(l,m\). An end-good subpartition of
\(Z_l\) has at least half its mass for a fixed base threshold
\(K_0\). Append four ordinary prime heads in fixed small
residual intervals, then an arbitrary \(m\)-head suffix.
The crossing bill at the first cut is bounded by (1) and
the first two new prime ranks. Each cheap prime has uniformly
bounded further bill. Hence \(Z_n\ge c_0 Z_l Z_m\)
for fixed \(c_0>0\). For \(k\le l\), use
\(Z_{n-k}\le A^4 Z_{l-k}Z_m\); for \(l<k\le l+4\)
use \(Z_{n-k}\le A^4 Z_m\) and \(Z_l\ge1\); for
\(k>l+4\) use the record bound of \(m\) directly.
This proves (2). All constants in this section can be chosen
before the Hamming rank is chosen.

At such an \(n\), the entire finite ideal Gibbs partition,
not an arbitrarily chosen good word subset, has high-mass
uniform end drifts. Write \(J=3^r u\),
\(b^*=2^r u/g^*\), where \(g^*\) groups the actual ideal
coupons by their minimum pivot heads. For either a prefix
or suffix of \(k\) heads,
\[
 \mathbb E_n\left[\prod J_h^\lambda\right]
       \le C_0 (I_Je^\delta)^k,\qquad
 \mathbb E_n\left[\prod (b_h^*)^\lambda\right]
       \le C_0 (I_Ce^\delta)^k.                               \tag{3}
\]
The second follows by partially canceling the relevant \(g_h^*\)
factors with the full ideal weight; the remaining coupon
powers are nonnegative and can be bounded by the own-head
proper-mask prices. For a suffix, any cross factors from an
earlier parent have remaining power either 1 or \(1-\lambda\)
and may be dropped. The directed all-rank M3 integrals
then apply on the isolated tested segment.
Thus whole products contract exponentially with probability
tending to one; end product sums have bounded fractional
moments. At fixed finite \(n\), rank truncation and compact
coordinate/rectangle extraction may remove arbitrarily small
further mass. The physical weighted end factors beyond bare
products are then bounded on that fixed compact alphabet.
There is no need to decrease the core mark density to pay
an uncontrolled rank-cut pressure deficit: choose the cap
after this fixed \(n\).

## 2. A quantified finite-letter common-fibre extraction

Use the four-head marked block consisting of an incoming
small-reset prime, then the majority filler, bulk E head
and common pin head. Keep its raw-positive geometry fixed
in compact intervals (including the common Hamming perturbation
parameters). The incoming prime and majority filler are the
first two heads after a tested cut, so M4's three-rank
cross bound there is independent of the large marked rank.
The incoming prime's tiny residual gives a direct rank-uniform
tail-price bound. The marked outgoing reset similarly bounds
missing-prefix cross prices to its suffix.

For every designated record pair \(l,m\) above, use the good
prefix bank of length \(l\) and the end-good suffix bank of
length \(m=n-l-4\). Keep the mark sufficiently far from
the letter end, so its rank fits (1). The good prefix itself
fits the whole word's end-good bounds since it ends earlier;
the good suffix fits by its own bounds.
Let \(\xi\) denote a normalized prefix context in the good
bank and \(e\) common template parameters (including the
incoming prime interval if needed). For each of the \(Q\)
Hamming signatures \(J\), the whole full-product marked
fibre at this \((\xi,e)\) has weight between fixed positive
constants times
\[
                         w(\xi) Z_m .                         \tag{4}
\]
For the lower, integrate the entire good suffix bank,
using a uniform bounded cross bill. For the foreign upper,
the published fixed-clock pinned comparison bounds its
weight by another constant times \(w(\xi)Z_m\); adjacent
partition ratios are uniform using the cheap-prime interval.
These constants depend on the fixed mark, not \(n\), the
subsequent rank cutoff, or the individual prefix context.
The parameter patch's Lebesgue measure and the marked
coordinate Jacobians are fixed positive factors.

Now extract a good word set \(G\) from the full partition,
removing additional mass at most \(\eta Z_n\).
The whole-word contraction failure in (3) is exponentially
small for large \(n\); rank and compact/angle rectangle
approximations at this finite word length can remove as
little additional mass as desired, **before** any subsequent
macro restriction. The end-good requirement loses no lower
reference in (4), because it was imposed on its prefix and
suffix banks. Its own global failure probability can be
chosen small absolute (using (2) in the rank-tail bound);
it need not be smaller than the rare mark mass.

By Fubini and Markov, the measure of \((\xi,e)\) where a
particular signature loses half its lower reference from
the additional deletion is \(O_{\rm mark}(\eta)\) relative
to the prefix-bank/parameter reference. Sum across the
fixed \(Q\) signatures. Choose \(\eta\) after the mark
so that this is arbitrarily small. Then on a positive
common patch of \((\xi,e)\), all retained marked fibres
have a uniform lower reference, and all retained foreign
upper stakes are bounded by their full-product upper.
Deleting foreign alternatives cannot hurt this comparison.
More explicitly, for each designated position one obtains
a bad prefix-context probability bounded by
\[
 \frac{2Q\,(\text{extra deleted partition mass})}
      {a_{\rm mark}\,Z_lZ_m\,
                    (\text{common parameter patch volume})}
\]
up to fixed chart constants, where \(a_{\rm mark}>0\)
is the lower fibre coefficient in (4).
Submultiplicativity gives
\(Z_n\le A^4Z_lZ_m\), uniformly at every such position.

To count common good markers in a word, more than an
unconditioned positive average is possible. Under the
full Gibbs law the prefix marginal relative to the
standalone prefix Gibbs is at most a fixed constant:
\[
 \frac{Z_{m+4} Z_l}{Z_n}\le A^4/c_0
\]
by the cheap bridge lower above. Choose a larger (still
mark-independent) good-cut \(K\) to make most prefix
contexts good, and take the additional deletion tolerance
small enough that most good prefixes have at least half
the common \(e\)-patch active. For such a prefix, the
conditional probability of the next four-head **nominal
marked window** in this active patch, under the *full*
Gibbs law, is at least a fixed \(a_r>0\): numerator has
the uniform good-suffix lower in (4) and denominator
at most \(Z_{m+4}\le A^4 Z_m\).
The active patch is a function of the already fixed
prefix and template parameters, not of the realized
suffix; it can be incorporated in that four-head event.

Let \(I_l\) indicate this nominal marked window at the
designated disjoint positions. The event is measurable
by the end of its four-head window. Its conditional
probability given the past is at least \(a_r\) on eligible
prefixes. Markov applied to the expected number of bad
prefixes gives a fixed high-probability event with
linearly many eligible positions. Azuma on the bounded
differences \(I_l-\mathbb E(I_l\mid\mathcal F_l)\)
then gives, for sufficiently large \(n\),
\[
        \Pr_n\bigl(\#\text{nominal active marks}\ge c_r n\bigr)
                  \ge \text{a positive absolute constant}.  \tag{5}
\]
Finally restrict to \(G\); the bad-word deletion is small
absolute and the nominal marker condition agrees there
with actual retained marks. This avoids a union bound
over all positions at cost \(1/n\).

This establishes a genuine **finite good-letter common
slice** at positive density without a pressure-cutoff
parameter cycle, provided the stated physical local
positive-stake fibre comparison is used. It is stronger
than inferring such a slice from an arbitrary good word
restriction. It is at this stage only a standalone
finite letter statement, before M3's later common
absolute macro cutoff and inherited signed book.

### Optional bounded additive rather than varying future reward factors

If the local physical Hamming theorem supplies a positive
surplus per marked reference, (5) permits using a bounded
additive boost \(1+\min(G_0,\varepsilon_n\#\text{marks})\)
on the letter: take \(\varepsilon_n=G_0/(c_r n)\), making
each marked request arbitrarily small. A fixed positive
fraction of words attain the cap \(1+G_0\). Choose \(G_0\)
large enough to beat a fixed seam bill, **before choosing
the mark rank**. The within-letter prospective positive
weight factor then has uniformly bounded spread
\(1+G_0\), not \(\exp(\varepsilon_n n)\) with an uncontrolled
constant involving inverse mark density. One can credit
the first prescribed number of markers to implement the
cap as additive requests, each no larger than
\(\varepsilon_n\), in the usual backwards nominal cash
book. This still needs preservation of these local
requests under the later physical restrictions.

## 3. Audit of fixed-window substitution closure

The proposed alternative replaces a length-\(s\) foreign
window containing E by a standardized pinned marker
and cheap primes to fill the same head count, with a
separate preceding tiny-reset prime kept immovable.
Here \(s=O(\log r)\) is sufficient: the intrinsic exit
through the least marked atom occurs before
\(1+\log_2(C/p)\) complete halvings.

### 3.1 Local substitution and whole drift: plausible and precise

For a fixed outer normalized context and window containing
E, the foreign window's pre-band E-only masks are all
present with the same integer prices as in the marked
analogue. Its post-band intrinsic prefix energy is at
least the marked \(L_0-O(1)\) by the pin comparison.
Peeling included complete earlier heads gives precisely
these full-capacity subset offers, since such heads
are compulsory. The extra standardized cheap primes
each cost \(O(1)\) in log price; masks from the pinned
intrinsic prefix meeting anything strictly after its
tiny outgoing reset have \(O(1)\) total bill. Thus at a
gate with bounded upstream cross cost the replacement's
new global energy is at most old energy plus \(O(s+1)\).
One can retain the more conservative original local
\(\sum f_h\) charge if desired. Later parents' normalized
coordinates are unchanged. The difference in raw log
residual contraction is at worst the original window's
\(\sum -\log u_h\); the total rank increase is \(O(s)\),
since the original window contained all \(r\) marked
atoms. These give the claimed whole-word drift surcharge.

This local energy comparison is nominal-lattice or
uniformly perturbed **away from the pin proof's thin
endpoint strips**. An actual foreign window in such a
strip could have new marker cost as large as a fixed
\(F_{\rm mark}^{\max}\), possibly enormous at chosen \(r\).
Do not silently remove those foreign fibres. For the
whole-letter drift, charge this conservative extra bill
per locally promotable bad-strip window; after fixing
\(r\), choose the strips and then perturbation widths
so small that their Q-probabilities make its expected
normalized surcharge negligible. Finite-window
absolute continuity and the intrinsic residual
boundary nullity justify this: at any fixed mark rank
there are only finitely many possible macroscopic E
choices per parent. For the separate positive-stake
comparison these strips are paid by the raw residual
density bound exactly as in the pin proof. No uniform
pointwise perturbed bound on the strip is asserted.

It is **not** automatic that a promotable foreign
window contains a single head of rank \(r-O(1)\):
the E atoms might occupy several heads. However the
simple pigeonhole maximum rank \(\ge r/s\) suffices.
Under stationary Q with finite mean rank,
\[
 \Pr(\text{a promo window near site 0})
 \le O(s)\,\Pr(r_0\ge r/s)
                     =o(s^2/r)\longrightarrow0 .
\]
For any nonnegative integrable coordinate bill
\(X_0=r_0-\log u_0+f_0\), uniform integrability gives
\(\mathbb E[X_0\,1_{\{\mathrm{near\ promo}\}}]\to0\).
Hence the normalized conservative surcharge of
replacing **any** choices among locally promotable
windows tends to zero as the chosen large \(r\)
increases. This pays the fixed negative drift margin,
not the tiny positive Hamming surplus. Fixing an
ergodic maximizing Q component is legitimate: the
variational objective is affine over ergodic components
and every component is bounded by the same optimum,
so maximizing components have value zero at the
critical crossing. The directed entropy drift inequalities
apply to them separately.

For a fixed sufficiently long base letter, arbitrary
substitution closure of such low total surcharge
preserves uniform whole-letter negative contraction
with room. Its end product sums and other physical
end factors may increase to large but finite constants
on the eventual **fixed compact** letter alphabet.
This is enough for the later M3 repetition argument;
one need not claim uniform end caps as base letter
length tends to infinity. The physical common-output
and angular restrictions below are distinct.

### 3.2 Saturation must use the actual shared fibre, not hidden seed labels

Separate the incoming tiny-reset prime from the
replaceable window, so a replacement never changes
the immovable reset preceding a later window.
Define potential promotability solely by local
normalized geometry (a pinned E, that reset, and
the required intrinsic exit inside the window).
Standardized marker windows should contain no
new E template except their own siblings: their
majority filler is far above marked costs, all
post-pin cheap-tail atoms below the least marked
bin, and there is just one label per Hamming
coordinate. Generic disjoint index/type perturbation
boxes enforce the unique template of a given E.
Then a replacement leaves all other windows'
normalized geometry and potential promotability
unchanged.

Define the past-only good-gate condition in terms
of the **actual** normalized prefix and the
block proxy \(\max(r+O(s),\mathrm{actual\ window\
rank})\) on potentially promotable windows.
It is nonincreasing under a standardized replacement.
This has two important consequences:

1. A previously good future gate stays good,
  but a previously bad gate can become good.
  Therefore *closing only the initially good
  gates of a hidden base seed* is not a legitimate
  saturation of actual physical fibres. Tags with
  the same physical prefix/E can have different
  seed histories. Use instead **iterated closure**:
  in each resulting word, any currently good
  locally promotable foreign window may be replaced.
  When earlier replacements unlock later gates,
  add those alternatives too. This is finite in
  the window-choice sense: each original window
  switches to its standardized family at most
  once, and all sibling replacements have the
  same proxy. One can realize any final choice
  by a sequence replacing each switched window
  just once. Total surcharge is still bounded
  by all **original locally promotable windows**,
  with each actual upstream cost paid at a
  then-good gate.
2. Monotonicity also helps the **future reward
  prices**. Replacing a foreign window by its
  marked analogue leaves the subsequent local
  geometry unchanged and cannot destroy existing
  later good flags. Any nonnegative fixed local
  boosts on those marked flags remain present
  (possibly new ones appear). Thus foreign future
  bonus multipliers do not inflate relative to
  the corresponding marked multipliers. The
  current-window factor is bounded. This avoids
  an artificial \(e^{\varepsilon n}\) loss from
  arbitrary future reward weighting.

Given the actual prefix and pinned E of a current
good gate, every foreign continuation in this
iterated closure has the standardized sibling
family with its same normalized outside suffix.
It does not matter which base witness generated
it. Fully included canonical heads in the
physical slot determine its current parent
intrinsically, and E is sub-half and hence cannot
be a complete next head itself. Thus the
good-gate condition is shared across its physical
fibre. Good eligibility cannot instead depend on
hidden source labels or a later word's arbitrary
membership test.

### 3.3 Compact extraction and weights

First approximate the profitable good base-letter
region by finite compact interior rectangles.
Then saturate. For each finite rank/index chart,
the map to the pinned absolute E coordinates
and unchanged normalized outside coordinates
is a coordinate projection after the triangular
root-to-absolute change of variables, hence a
submersion. An open base box portion with
strict intrinsic E incidence therefore projects
to an open parameter region. Product boxes
inside those projected regions supply actual
full-dimensional common template patches.
Their standardized sibling boxes must be
included in full, not clipped separately by
a new arbitrary rectangle selection.

For compact base sets and compact standardized
parameter intervals, the finite union of
closed chart-piece images is compact (split
the discrete rank/incidence cases and keep
endpoint clearance). The algebraic support
saturation is the essential condition, and
does not require assigning the same *sampling
probability* to all words. Physical accounting
must use the **raw credited weights** or a
uniformly comparable bin-stable thinning on
each fibre. Arbitrary lower-density functions
or a new arbitrary compact subset of the
saturated support can destroy common marked
mass exactly as in the original problem.

### 3.4 Positive Q-good gates without assuming conditional Q positivity

The marginal local equivalence theorem alone
does not guarantee a prescribed block B
conditional on an arbitrary good-past event.
There is a visible-refresh repair for the
rank-proxy good-past event.

Space candidate windows by immutable buffers
of length \(L_{\rm buf}\gg R_B\), where \(R_B\)
bounds the standardized marker block rank.
At every candidate block define a coarser
proxy \(\max(R_B,\mathrm{actual\ block\ rank})\),
even when not locally promotable. Only refresh
blocks whose current total rank is at most
\(R_B\), so this proxy is **invariant** under
refresh. Immutable ranks remain unchanged.
The incoming tiny-reset prime can be part
of the block used for this positivity
argument; subsequently present resets are
kept immutable by the physical closure.

At candidate starts, impose a past rank
envelope A on these invariant proxies.
The preceding candidate blocks are at
least \(L_{\rm buf}\) away: the added \(R_B\)
proxy can be absorbed in half a linear
slope allowance. The actual stationary
rank tails are sublinear; choose a large
fixed \(K\) quantile of that envelope.
This has positive probability uniformly
when \(L_{\rm buf}\) is a sufficiently large
multiple of \(R_B\). The current block
rank cap also has high probability for
large \(r\), because its length is
\(O(\log r)\) and mean rank is finite.

Suppose the raw-positive compact marker
block B has Q-probability zero on such
eligible A contexts. Refresh eligible
blocks independently with probability
\(t\) by independent raw B samples.
The proxies are unchanged; other good
past envelopes remain valid; the
M4 ancestor bound controls the new
upstream bill per refresh by a finite
constant. For parents inside the new
standardized marker block its own
finite intrinsic price and cheap-prime
padding give a bounded bill even if
the first two roots after the block
have arbitrary ranks: the outgoing
tiny residual gives the all-rank
cross-bill bound. Thus no assumption
of a bounded old *future* rank at the
block endpoint is needed for the
one-sided energy increase.
The new marker is visible through
A and B jointly. To handle that full
A may inspect the infinite past, use
a truncated observable \(A^{(M)}\)
checking just the last \(M\) heads.
Since \(Q(A\cap B)=0\),
\(Q(A^{(M)}\cap B)\to0\).
For refresh probability \(t\), choose
\(M\) so the false positive measure
is at most \(t\), and ignore the first
\(M\) boundary heads in a long finite
word. The true refresh mask is a
subset of the observable
\(1_{A^{(M)}\cap B}\). Its ambiguity
entropy is \(O(td)\), since observable
positives have probability \(O(t)\).
Its conditional generation entropy
is at least \(c d\,h_2(t)\). The
usual M4 deletion/refresh relative
entropy estimate therefore gains
\(c d\,h_2(t)-O(td)\), while energy
cost is only \(O(td)\), a contradiction
at equilibrium for small \(t\).
Consequently Q has positive mass of
the prescribed marker and genuine
good-proxy gate jointly. A random
lattice phase gives the usual stationary
frequency. This argument covers the
rank good-past envelope; it does not
automatically cover angular conditions
depending on altered earlier residuals.

## 4. Two later physical restrictions still need a closure argument

### 4.1 Common absolute output cutoff

The finite-clock fibre comparison at fixed
normalized outside suffix does **not**
preserve absolute final residual values:
changing a window changes the scale of
its whole following suffix. A common
M3 macro cutoff after appending the
ordinary terminal reset is a different
operation from unchanged normalized
suffix.

Suppose the preterminal residuals of a
saturated macro range from \(R_{\min}\)
to \(R_{\max}\). Since the final
ordinary reset prime on a smallest-
residual branch has size \(O(R_{\min})\),
one common buffered low cutoff forces
the common final residual slab below
\(O(R_{\min})\). On a branch of
preterminal residual \(R_{\max}\),
the relative terminal reset then has
size \(O(R_{\min}/R_{\max})\), and
its raw tilted mass is at most a
constant times
\((R_{\min}/R_{\max})^{1-c}\).
Thus this construction can cost
\[
             (1-c)\log(R_{\max}/R_{\min})                    \tag{6}
\]
in raw log surplus. This is not paid
by negative drift margin alone.
For example if two allowed local
replacement alternatives have outgoing
residual products \(a<b<1\), arbitrary
products of K such choices have range
\((b/a)^K\), even though both choices
contract every desired whole product.
No inequality comparing that spread
to a tiny positive bonus follows
from their common negative drift.

One can preserve a common fibre under
a **later macro slab** at the raw
product level if the finite letter
alphabet is already fixed. Let its
log-residual range have fixed width
\(W_{\rm letter}\). Partition the
preterminal log residual of a long
macro of K letters into randomly
offset slabs of width \(W_K\to\infty\),
\(W_K=o(K)\). For any product-weight
distribution, the expected mass within
\(2W_{\rm letter}\) of a slab boundary
is \(O(W_{\rm letter}/W_K)\). Away
from this strip, replacing the
whole current letter by **any**
alternative in the fixed alphabet
keeps the same slab; it leaves
all other normalized letters alone.
Thus that particular output restriction
does not clip the current letter's
previously established marked fibre.
One can append a common absolute
terminal reset across a slab, paying
\((1-c)W_K=o(K)\), and use bin-stable
thinning of its positive credits and
corresponding prices to a uniform
minimum reset factor, eliminating
the relative reset-density tilt across
letters.

This is a raw/prospective **product**
comparison. To turn it into a physical
macro with all later bonuses, one
still needs the reward eligibility
and angular restriction to be
compatible with these safe outside
contexts. An arbitrary later deletion
or a boost depending on whether
some *other* letter is near its own
slab/angle boundary can spoil earlier
fibre comparisons. It is not enough
to cite the small global boundary
mass as if actual earlier drafts had
preserved its discounted Gibbs
proportion. A sufficient condition
is that all physical filters and
future reward multipliers are
invariant under the relevant
current-letter substitutions, or
that a separately proved weighted
fibre-loss/negative-book inequality
pays the failures.

### 4.2 Angular clearance is not invariant from rank/reset drift alone

An explicit simple continuum obstruction
to *automatic* angular preservation:
take an earlier canonical pair with
absolute normalized atoms
\((.75+\xi)/2,(.75-\xi)/2\) and
residual .25, for a small \(\xi>0\).
Follow it by an immovable ordinary
reset of relative residual \(v\).
Suppose a later window's residual
product is changed from \(w\) to
\(w'\ne w\), and the normalized
outside first prime has size \(q>.5\).
Its absolute size changes from
\(.25 v w q\) to \(.25 v w' q\).
Choose \(\xi=.25 v w' q\).
The marked variant now has the
nontrivial signed equality
\[
  (\text{first pair atom})-
  (\text{second pair atom})-
  (\text{outside prime})=0.
\]
The original word need not have
that equality, and the other continuous
atoms can be chosen generically.
All ranks in this example can be
small at the preceding cut, and
\(v\) arbitrarily tiny. Thus rank
proxy goodness and tiny incoming
reset are not an angular closure
proof.

A sufficient deterministic remedy
at an active gate would be a
**strong signed-gap good prefix**:
every nonzero signed subset
difference of the actual prefix
through the incoming reset exceeds
twice its remaining capacity.
Then no arbitrary later tail
can cancel such a difference.
Also choose standardized marker
window parameter boxes whose
nonzero signed differences exceed
twice their outgoing residual.
Any replacement at such a gate
leaves earlier differences dominant,
the new marker differences dominant,
and the unchanged normalized
outside suffix's own angular
relations simply scaled. These
conditions are sufficient for
closure-invariant angular separation.
Marker-box dominance can be arranged
at finite rank by generic perturbation
and tiny outgoing reset, but
positive-density supply of the
strong prefix condition under the
equilibrium is not automatic from
rank-envelope refresh or negative
\(J\) mean. A conditional small-ball
estimate, or a separately compatible
angular grammar, is still needed.

The M3 existing angular proof
removes a small global-probability
event under its fixed compact letter
sampling law, using
\(\sum_hu_h\prod_{j>h}J_j\).
That is a valid volume estimate,
not a preservation of every pinned
marked positive fibre with arbitrary
past and suffix. If applied after
saturation, quantify the marked
fibre mass it removes under the
actual prospective reward weights,
or use a closure-invariant angular
filter. Mere exact-tie nullity is
insufficient for the claimed local
physical comparison.

## Verdict

The fixed-window closure has a
clean route through the finite
pressure, rare drift surcharge,
good-past mark positivity, actual
shared-fibre saturation and future
reward monotonicity. The iterative
actual-prefix proxy definition and
post-rectangle saturation are
important corrections. The common
absolute-output and angular
requirements remain genuine final
physical interfaces. The finite
record-clock extraction in sections
1–2 gives an independent quantified
way to preserve common positive
marked slices before those later
filters. Neither analysis licenses
an unconditional physically
profitable full signed M3 macro
without the remaining closure
invariance or a separately paid
loss estimate.
