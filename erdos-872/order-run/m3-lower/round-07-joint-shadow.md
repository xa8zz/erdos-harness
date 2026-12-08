# A joint shadow draft that protects complete multi-axis offers

This is a finite unscored guard theorem, not a numerical value of
the game's exponent. Its point is that several labels of a future
packet may require wins in **different, concurrently active rows
of the same signature**. Independent half-density in those rows
does not suffice: S can pair the same packet position across two
preannounced rows and prevent any joint win for that prescribed pair.
Do not try to freeze every such row pair. Score whole future
packet tuples *in aggregate*, using the low codegrees of the
permanent affine packets. This preserves an actual offer in
every sufficiently large live set, not a specified packet tuple.

## Localized edge draft

Let a finite board of vertices be drafted one at a time. A test
\(t\) specifies a family of edges \({\cal E}_t\), each of size at
most \(h_t\) (finite multiplicities are allowed). Its *initial*
degree at \(v\) is bounded by \(d_t(v)\); this is zero off its
own vertex set. Suppose the number of edges containing distinct
vertices \(u,v\) is at most \(\gamma_t(d_t(u)+d_t(v))\).
Assign positive prior weights \(p_t\) with \(\sum p_t\le1\).
For any \(\lambda_t>0\) with \(\lambda_t\max_v d_t(v)\le1/2\),
P can simultaneously leave at least
\[
 \sum_{e\in{\cal E}_t}2^{-|e|}
 -\frac{\log(1/p_t)}{\lambda_t}
 -\gamma_t\sum_v d_t(v)-2\lambda_t\sum_v d_t(v)^2
 -\sum_{v\text{ exceptionally lost}}d_t(v)
\]
edges entirely P-owned. The exceptional term permits an initial S
move and any unpaired S deletions. Repeated mentions of an already
settled vertex do not count as new deletions.

Indeed put \(\Phi_t=\sum_{e\cap S=\varnothing}2^{-|e\cap U|}\)
with \(U\) unowned. Claiming \(u\) for P gains
\(a_t(u)=\sum_{e\ni u,\ e\cap S=\varnothing}2^{-|e\cap U|}\).
After this, S at \(v\ne u\) removes at most \(a_t(v)\) plus the
pair codegree (only edges through both changed). Use
\[
 W_t=p_t\exp\!\left(\lambda_t(\Phi_t(0)-\Phi_t)
 -\sum_{\rm touched\ v}[\lambda_t\gamma_t d_t(v)+2\lambda_t^2 d_t(v)^2]
 -\sum_{\rm exceptional\ v}\lambda_t d_t(v)\right).
\]
Choose \(u\) maximizing \(\sum_t W_t\lambda_t a_t(u)\) among *all*
unowned vertices of this board; it need not lie in the previous
attacker's row. With \(s=\lambda_t(a_t(v)-a_t(u))\), the touched
reserve and \(\log(1+s)\ge s-s^2\) for \(|s|\le1/2\) imply
\(W_t^{\rm new}\le W_t(1+s)\). Thus \(\sum W_t\) does not
increase. An exceptional deletion is covered at its own touch;
P-only moves can be paired with a pass. For nonconsecutive
P/S turns, remove an unpaired S deletion using its reserve; or
equivalently regard it as an unowned vertex of gain at most its
initial \(d_t\) removed between ordinary pairs. Such removals can
only decrease the ensuing \(a_t(v)\). At exhaustion \(\Phi_t\)
counts the all-P edges. This proof charges the **local** sums
\(\sum d_t,\sum d_t^2\), not the size of the ambient board.
At *any stopping time*, the same lower bound holds for \(\Phi_t\),
hence for the number of edges not yet struck by S, with no
requirement that all their vertices have already been claimed by P.
Tests may be discarded at any time: dropping a positive price
only helps. In a paired step with a deletion, the deleted test's
terminal weight is zero and its previous \(W_t(1+s)\) bound was
nonnegative; surviving tests have the unchanged inequalities.

## Construct the tests on one ordinary footprint

In each fine prime bin of size \(m_i\) install permanent affine
\(q^2\)-squares, with \(q=(\log n)^{O(1)}\) a sufficiently large
power of two. Allocate disjoint slopes to the finitely many
admitted packet sizes and partition each line into disjoint
packets of that size, as in `cde4e2a`. The family for each size
has \(M_i\asymp_K m_i q\) packets and every label is in \(O(q)\)
of them. Two labels together determine at most one constituent
packet among all sizes. Each sufficiently dense vertex set contains
a positive fraction of the packets of each admitted size. Only
these properties of the permanent system are used here.

Fix a nominal ordinary footprint \(J\), its already fixed outside
authority and intermediate (width-one) channels. A virtual vertex
chooses a nonempty subset \(T\) of repeated bins, one packet in
each of them, and ordinary labels in the other bins of \(J\).
All its width-one channels form **one** shadow board. A full
footprint S generator with repeats in precisely \(T\) names at
most one such vertex: two actual names in each repeated bin
identify its line/channel and packet, and ordinary labels are fixed.
An attack that crosses constituent packets cannot divide a width-one
request at its own full signature. Other signatures are discussed
under conditional physical validity below.

For one test fix the packet choices outside \(J\), all fixed
ordinary labels, and the set \(A\) of prospective varying packet
axes belonging to \(J\); put \(r=|A|,\ m_A=\prod_{i\in A}m_i\).
If \(r=0\) no nonempty virtual mask is needed. For \(r\ge1\) the
whole packet-tuple cube has size \(P_A=\prod_{i\in A}M_i\asymp_K
m_Aq^r\). A test edge for a full tuple consists of all required
intermediate vertices of footprint \(J\): packets on \(T\subseteq A\),
and **each required Cartesian choice of one constituent label** on
\(A\setminus T\). Do this for all relevant nonempty \(T\), counting
identical vertices once. Its size is bounded by a constant \(h_K\).
The set of full tuples included in a test may impose any earlier
frozen statuses and all its ordinary corners in an arbitrary
\(V\subseteq\prod_{i\in A}[m_i]\). If a future donor has more axes
outside \(J\), fixing those packets and intersecting their finitely
many corner sections yields one such \(V\). Do not register arbitrary
unfrozen multipliers which read the full packet tuple.

The number of vertices of type \(T\) incident to this test is
\(O_K(m_Aq^{|T|})\); use \(d_t(v)=C_Kq^{r-|T|}\) on them. A
vertex fixes its packets on \(T\); on each remaining axis only
one label is specified, with \(O(q)\) packet extensions. For two
distinct compatible vertices, if one has a repeated axis not
repeated by the other, that other vertex gains a fixed packet
on that axis. If their repeat sets coincide, either their packet
choices disagree (incompatible), or at least one formerly singleton
axis now has two different labels. These fix at most one packet.
Hence \(\gamma_t=O_K(1/q)\); in the strict-containment case charge
the larger degree of the smaller repeat set. This argument is
for one **ordinary footprint**; two different footprints need not
have small pair codegree. From \(T\ne\varnothing\) obtain
\[
 \sum d_t(v)=O_K(P_A),\qquad
 \sum d_t(v)^2=O_K(P_A^2/(m_A q)).
\]
Index the tests by their exterior labels, supports, finitely many
channels and genuinely frozen test multipliers, then by the
\(2^{m_A}\) choices of \(V\). For polynomially many exterior
contexts and a fixed number of allowed earlier-mask lists, choose
individual priors with \(\log(1/p_t)=O_K(m_A+\log n)\), not
the logarithm of the greatest raw cube in a different test.
Take \(\lambda_t\asymp\sqrt{(m_A+\log n)/\sum d_t(v)^2}\) using
the full-cube cap in that denominator; bins satisfy \(m_i\gg\log n\).
The uniform lower count for each test is
\[
       2^{-h_K}|{\cal E}_t|
       -O_K(P_A/\sqrt q)-\sum_{\rm exceptional}d_t(v).
\]
No density assertion conditional on an arbitrary single other
packet is used. In particular with two axes of size-two packets
this simultaneously covers the two rows \(U(X,y_1),U(X,y_2)\)
and the two rows \(W(x_1,Y),W(x_2,Y)\); neither paired row
intersection by itself was promised.

## Which exceptional and ghost moves this allows

There is a simpler simultaneous version (M1). Start the width-one
shadow board at the ordinary footprint's activation. When a true
ordinary S attack or an immediate true dyadic-cell reply permanently
forbids one named **physical skinny in this concrete context**,
delete all tests whose ordinary set \(V\) contains that skinny
in its slice. Every test whose edge is affected by the attacking
virtual vertex had to contain this ordinary corner. Thus a required
real cell reply imposes no unpaired loss on any surviving test.
A repeat-only width-one hit that takes no ordinary slot is a
regular shadow S move: P may choose its shadow reply globally,
and any additionally down true skinnies are favorable collateral.
For a current true weighted scored row use the stopped-time
no-S-edge lower bound even on its *own* footprint; later uses of
that footprint require the settled all-P conclusion. The eventual
sets tested contain only viable corners and were never deleted.
Do **not** delete all tests merely because one target with
negative net was omitted in some other assignment.

An alternative accounting for directly addressed early hits is:
During the true skinny stage a repeated hit fixing concrete
ordinary labels \(f=J\setminus T\) may need a local reply before
the unrestricted shadow draft can take its move. Advance one
unsettled actual skinny **in that \(f\)-slice** (or its actual
min-pivot dyadic cell in the mixed/far case), not a generic move
somewhere else on a larger scored grid. A repeat cannot itself
take an ordinary skinny. On a free such step a positive singleton
claim, or ignoring a nonpositive scored stake, does not reduce
the true weighted coupon. If a repeat strikes the true raw mixed
or far cell, close that very cell by its usual rule. There are
at most \(O_K(\prod_{i\in T}m_i)\) such steps in this slice. Once
all its skinnies have settled, a carrier with **all corners still
live in the true scored draft** cannot contain that generator.
For \(T\subseteq A\), summing over its ordinary completions inside
a test costs at most \(O_K(m_A q^{r-|T|})=O_K(P_A/q)\) in lost
edge degree. This bound permits interleaving with shadow-board
turns in other slices; it is not a per-fixed-other-packet bound.
While the true draft itself is live, compound hits not already
rendered irrelevant by a settled corner give the same
\(O_K(1/q)\) raw missing fraction for its affected full-cube
offers, by conditioning on the outside packet endpoints first.

Ordinary scored play and width-one shadows need not falsely
declare their areal prerequisites settled all at once. A shadow
P-position is credited **conditionally**: attempt its physical
carrier if legally available. If already down it is secured; if
obstructed, it is a ghost only for tests in which a necessary
proper status/viable ordinary corner fails. To see this, take
an obstructing earlier S generator. If it omits an ordinary
coordinate of the footprint, its needed projection was protected
on that earlier footprint (or is an excluded conditional shadow).
If it has all coordinates but fewer repeated axes, take its
own reduced-repeat tuple, choosing its actual ordinary
endpoint labels: this is a required shadow of strictly smaller
signature or a required ordinary corner. If those ultimately
win, by induction the obstruction was impossible. If it has all
the same repetitions it names the unique current vertex; a prior
hit is a real/exceptional shadow deletion, not a new P win.
This well-founded implication proves that **joint** winners with
all their needed smaller shadows and viable corners are actual
endpoint guards. A P move can choose anywhere on its intermediate
board; no ordinary-skinny loss or mandatory lower-child response
is charged twice. Far variable groups additionally require the
aligned cross-packet heredity, not proved by the codegree estimate.

## Why a constant surviving fraction is enough

Successive one-coordinate affine supersaturation works on any
dense live corner family, including a parity-correlated one:
many fibers are dense, hence contribute many contained packets;
average over those packets to obtain many dense fibers in the
remaining grid and continue. For a fixed finite offered vector
\(k\) and density \(\delta\) this starts with \(c_{\delta,K}P_A\)
whole rectangles, \(c_{\delta,K}>0\). First remove a remote bad
fraction smaller than \(c_{\delta,K}/4\). Impose the bounded
number of intermediate **ordinary** footprints in their settled
order, using the joint edge bound above once per footprint with
the actual earlier masks as frozen multipliers. When some axes
are absent at a footprint, sum its sectionwise error over the
external packet choices to obtain the same normalized error.
Choose \(q\) large after all fixed constants. The surviving
fraction \(2^{-O_{K,C_2}(1)}c_{\delta,K}/2-o(1)\) is positive.

Only **one** surviving legal rectangle is needed each time.
Thus a true offer with \(b=\prod k_i\) distinct corners gets
\(b/(b+1)\) of arbitrary fixed signed stakes, up to
\(O((\delta m_A+b)\max w^+)\), by greedy top-set service and
threshold integration. The factor \(2^{-h}\) is *not* multiplied
into the path pressure; it forces a larger packet reserve, not
a weaker leading coupon. Full pressure transfer additionally
requires the global far/low overlay, fixed-menu debt/trajectory
regularization and a pressure witness; a raw fitted critical
decimal is not such a witness.
