# A guarded weighted draft with pair-edge blockers

This is a finite strategy lemma for target scores in a divisibility game.
It does not claim that lower-divisor guards are free, that the old
square-root error estimate still applies, or that a dense cluster
automatically supplies pair carriers.

## 1. Abstract opening game

Each virgin vertex \(i\) has a nonnegative weight \(w_i\). A fixed graph
specifies which pairs can be opened together. An edge of that graph can
also be forbidden, initially or later. On a free Prolonger turn, open
one vertex or both vertices of a currently available edge; bank their
weights and remove them from the virgin set. Between successive free
opens, Shortener may delete one virgin vertex, forbid one edge between
virgins, or leave the virgin graph unchanged. Deleting a vertex removes
its incident edges. A response concerning a previously opened vertex
may consume real turns without changing the virgin graph.

In an application, banking a weight means acquiring a strategy
guarantee for an opened subgame, not claiming an immediate exact-target
score. Section 4 supplies sufficient conditions for realizing those
guarantees together.

## 2. A complete compatibility graph: weighted two-thirds

Let \(V\) be the virgin set and \(E\) its forbidden pairs. With every
other pair compatible, Prolonger guarantees at least
\[
 \Phi(V,E)=\frac23\sum_{i\in V}w_i
             -\frac13\sum_{ij\in E}\min(w_i,w_j).
\]
In particular, initially unblocked complete compatibility gives a
two-thirds guarantee from a free Prolonger turn.

Open a heaviest virgin \(i\), together with its heaviest available
neighbor if one exists. Let \(u\) be the weight of the next heaviest
vertex before opening, or zero if there is none. The opening banks its
weight sum \(A\) and removes forbidden pairs of total minimum weight
\(D\). Thus the banked gain minus the drop in \(\Phi\) is
\((A+D)/3\). If the two heaviest vertices are compatible and available,
the chosen opening has \(A\ge 2u\). Otherwise their forbidden edge
contributes \(u\) to \(D\), and \(A\ge u\). Either way the surplus is
at least \(2u/3\). Shortener's next deletion lowers \(\Phi\) by at most
\(2u/3\) (removing old forbidden edges only reduces the loss), and a
new edge ban lowers it by at most \(u/3\). A pass has no cost.
Induct to the empty virgin set. With equal weights, a Shortener who
always deletes a virgin limits the proportion to \(2/3+O(1/|V|)\).

An additional Shortener action before the first free open can be charged
directly to the potential: at most \(2w_{\max}/3\) for a deletion and
at most \(w_{\max}/3\) for an edge ban. In particular, the theorem does
not guarantee two-thirds without loss in a two-vertex cluster entered
after a free adversarial edge ban.

## 3. Only prescribed disjoint pairs are compatible

Now the compatibility graph is a matching. Call a pair intact if both
ends are virgin and its edge is unbanned; all other virgin vertices are
singletons. The guarantee is
\[
 \Psi=\frac12\sum_{\text{virgin }i}w_i+
       \frac14\sum_{\text{intact }ij}\min(w_i,w_j).
\]
For pair weights \(a\ge b\), opening both banks \(a+b\) for a surplus
of \(a/2+b/4\) over the drop in \(\Psi\). This is also the greatest
drop in \(\Psi\) from deleting one of its members: deleting the heavy
one attains it, deleting the light one costs \(3b/4\), and banning
the pair costs \(b/4\). For a singleton weight \(w\), its opening
surplus and deletion cost are both \(w/2\). Open the component with the
greatest surplus; it covers any next reply. Induct. Balanced pairs give
five-eighths. No uniform constant greater than one-half holds for
arbitrary pair weights: take many disjoint pairs of weights
\((1,\varepsilon)\), and delete one weight-one vertex at each opportunity.
Prolonger can save at most one heavy vertex per turn, hence asymptotically
at most half the heavy weight and the total light weight.

## 4. A sufficient actual-board embedding

Consider the board \(\{2,\dots,n\}\) after a fixed legal history.
A play excludes all integers comparable with it by divisibility.
Fix distinct modeling primes \(p_i\) and a common skeleton \(g\) with
no \(p_i\) dividing it (typically a suffix times a common tag).
The scheduled local opener for label \(i\) is \(m_i=g p_i\).
Require the following.

1. The singleton openers are legal at entry. Each potentially
   compatible edge \(ij\) has physical paired opener
   \(m_{ij}=\operatorname{lcm}(m_i,m_j)=g p_i p_j\le n\).
   Initial proper divisors making an \(m_{ij}\) illegal which are not
   already accounted for can be entered as initial edge bans.
   There is no need for cross-component pairs in the matching variant.
2. Each local strategy starts by opening \(m_i\), works on a finite
   rooted subgame conditioned on the fixed history with Shortener
   passes allowed, and guarantees
   \(w_i\) exact target scores. Its prospective Prolonger integers
   (including the opener) contain \(p_i\) and no other cluster label.
   The local reply class may be taken to include all legal actual
   exactly-one-label moves for this label, projected into its rooted
   transcript; omitting a move requires it to be harmless to that
   strategy. The scored targets are in the upper half of the board
   and carry exactly their own label, so target families are disjoint.
3. The guard neutralizes missing-label divisors: after the fixed
   history, a label-free Shortener integer that would divide a
   prospective local Prolonger integer cannot be a damaging legal
   move. It suffices that every such proper divisor is already illegal.
   This also guards label-free divisors of pair openers, since such a
   divisor divides \(g\) and hence each singleton opener. Merely
   guarding every lower prime separately is not sufficient.
4. During the strategy's cluster phase, Prolonger uses only its
   scheduled singleton/paired openers and these local continuations.
   In particular, there is no unmanaged off-cluster Prolonger
   operation that can newly block virgin openers.

On a free turn, opening \(ij\) plays the physical integer \(m_{ij}\)
if it is legal. In the two *separate* local transcripts, record the
first moves \(m_i\) and \(m_j\). They were not separately played on the
physical board: each divides an actual previously played integer,
here the paired carrier. If \(m_{ij}\) already divides an earlier
physical play, the pair opening itself may be virtual; record both
local first moves and continue the free engine without consuming a
physical turn. A virtual singleton opening is handled the same way.
Strict divisors of an opener, unlike its earlier multiples, are the
obstructions. A one-label Shortener divisor of a virgin pair also
divides the corresponding singleton opener, so conservatively
deleting that virgin vertex covers it. A divisor with both labels
can forbid only that exact pair, and cannot divide either singleton
opener or any continuation with just one label. A move with more
than two labels cannot divide a pair or a singleton continuation.
Moves containing earlier labels cannot divide new virgin openers.
Together with the guard and the fixed-history condition, these
classifications show every available prescribed opening is either
legal or virtual.

An actual Shortener move can be a new damaging divisor in at most
one open subgame: it must have exactly that subgame's label. Route
such a reply to that subgame and make the next Prolonger response
there. A one-label move with a virgin label may instead delete that
vertex; a two-label divisor with two virgin labels may ban the edge.
These cases cannot accompany a damaging reply to an open subgame.
Between free openings, any number of forced replies to open
subgames may intervene; they do not change the virgin graph. The
first deletion, edge ban, or neutral reply permits a free response,
so the opening-game accounting admits at most one virgin event
between successive free openings.

Use **deferred passes**: do not append a pass to every inactive
local transcript on an outside turn. If a local continuation is
scheduled with no intervening local attack, supply the pending pass
then. If a local planned integer divides a previous physical play,
record it virtually and continue immediately through the indicated
pass until there is a real move or that local continuation exhausts.
If a real Shortener move divides a virtual earlier local Prolonger
move, it divides its physical witness and is illegal. If instead it
is a multiple of the virtual move, it cannot divide any future
locally legal Prolonger move and need not be routed as a threat.
Thus a damaging real reply is legal in its own simulated transcript.
Distinct opened labels cannot block each other's planned physical
continuations by divisibility, and an older pair carrier cannot
divide a one-label continuation. A virtual upper-half exact target
has actually been played, since its only in-board multiple is
itself. Each such target is credited just once. After virgin
drafting, continue every unfinished opened subgame; finiteness and
the same forced-response rule give all the banked guarantees.

## 5. Actual integer examples

These are local minimax scores for the displayed target family
after the specified legal history. Either player's exact target
play counts. All integers up to \(n\), including off-family moves,
are permitted.

* **A usable pair.** For \(n=300\), history \((42,231,273,25)\),
  targets \(154=2\cdot7\cdot11\) and \(182=2\cdot7\cdot13\),
  the only remaining proper divisors of the respective targets
  are \(22\) and \(26\). Playing \(286=2\cdot11\cdot13\)
  eliminates both blockers without killing either target; both
  exact scores are forced, so the value is \(2\).
* **An edge really can be forbidden.** Replace \(25\) in that
  history by \(143=11\cdot13\). Both targets and both singleton
  blockers remain legal, but no legal integer can be a multiple
  of both \(22\) and \(26\): it would be divisible by \(143\).
  If a Prolonger move leaves both targets still possible (counting
  an exact play as already scored), at least one relevant singleton
  blocker survives and Shortener plays it. Playing a target at
  once guarantees one. The value is \(1\).
* **A legal pair and separately guarded small divisors do not
  suffice.** For \(n=330\), history \((26,18,50,225)\), take
  \(210=2\cdot3\cdot5\cdot7\) and
  \(330=2\cdot3\cdot5\cdot11\). The paired carrier \(154\)
  is legal. The common blocker \(30\) is legal although every
  one of its proper divisors in the board is already illegal.
  The blockers \(14,22,30\) have lcm \(2310>n\). Any first
  move that does not sacrifice or score a target must be a
  multiple of a blocker to eliminate it, and cannot eliminate
  all three. If the first move scores one target, the other
  target's unique-label blocker is still legal. Shortener forces
  value \(1\), attained by playing an exact target immediately.

Run `python3 check_paired_draft.py`. It verifies the potential
inequalities on finite weighted states and checks **every** legal
first Prolonger integer against the blocker certificates in both
negative examples. The proof, not the finite tests, supplies the
general guarantees.
