# A soft incoming-state gate has bounded distortion on any common future

This is a property of a proposed *nominal* reward rule, not an
assertion that the actual signed game already pays that reward.
It avoids comparing two unrelated values that can differ by
\(\exp(\epsilon D)\) merely because the horizon is long.

Choose \(3<A< (397/250)^{5/2}\) and
\(4<B<(44/25)^{5/2}\) with \(B>A\), e.g. \(A=3.10,\ B=4.05\).
Process each completed root with rank \(r\), residual \(u\), by
\[
       S' = B^r u + A^r u S .
\]
Starting at zero, this dominates both earlier ledgers (up to absolute
constant factors where polynomial active-axis counts were included).
For the angular hole sum this follows termwise from its formula and
\(A>2,\ B>4\). For the ideal earlier-proper slack sum \(A(P)\),
keep the symbol \(S\) separate from that earlier ledger. For every
proper older subset \(U\) and every subset of the new root \(V\),
one has \(C_{U\cup V}\ge C_U/2\), by the same high-slack/old-duplicate
argument as for the incoming prime; the new atoms total at most the
incoming budget \(R\). The empty \(V\) needs no factor two. For the
full older prefix and proper \(V\), the local remaining one-copy
slack is at least \(2^{-r}\). Consequently
\[
     A(P+\mathrm{root})\le (2^{r+1}-1)u A(P)+4^r u ,
\]
and \(A^r\ge 2^{r+1}-1\) for \(r\ge1\). A quantified positive
fraction of earlier states is bounded using the preceding angular
endpoints and long-interval tests. A shared prime reset with small
enough \(u\) can then make \(S'\) as small as a fixed marked threshold.

For \(0<\delta<B/(2A)\), give an otherwise permitted local marked
occurrence a putative log bonus
\(\epsilon\,\psi(S)\), \(\psi(s)=(1-s/\delta)_+\), evaluated at its
start after the incoming reset. The other local recognition rules
may read a fixed bounded number of neighboring roots, and can read
the deterministic position or common distance to the word end.
They must be the **same** on a common future except for a bounded
number of windows crossing its cut.

Consider any two starting values \(s\le s'\) and the same arbitrary
future of any length. Write \(b_i=A^{r_i}u_i,\ x_i=B^{r_i}u_i\).
The state difference after time \(j\) is
\((s'-s)\prod_{i\le j}b_i\). For any nonempty segment ending with
the *smaller* state \(<\delta\), the product of its \(b_i\)'s is
at most \(\delta/q\), \(q=B/A>1\): its first affine intercept alone
contributes
\((x_1/b_1)\prod b_i\ge q\prod b_i\).
Number in chronological order the times where the smaller state
could earn a bonus, discarding the possible initial time first.
The product until its \(h\)-th such time is bounded by
\((\delta/q)^h\), since the intervening segments are nonempty.
When the smaller state is above \(\delta\) neither earns; at other
times the difference between their \(\psi\)'s is at most the state
difference divided by \(\delta\). Hence on the entire common future
\[
 0\le \sum\psi(S_i(s))I_i-\sum\psi(S_i(s'))I_i
       \le 1+\frac{s'-s}{q-\delta}.
\]
Here \(I_i\in[0,1]\) is the common local eligibility indicator;
independent past-root flags at the splice add only their bounded
number of possible crossing windows. No mixing, rank cutoff or
good typical path was used for this distortion bound.

**Application to a putative enhanced partition.** On a foreign
fiber after its intrinsic E exit, use the maximal enhanced
continuation from fresh \(S=0\) for the upper. On the marked
\(d\mid E\) lower compare its true continuation to the same fresh
one: from a bounded incoming \(S\), the state after \(d\) is
bounded, and after \(E\) it is \(O(1)\) if the marked outgoing
fraction is chosen \(v_*\asymp a B^{-r}\) times a sufficiently small
fixed factor. This still costs only \(O(r+\log r)\) in log raw mass.
All completed local bonus windows within the foreign intrinsic
prefix cost at most \(O(\epsilon\log r)\), because its head count
is \(O(\log r)\). These estimates leave the *same enhanced*
fresh-state future partition just as in `factored-fiber.md`.
Prepending one clipped prime gives the usual lower ratio for
successive fresh partitions; dropping cross costs and using
monotonicity gives the upper ratio. There is no secular
\(\epsilon D\) difference. Record-length cutoff conditions based
on the remaining horizon can be defined inductively from already
computed shorter fresh partitions. The free-tail bound likewise
survives sufficiently small \(\epsilon\), costing at most
\(\exp(O(\epsilon)+\epsilon j)\) on a tested \(j\)-root interval.

It is enough for an aggregate won tranche to contain a positive
fraction of good forward-angular tails. The *promised* small
bonus need not depend on the entire forward angular sum: the
bounded total-to-marked ratio allows that good tranche to pay a
smaller bonus on all marked tickets of the row. This avoids
making completed earlier bonuses depend on an arbitrarily far
future. Still needed are frozen physical stakes after the actual
prior predicates, mixed and near routing, and the preservation
of actual per-tag signed liabilities under any proposed payout.
