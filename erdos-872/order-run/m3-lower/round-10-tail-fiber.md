# Protecting tiny continuation variables in each fixed marked fiber

The question here is what a *true ordinary* cheaper slot can
do to the still available lower labels of a marked completion.
An aggregate success fraction across all marked identities is
not enough: the later Hamming donor stock can be very sparse.
There is a simultaneous local full-coupon and fixed-fiber
statement. It assumes the corresponding whole-fiber and
small-fiber affine/all-subset guards have been installed.

Let ordinary slots in a footprint be \(H\times Y\), products
of finite coordinate pools. A fixed optimal vector has total
box size \(b=b_H b_Y\), with the indicated independent coordinate
multiplicities. Fix one \(H\)-tuple ("the fiber"). A full box
touching it has exactly \(b_Y\) positions in it. A box with the
same \(Y\) multiplicities and those \(H\) identities fixed is
also arithmetically admissible. Use the immutable full signatures
and these smaller signatures in their concrete \(H\) contexts.
The stopped/settled dense-all-subset guarantee is required
for both: a dense set of fallback vertices in the full grid or
in a single fiber still has an allowed unblocked box at settlement.
Guarantees restricted to unowned vertices do not suffice.
Eligibility at activation is frozen and earlier paid holes are
kept on their own book; no newly imposed multi-slot exclusion
may be counted as an old first loss.

Bucket frozen signed values within their ordinary type, with
the rounding allowance of `16a9ba1`. On a genuine S strike,
reply in that same price class and \(H\)-fiber. First look for
a same-class **global** unblocked full box of uncredited vertices
touching that fiber. If none, take a same-class \(Y\)-box in
that fiber; if unavailable, take a single slot there. Free turns
advance an unfinished class and fiber. Once exhausted there is
at most one unmatched hit per fiber/class. An ineligible slot
already excluded by a prior ordinary S divisor is not a new
hit for this count. In a game with other immediate reply rules,
this step is invoked on a genuine ordinary queue, not instead
of a required different physical response.

* The union of all P vertices credited by a non-full response
  is sparse in its global price class: an allowed unblocked full
  box in that union was available at the earliest such response
  through one of its vertices. This applies to **every** vertex
  of a fallback \(Y\)-box, since no full box touching its fiber
  was then available. Thus the full dedicated signed coupon
  \(\beta_b\) is paid, up to the global density tolerance,
  rounding and unmatched endpoints. One unmatched hit per
  nonempty fiber is \(o(|H||Y|)\) when \(|Y|\to\infty\).
* The singleton fallback union is sparse in **each** fiber/price
  class by the same first-use argument with a \(Y\)-box. If
  \(s\) fresh actual hits came in that fiber and class, at least
  \(b_Y(s-1)\) vertices are P-credited there except for its
  sparse singleton bill. Hence at most
  \(m/(1+b_Y)+O(\delta m_{\rm fiber}+1)\) of its \(m\) eligible
  slots can be first lost in this phase. Summing over finitely
  many classes gives that estimate relative to the whole fiber,
  even when it entered with earlier proper holes. Earlier
  holes are not charged a second time.

For positive weights all the credited corners may be kept. For
negative buckets that need controlled *formal* occupancy, trim
the global P winners to at most
\(\lceil\beta_b m_{\rm class}\rceil\), uniformly at random among
their identities, then fix a good deterministic choice. If a
class is trimmed, each of its winners is removed with probability
at most \(1-\beta_b\le1/(1+b_Y)\). Sampling without replacement
has the elementary binomial upper tail for every fixed fiber
(by the product bound on specified bad draws, or Hoeffding).
With fiber size \(\gg\log N\) it gives at most another
\(m_{\rm fiber}/(1+b_Y)+o(m_{\rm fiber})\) omissions there
simultaneously in polynomially many concrete fibers. More
precisely the concentration error is
\(O(\sqrt{m_{\rm fiber}\log N})\) per fixed bucket. This trimming
does not reinstate any previously lost corner. If the ledger
precharges the entire negative part on this decision, it is
unnecessary.

## A rank-independent bound on the sum of all tiny-fiber losses

Scale local budget to one. A marked slot \(E\) has total cost
\(t<1/2\), and the additional tail atoms \(y_i\) have total
\(v\). Consider all earlier nonempty supports \(S\cup T\)
with \(S\subseteq E\), \(\varnothing\ne T\subseteq\{y_i\}\).
Suppose \(v<1/6\), so the unused budget
\(\Delta=1-\sum_{S\cup T}x\ge1/3\). For an optimal integer
box on \(m=|S|+|T|\) coordinates take its multiplicities \(k_i\).
Then, for every coordinate,
\[
                         k_i x_i\ \ge\ \Delta/(8m).
\]
Indeed unspent slack is below the minimum coordinate cost.
If it were at least \(\Delta/2\), all coordinates themselves
would exceed \(\Delta/2\), and the conclusion follows. Otherwise
there is \(j\) with \((k_j-1)x_j\ge\Delta/(2m)\). If another
allocation \(k_i x_i<\Delta/(8m)\), discard
\(\lfloor k_j/2\rfloor\) copies at \(j\), freeing at least
\(\Delta/(4m)\) while retaining at least half of \(k_j\).
Tripling \(k_i\) then fits and strictly improves the product.
For \(i=j\) the inequality already holds.

Consequently the cost of first losses in the *variable*
coordinates of the fixed-mark fiber satisfies, writing
\(|E|=r\),
\[
 \begin{split}
 \sum_{S\subseteq E,\ \varnothing\ne T\subseteq Y}
              \frac1{\prod_{y_i\in T} k_i(S,T)}
 &\le 2^r\sum_{k\ge1}
                   [24(r+k)v]^k/k!\\
 &\ll 2^r(r+1)v\qquad(24e(r+1)v<1/2).
 \end{split}
\]
Here \(\sum_{|T|=k}\prod_{i\in T}y_i\le v^k/k!\), and
\(r+k\le(r+1)k\). There is no bound on the number of tail atoms
in this **principal** error. For a finite physical menu its
additional box-density, rounding, price-bucket and endpoint
errors can be made arbitrarily small after fixing that menu.

For each fixed marked label tuple take ordinary product measure
on the unpinned tail labels of one complete nominal bin profile.
Every first local loss occurs on one of the supports just
counted, or on an \(E\)-only proper face. If all required
\(E\)-only faces are formally secured, the union bound and the
fixed-fiber estimate leave a fraction
\(1-O(2^r(r+1)v)-o(1)\) of the tail tuples, **for this fixed
marked tuple**, subject to pre-existing ancestor defects. It is
not an assertion about a weighted measure varying by individual
label inside a fixed bin cube. A common majority filler \(d>t\)
does not occur in a new local pre-\(t\) support. With
\(v\le e^{-r^2}\) this error is small without multiplying by
the reciprocal of the preparation density. Partial supports
with a genuine *low* coordinate already governed by the old
mixed queue still use its paid liability, not a second pure
ordinary response. Prior ancestor exposures and global
positive-pressure closure are not settled by this local result.

The allocation/summation result assumes the **unrestricted**
optimal vector is admitted. It is not a theorem about an
optimum independently constrained to repeat axes in only one
absolute band. For example ten \(H\)-atoms of size .04 and one
\(Y\)-atom of size .0005 in another band admit an \(H\)-only
choice of product \(3^4 2^6=5184\) but at most 1200 on the
\(Y\)-only choice; the constrained optimum may leave \(k_Y=1\).
For a fixed compact macro all its high log scales lie within
a fixed log-log distance \(C\) from entry. A macro farther
than \(C\) from a global band boundary has no such restriction.
Making the permanent band period \(L\) much larger than \(C\)
means only \(O(C/L)\) of the macros on a long descending
scale path can touch boundaries, when macro scale drops have
fixed positive lower and upper bounds. An application using a
weaker bridge on those exceptional macros must pay its actual
log/debt cost; the unrestricted estimate cannot silently be
used there. The exact finite allocation sanity check is
`python3 -B check_tail_fiber.py`.

## Simultaneous nested cuts for an as-yet unrecognized later marker

Order the footprint axes from largest to smallest. At any chosen
list of cuts \(j\), the fiber \(F_j\) fixes its first \(j\)
coordinates; include \(F_0\) as the whole type. For a struck
vertex take its deepest listed fiber \(F_J\), which still has
at least one variable coordinate. In order of increasing \(j\),
try a fresh allowed \(b_{>j}\)-suffix box inside \(F_j\)
touching \(F_J\), always within the same frozen ordinary
price class. Stop at the first success \(k\); if all fail,
take a singleton in \(F_J\). Designate **one** fresh corner
of this response in \(F_J\) as its anchor.

For every \(j\ge k\) the successful box owns \(b_{>j}\)
corners in the required \(F_j\), since it contains the fixed
axes of the struck deepest fiber. For each fixed \(F_j\)
where a response instead underpaid, its one distinguished
anchor is a record of a failed search for a \(b_{>j}\)-box
inside \(F_j\) touching that response's deepest fiber. If
the set of such anchors were dense, the settled all-subset
test inside \(F_j\) would give an unblocked full suffix box
of these anchors. At its **first** anchor the entire box was
available and touched that anchor's deepest fiber. Contradiction.
It is essential here to count failed **responses** via one
anchor each; an arbitrary other corner of the response need
not have been in the same deepest fiber.

This proves the signed full-type and raw suffix claims at
all listed cuts together. At most one last hit per deepest
fiber/price class is unmatched, a fraction at most
\(O(1/m_{\rm last})\) of a coarser nominal fiber before the
fixed bucket count. Earlier holes are still separate. This
needs the suffix-signature all-subset reserve for each listed
cut and the actual one-ordinary-hit router. One can prescribe
only cuts at, say, a factor-100 adjacent-log gap. Unpinned
ternary donor projections then have no internal cut
(\(37/4<100\)) and retain their unconstrained cheaper Maker
anchor, while extremely small true tails and incoming shield
gaps do supply the desired split. This observation is not by
itself a bound on the external mixed history of an artificial
nontransversal donor face.
