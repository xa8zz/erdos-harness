# One joint shadow draft across the sibling packet guards

**Scope.** This is a deterministic physical primitive for a single
active original support and repeat-size band. It proves the
multi-test, stopped-time inequality for M3's joint-potential idea
and explains how ordinary signed service runs concurrently. No
independence of two previously selected packet rows is assumed. A
new whole-game exponent requires the full menu, pressure sign,
cross-support guard ledger and restart, not this lemma alone.

## The finite draft

Let the number of axes and the largest packet size be bounded by a
fixed \(K\). Every axis \(i\) has \(m_i\) ordinary labels and
\(\asymp_K m_iq\) individual packets of a given feasible channel.
At most \(O(q)\) packets contain any one label; **at most one**
contains two distinct specified labels. The globally fixed affine
system has exactly these properties. Constants below may depend on
\(K\), and \(\min m_i\) tends to infinity much faster than any
fixed power of \(\log n\).

On this one physical footprint form a single shadow vertex board.
A width-one vertex specifies one packet in each bin of a nonempty
repeated set \(R\), one actual label in every other bin, and the
already fixed mandatory prefix. All concrete ordinary rows of all
such signatures in the band belong to **the same draft**.

A test \(t\) fixes a nonempty set \(A\) of varying axes, a channel
for each, and concrete ordinary labels outside \(A\). Its ambient
population is the set of independent full packet tuples on \(A\);
write
\[
 n_t=\prod_{i\in A}m_i,\qquad N_t=\prod_{i\in A}|\mathcal H_i|
          \asymp_K n_tq^{|A|}.
\]
Choose a subfamily of these tuples. Each tuple is a hyperedge whose
vertices are the required joint width-one projections: on nonempty
\(R\subseteq A\) retain the whole packet, and on \(A\setminus R\)
choose one ordinary endpoint per axis. The number \(h\) per
hyperedge is bounded in terms of \(K\); duplicate **physical**
vertices are identified. Some projections can be omitted if already
paid. Test families may overlap without restriction.

Give a compatible vertex of signature \(R\) an ambient degree
envelope \(d_t(v)=C_Kq^{|A|-|R|}\), zero for incompatible vertices.
Then
\[
 \sum_vd_t(v)=O_K(N_t),\quad
 \sum_v d_t(v)^2=O_K(N_t^2/(n_tq)),\quad
 d_t(v)/N_t=O_K(1/(n_tq)).
\]
Indeed there are \(O_K(n_tq^{|R|})\) vertices per signature.
For distinct vertices \(u,v\), their codegree in the ambient tuple
space is
\[
 \operatorname{co}_t(u,v)
     \le C_K [d_t(u)+d_t(v)]/q .
\]
If one signature has strictly more repeated bins its entire degree
suffices. Equal-size distinct signatures together fix another packet.
Equal signatures with distinct specified packets are incompatible,
unless only an ordinary coordinate differs: two different
endpoints in that coordinate also fix its packet. This argument
applies to partial packet projections, not just to full Cartesian
vertices. Choosing envelopes rather than actual surviving degrees
allows arbitrary edge deletions.

Player P may take one unowned vertex, and an adversarial S event
can remove one. For each test set
\[
 \Phi_t=\sum_{e\text{ not S-hit}} 2^{-|e\setminus D|},
\]
where \(D\) is the set of shadow P vertices. Tests can be **deleted**
at any time; none must be inserted after initialization. Give them
priors \(\pi_t>0,\ \sum\pi_t\le1,\ \log(1/\pi_t)=O_K(n_t)\).
Such priors exist if the number of tests per \((A,f)\) is
\(\exp(O_K(n_t)+(\log n)^{O(1)})\) and the number of parameter
classes has logarithm \((\log n)^{O(1)}=o(\min m_i)\).
At every stopping time every surviving test satisfies
\[
       \Phi_t\ \ge\ \Phi_t(0)-O_K(N_t/\sqrt q).
       \tag{1}
\]
In particular at least \(2^{-h}|E_t|-O_K(N_t/\sqrt q)\) of its
edges are **currently unhit**, even before the draft finishes. At
closure they are all-P edges if vertices on surviving unhit tests
have been exhausted.

### Explicit multi-rate proof

Use \(\lambda_t=n_t\sqrt q,\ l_t=\lambda_t/N_t\). If \(u\) is an
unowned vertex, \(g_t(u)\) is the sum of the current edge weights
over unhit \(e\ni u\), so taking \(u\) increases \(\Phi_t\) by
exactly \(g_t(u)\le d_t(u)\). After this, a loss at \(v\ne u\)
decreases it by at most \(g_t(v)+\operatorname{co}_t(u,v)\), with
both gains evaluated **before** the pair. The extra term is just
the increment of weights on edges meeting both vertices.

Track the prices
\[
 Z_t=\pi_t\exp\left\{
 l_t[\Phi_t(0)-\Phi_t]
 -\frac{C_Kl_t}{q}\sum_{w\ {\rm played}} d_t(w)
 -2l_t^2\sum_{w\ {\rm played}}d_t(w)^2\right\}.
\]
P chooses a vertex maximizing \(\sum_tZ_tl_tg_t(u)\). For the
P-then-S pair put \(z_t=l_t(g_t(v)-g_t(u))\), so
\(|z_t|=O_K(q^{-1/2})\). With \(C_K\) large, the log price ratio
is at most \(z_t-z_t^2\): the codegree is paid by the first
compensation and \(z_t^2\le2l_t^2(d_t(u)^2+d_t(v)^2)\).
Since \(e^{z-z^2}\le1+z\) for \(|z|\le1/2\), the sum of prices
does not increase. If a test was deleted between the two moves,
its **zero** final price also satisfies the same upper bound using
its old gains. This is why deleting numerous high-weight tests
between moves does not undermine the greedy comparison.

The first unpaired S loss multiplies any price by at most
\(\exp(O_K(q^{-1/2}))\); an unmatched P move only improves the
potential. Treat one draft's P reply as preceding its **next**
S loss; between those two the only required operations are
prunings of tests. Harmless P collateral can be ignored in the
shadow. At a time immediately after an unpaired S event the same
one-vertex bound suffices. Dividing \(\log Z_t\) by \(\lambda_t\)
and applying the degree sums and prior gives (1). The estimate
is uniform in the entire legal choice of play, with no stochastic
independence assumption.

## Which tests stay true on the integer board

At the footprint/band's actual frontier activation pre-register
each allowed **ordinary** set \(W\) in the concrete original
\((A,f)\) grid: there are \(2^{n_t}\) choices. Include in \(E_t\)
only full tuples all of whose ordinary corners are in \(W\);
intersect with whichever already frozen preceding physical
projections the further donor requires. All needed strict earlier
supports of a common target must be closed by the actual
first-differing-support frontier gap. Lists of these preceding
*actual* predicates contribute \((\log n)^{O_K(1)}\) to log
test count along rank \(O(\log\log n)\) profiles; no arbitrary
Boolean function on a whole packet tuple is being registered.

An ordinary S kill, ghost, or formal exclusion at a group opening
**deletes every test whose \(W\) uses the excluded skinny**. A
later target using a currently viable \(W\), or using only physically
won retained skinnies, was never deleted. An inactive-footprint
prehit similarly records a true ordinary attacking corner through
the usual raw frontier charge; no surviving test can need it.

For remaining hits:

1. If S requires the genuine mixed/far ordinary-cell response,
   record the real attacking skinny and serve that cell. A shadow
   edge containing that generator necessarily contains the recorded
   corner in \(W\). All affected tests have just been deleted; no
   shadow response was spent or is owed. This applies to a
   repeated-minimum attack on a single actual ordinary cell as
   well as to an ordinary hit. A repeated generator crossing
   several such cells cannot divide the ordinary cell request.
2. A genuine repeat attack that can hurt a width-one shadow tuple
   names exactly one shadow vertex: in every repeated bin its two
   labels determine the line/channel and its single packet, while in
   other bins its label is fixed. If a repeated bin spans different
   packets it cannot divide any width-one tuple. A generator
   repeating in incompatible size bands cannot divide an admitted
   tuple. Duplicate nominations cause no second loss.
3. The repeat attack kills **no ordinary skinny**. Reply by the
   joint ES move in this footprint/band, allowing any active row
   and signature. A positive-priced vertex belongs to an unhit
   edge in a surviving test. Its strict physical lower guards are
   protected, none of its ordinary corners was lost, and any
   unresolved same-footprint spoiling generator would have named
   a vertex of that edge. Thus the slot is presently legal, or
   already down (continue virtually). Its still-live ordinary
   corners may be taken as free collateral. For an in-progress
   signed original row that collateral is not a scored S loss;
   retain wins of positive terms, ignoring negative collateral if
   desired. For other genuine scored turns the same statement about
   an **unhit** edge holds before any same-footprint partial
   overlays need to be frozen.

The potential therefore gives a positive legal full packet box in
each desired large top set once earlier guard masks leave a positive
raw fraction, even while the ordinary and auxiliary jobs run
concurrently. At normal closure, finish any positive-priced
eligible shadow vertex on a free turn until none remains. Each
such move owns one new shadow vertex; the setup census is
\(O_K(q^K)\) times original skinnies, within the strict
\(Y_{\min}^{o(1)}\) frontier budget for polylogarithmic \(q\).
For every surviving test, every vertex on an unhit edge is now
physically down, so these become permanent guards. Compare the
unsafe alternative: one-slot half strategies run independently at
two ordinary \(y\) labels need not have **any** common down
\(x\)-packet.

Once far holes are subtracted from raw tuples before finitely
many such intermediate operations, their \(2^{-O_K(1)}\) factors
cost **no multiplier in the scored coupon**. For each fixed
positive top-set fraction \(\delta\), positive density means at
least one legal \(b=\prod k_i\) corner offer. Ordinary S losses
get the top-set responses, giving \(b/(1+b)\) with the usual
\(O((\delta n_t+b+1)\max[w]_+)\) additive signed error.
