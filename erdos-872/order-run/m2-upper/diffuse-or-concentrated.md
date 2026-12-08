# How much concentration would a depth-three upper bound need?

Here is a quantitative way to separate M1's diffuse-reserve obstruction
from the [two-column opportunity](depth-three-core.md). It uses actual
endpoint co-claimability, not a probability assigned independently to
each tag.

**Weighted pack lemma.** Consider a still-live finite pool of \(b\)
slots, with nonnegative fixed weights \(w_i\). S can remove at most
one per move. Suppose every set of at least \(s\ge k\) remaining
slots contains a legal joint P capture of \(k\) of them, throughout
the layer. P chooses a capture maximizing the *minimum* captured
weight. Then, up to an initial move-order error of one maximum weight,
P banks at least
\[
 \frac{k}{k+1}\left(\sum_i w_i-\sum_{j=1}^{s}w_{(j)}\right),
 \qquad w_{(1)}\ge w_{(2)}\ge\cdots .
\]
For any fixed threshold \(z\), while at least \(s\) unclaimed slots
have weight \(\ge z\), every P turn banks at least \(k\) such slots.
S removes at most one per turn. At most \(s\) are left when that
test stops; charge the unmatched S opening separately if necessary.
Integrating the threshold count gives the claim by layer cake.
The **same strategy works for all thresholds**; choosing a different
policy for every \(z\) would not establish it. Thus even strongly
unequal prices alone do not defeat a reserve. What matters is the
fraction of *total mass* on its worst \(s\) labels.

**Application to a depth-three common-core rectangle.** Extend the
two-column model to \(b\) small primes \(a_i\) and many incompatible
large rows \(h\). All \(ha_i\) under consideration fit, no \(ha_i
a_j\) does (different \(i,j\)), and no two high rows coexist. Allow
the frozen input downset to omit \(ha_i\)'s: set their weights to
zero. Write \(w_{hi}\) for the scores actually present,
\(W_i=\sum_h w_{hi}\), \(W_*=\sum_i W_i\), and \(R=\sum_h\max_i w_{hi}\).
Use zero weights on shared vertices and row bottoms for the following
calculation. When the set of claimed small labels is \(A\), the exact
sum of untouched row means is
\[
 \Gamma(A)=\tfrac14\left(\sum_{i\in A}W_i+
                                 \sum_h\max_{i\in A}w_{hi}\right)
\]
(an empty maximum is zero). In a star the opening maximum takes its
heaviest leaf; the rest are independent singleton switches cooled
at the root mean \((\sum w+\max w)/4\). Thus replacing \(\Gamma(A)\)
by the linear column bill costs at most \(R/4\), uniformly in \(A\).
The finite shared-core compression proof applies with \(b+1\) in
place of 3, costing at most
\((b+1)\max_h\sum_i w_{hi}\) per copy. For fixed \(b\) and many
low-relative-weight rows this is negligible; it must **not** be
discarded when a few rows dominate.

Here is an explicit comparison to the static price. Suppose P can
take at most \(k\) small labels per turn. In the linear-bill macro
game, after initial activation an ordinary one-slot S vs \(k\)-slot
P sweep has the usual upper price \(\lambda W_*\),
\(\lambda=k/(k+1)\), even for nonuniform weights. An activating P
move can take some slots \(E\) immediately; the active bill is at
most \(\lambda W_*+(1-\lambda)k\max W_i\). Give a virgin copy half
this upper bill; its root can erase it in one S move. Schedule across
copies using the largest of this virgin bill and an active group's
largest discounted slot price. A P activation or a P visit to an
active copy is paid by the preceding S choice. For \(b\) effectively
small the active temperature can exceed the virgin bill; add
\(\max W_i\) to each virgin bill to cover any immediate post-activation
temperature, an error already negligible in the diffuse limit. Recall
the actual linear-bill normalization is a **quarter**.

Conversely suppose every set of \(s\) live labels admits a legal
\(k\)-pack. In a sum of \(J\) initially identical macro copies, P
first activates fresh copies whenever any remain. S can kill at most
one virgin root per turn. If S spent \(t\) of these turns on already
activated copies or missed the macro clock, P gets at least
\((J+t-1)/2\) activated copies. Initial gains need not be credited
yet: view labels P took as already protected. An early active
S deletion costs at most \(\max W_i\) each. In the remaining live
pools apply the threshold rule **across pools**: on each P turn choose
the available legal \(k\)-pack with globally greatest minimum weight.
For each threshold, each pool can strand at most its own top \(s\)
slots, since while any pool has \(s\) qualifying slots the chosen
pack also qualifies. Stronger P moves that already protected slots do
not hurt. With \(W_s=\sum_{j\le s}W_{(j)}\), total claimed weight
is at least
\[
 \lambda[(J+t-1)(W_*-W_s)/2-t\max W_i]-O(\max W_i)
\]
in the nontrivial regime \((W_*-W_s)/2\ge\max W_i\).
If a player makes off-core moves, one insisting side can finish in
\(O(J(b+1))\) actual turns; charge the contaminated rows as above.
Take \(J\to\infty\).

Accordingly, when top-\(s\) column weight, summed row maxima, and the
finite shared-phase row error are all \(o(W_*)\), and a robust \(k\)-pack
reserve is available, the depth-three fiber mean is
\[
                      (\lambda/8+o(1))\,W_* .
\]
This is **exactly the diffuse static product price** (outer half,
small-column capacity, high-row half, terminal-leaf half). The individual
pair guard can have the extensive effect in (1) of `depth-three-core.md`
precisely outside this conclusion. This theorem does not assert that
the initial full board meets either regime; trajectory-dependent
concentration, coatom spoilage, and overlapping support phases remain
the places to look. If row bottoms are also scored, their known
one-half contribution per resolved row is separate, as in the
two-column calculation; treating it as a column loss is wrong.
