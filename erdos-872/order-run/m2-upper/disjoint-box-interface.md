# Coherent pair and triple guards from the weighted old obstruction count

**Actual one-context endpoint theorem.** Fix a squarefree anchor \(s\)
and \(m\) other distinct prime labels \(q_i\) with \(s q_i\in D\).
Assume every union of at most \(B\) of the pivot labels fits with
\(s\) in the integer capacity. Existing S generators dividing such
donors project to a family \(\mathcal F\) of pivot subsets of size
at least two. Include generators over **all** proper subcontexts
of \(s\), not only those with \(s\) itself. Duplicate footprints may
be removed. Define the weighted old-guard intensity
\[
     \Lambda_b=\sum_{F\in\mathcal F}
               \frac{\binom b{|F|}}{\binom m{|F|}} .
\]
This is the expected number of old guards contained in a uniformly
sampled \(b\)-set. Sets larger than \(b\) contribute zero.

For \(L=\lfloor B/3\rfloor\ge2\), \(m\ge6L\), write
\(\Lambda=\Lambda_{3L}\). With an arbitrary S move between P turns,
one P preparation can secure all but fractions
\[
 \begin{split}
 \text{of anchored pairs: }&
           O\!\left((1+\Lambda)/L^2 + L/m\right),\\
 \text{of anchored triples: }&
           O\!\left((1+\Lambda)^{3/2}/L^{3/2}+ L/m\right).
 \end{split}                                                     \tag{1}
\]
For pairs alone \(L=\lfloor B/2\rfloor,\ \Lambda=\Lambda_{2L}\)
suffices. The constants are absolute. One may discard \(<L\)
labels before partitioning: the fraction of pairs/triples thereby
lost is \(O(L/m)\). Choose the discarded labels uniformly with
the partition, so the unconditional marginal of each resulting
full block union is uniform among the original \(m\) labels.
Use this joint random choice below. No assumption of only \(O(m)\) previous moves or
of a pre-existing simultaneous reserve across coatoms is made.
This strength is conditional on the actual value of \(\Lambda\),
not a uniform estimate for it on the opening board.

## Disjoint box completion, with no size logarithm

Suppose \(t\) Cartesian boxes of rank at most \(r\) are disjoint
as sets of cells. Every box can be played if it avoids the recorded
holes. There are \(h\) old holes, and at most one effective new hole
per S turn. Each affects at most one active box. A hole projected
from a larger obstruction may forgo one genuinely live cell.
P can cover every other cell by **disjoint owned boxes** in at most
\(2^r(t+h)\) turns, with an extra \(2^r\) allowed for an opening
S move. A previously owned donor is a free witness and cannot hurt
this bound.

In an affected box delete the offending cell \(x\) by partitioning
the rest according to its first differing coordinate. The first
child has one coordinate set \(A_1\setminus\{x_1\}\) and all the
later sets unaltered; the second fixes \(x_1\) and uses
\(A_2\setminus\{x_2\}\); continue. Ignore singleton coordinates
and empty children. If \(d\) sides had size at least two, the
\(j\)-th child has at most \(d-j+1\) such sides. Give a box of
that dimension potential \(2^d\). Each old hole increases potential
by less than \(2^r\). After a new hole P takes a maximum-potential
active box: it removes at least the first child's potential. The
other children have total potential at most
\(\sum_{j=2}^d2^{d-j+1}=2^d-2\). This works even when the first
side had length two and two child dimensions coincide. A singleton
deletion decreases potential outright; a miss only gives P a free
turn. Total potential therefore pays for every P move. Later S
actions that affect only cells already declared holes need no
response. The disjointness of the protected boxes, not just the
move count, will matter one rank higher.

## Random coarse blocks and protected groups

Select \(T=\lfloor m/L\rfloor\) disjoint coarse blocks of \(L\) labels
uniformly at random, leaving any remainder unused. For \(j=1,2,3\)
the expected total old incidences over all \(j\)-block unions is
\(\binom Tj\Lambda_{jL}\). Choose a partition on which the three
normalized counts are each \(O(\Lambda)\), by averaging their
nonnegative sum. Thus an old generator can be plentiful globally
while cheap against prospective donors.

Inside each coarse block, project its old guards onto one arbitrary
pair of their pivot labels. If there are \(h_i\) such guards, the
resulting graph is colorable with \(O(1+\sqrt{h_i})\) colors:
its degeneracy is at most \(\sqrt{2h_i}\). The resulting independent
classes are legal candidate groups. In total they number
\(O(T(1+\sqrt\Lambda))\) by Cauchy–Schwarz. Secure all their
anchored group products. A new generator intersecting this
collection effectively lies entirely in at most one pending group.
It contains at least two pivot labels. Split one of these off as
a singleton, and the remainder is no longer hit by that generator.
Give each pending nonsingleton potential two and singleton potential
one, and always take a maximum-potential pending group. A hostile split
paired with that choice decreases the potential by at least one.
The singleton witness is already down. Already-secured groups can
be recorded without cost. At the end there are
\(G=O(T(1+\sqrt\Lambda))\) disjoint true groups (one new group per
split). All their single-group anchored donors are down.

## Pairs: a full disjoint decomposition

For each pair of distinct true groups, make its table of cross pairs.
Every generator that can hit one of these tables has pivot footprint
in exactly those two true groups; a one-group generator would divide
an owned group. Project to an arbitrary one of its crossing cells.
It is charged to at most one table. The number of distinct old
generators that can do this is \(O(T^2\Lambda)\): they lie in at most
two coarse blocks, hence in a counted two-block union. Include at most
\(O(G)\) generators from group preparation. The disjoint completion
lemma, applied **globally** to the \(\binom G2\) input tables, takes
\[
            P_2=O(G^2+T^2\Lambda+G)=O(T^2(1+\Lambda))
\]
turns. The same bound holds for the total number of recorded witness
rectangles, including free witnesses (count each removed box as one
unit of the potential). Only old, preparatory, or new holes can be
missing cross pairs. Pairs within a group were already down.
This proves the pair bound. If the theorem is used inside one
anchor, no direct S action is simultaneously charged to several
two-group tables of that anchor.

## Triples: join the actual coatom witnesses

Ignore triples having two labels in the same true group:
there are \(O(Lm^2)\). A missing cross pair compromises at most \(m\)
triples, contributing \(O(mT^2(1+\Lambda))\) more exceptions.
For a triple of distinct true groups \(a,b,c\), let \(t_{ab}\) denote
the number of pair rectangles just secured, with
\(\sum_{a,b}t_{ab}=O(T^2(1+\Lambda))\) for the symmetric ordered
matrix with zero diagonal.

Intersect the \(a,b\)-, \(a,c\)- and \(b,c\)-witness rectangles,
coordinate by coordinate. The nonempty results are disjoint triple
boxes and cover every triple cell with all three of its pairs in
the recorded covers. Each resulting box has its **entire pair-of-
sides union** down at every coatom, not just a dense set of pair
cells: each union is contained in the actual secured rectangle
donor for that facet. There are at most \(z=t_{ab}t_{ac}t_{bc}\)
refined boxes. Skip this group triple when \(z>L^3\), charging its
at most \(L^3\) cells instead. The sum of processed boxes and skipped
cells is at most
\[
 \sum_{a,b,c}\min(z,L^3)
       \le L^{3/2}\sum_{a,b,c}\sqrt{t_{ab}t_{ac}t_{bc}}
       \le L^{3/2}\Big(\sum_{a,b}t_{ab}\Big)^{3/2}.
\]
The last inequality is triangle Hölder (or the matrix
Hilbert–Schmidt bound \(|\mathrm{tr}(U^3)|\le\|U\|_F^3\) for
\(U_{ab}=\sqrt{t_{ab}}\)).

A generator intersecting any retained donor must meet all three
groups, by the proper unions just witnessed. Choose one label from
each group in its footprint. The resulting cell belongs to at most
one retained box by disjointness. An old such generator lies in at
most three coarse blocks, so \(O(T^3\Lambda)\) old generators are
relevant. At most \(O(G+P_2)\) more generators were added during
preparation. Apply disjoint rank-three completion globally. Its
turns and its missing cells are
\[
 O\!\left(L^{3/2}T^3(1+\Lambda)^{3/2}
                 +T^3\Lambda+G+P_2\right).
\]
Divide by \(\binom m3\), and include the earlier exceptions, to
obtain (1). A projection to one artificial hole may be made only
when a generator is capable of hitting the original proposed
donor: generators contained in already owned proper faces are
impossible. This is why counting a capture at just one coatom
would not prove the result.

## Scope and checks

`weighted_pair_interface.py` checks the exact coarse-block incidence
formulas and simulates legal guarded endpoints, including old
rank-three and higher generators. `disjoint_box_guards.py` checks
1,364 dimension/side patterns, 150 adversarial dynamic games, 150
disjoint pair-witness joins and 160 exact triangle inequalities.
Neither is a numerical fit to an exponent.

If different historical contexts have uniformly bounded \(\Lambda\)
and capacities growing like \(2^h\), the resulting pair and triple
deficits are summable even with \(2^h\) contexts at distance \(h\).
The theorem does not give that uniform intensity for arbitrary
ranks, or authorize summing preparations over overlapping contexts.
Ordinary first moments of the number of refined facet witnesses
also do not automatically suffice one rank beyond triples.
