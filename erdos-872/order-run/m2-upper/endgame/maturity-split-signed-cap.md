# Maturity split removes the mixed-low prefix ratio on the old clock

**Verdict.** The split works for the old mixed fee book, on its
formal live high inventory and with its ordinary footprint routing.
The key is stronger than “the cap happens to drop later discounts”:
every near coupon used in its \(G_{1:h-1}\) cap is a **strict
proper-support predecessor** of an active fee at the first
incomplete head \(h\). Thus it can attenuate a still-pending
forecast, even when marked. The post-maturity full reservation
does not multiply that prefix. A uniformly funded pending forecast
then stays proportionally small at every marked snapshot. Actual
matured expenses need not be proportionally small.

## 1. What is before maturity

At an active mixed window with first incomplete high head \(h\),
its physical ordinary support contains **all labels of heads
\(1,\ldots,h-1\)**, as well as a low pivot. A pure exterior near
coupon grouped by its minimum in some head \(v<h\) uses only
labels of those complete preceding heads. Its ordinary support
is therefore a strict proper support of the mixed window.

The `round-05-cutoff-game` rolling-frontier invariant says that
every strict proper support of an active support is already
settled. It is the relevant invariant here, not a claim that
every earlier numerical genus of fee is resolved. A smaller
physical attacking projection has its own earlier first-incomplete
head and its own charge. A direct premature hit before activation
belongs to the old raw-prehit error, not to an accelerated
maturity of this regular mixed window. As in
`round-05-near-socket`, all larger pivots' far filters have
already been introduced. Consequently **all factors of
\(G_{1:h-1}\)** are established predecessors of this fee.

`round-05-near-socket` permits genuine signed near discounts
even after replacing a forecast by an actual expense; its prose
does not say all such discounts were already absent in the live
book. But its **coarse upper formula** only needs the prefix
above. Drop every other near or far discount on the negative
side if necessary. Keep the unchanged mandatory halves.

There are two safe ways to choose maturity units:

* Book individual mixed windows. The old dyadic window exchange
  provides a bin-stable upper allotment to each possible window;
  its first routed debit closes that window. Replace its
  allotment by the actual expense at that time.
* If only an aggregate head or queue cap is available, mark
  its whole prebook **senior at its first regular active
  incidence** (or activation after its prefix is settled).
  Carry any still-uncertain portion at full later negative
  price, just like an incurred item, until its true close.
  This forgoes some otherwise possible matched forecasts but
  avoids dividing a shared cap into unsupported refunds. It
  is still exactly the same coarse head cap.

Maturity is defined on each actual continuation descriptor and
its routed fee, not by the first activity on some other
physical row or sibling. Terms sharing one marked slot can
therefore have different maturity states.

## 2. Exact snapshot ratios

For one formal terminal descriptor \(x\), let \(W_x>0\) be its
raw gross and ignore settled successful indicators. At a
snapshot let \(N\), \(A\), and \(H\) denote its unresolved near
coupons, far filters, and mandatory halves. Write near prices
\(\beta_i^+\) (enhanced where certified), raw far prices \(a_i\),
and positive far prices \(p_i=(1-\omega_i)a_i\). Its pending
positive gross is
\[
 w_x=W_x\,2^{-|H|}\prod_{i\in N}\beta_i^+
                         \prod_{i\in A}p_i .
\]
For a mixed forecast \(j\), let \(C_j(x)\) be its nonnegative
raw upper coefficient, and \(N_j,A_j\) the near/far events
guaranteed to precede its maturity. Use at least the prefix
events of Section 1. Its still-pending term is
\[
 f_{j,x}=C_j(x)\,2^{-|H|}\!
         \prod_{i\in N\cap N_j}\beta_i^+
         \prod_{i\in A\cap A_j}a_i.
\]
For events with ambiguous precedence, it is safe to omit their
negative factors up front if the old coarse cap did not use
them. Such a pending term is already *fully reserved* at that
event, rather than “shared” for local transport.

On a still-formal-live tag the exact ratio is
\[
 \frac{f_{j,x}}{w_x}
 =\frac{C_j(x)}{W_x}
 \frac{\displaystyle\prod_{i\in A\cap A_j}(1-\omega_i)^{-1}}
 {\displaystyle
       \prod_{i\in N\setminus N_j}\beta_i^+
       \prod_{i\in A\setminus A_j}p_i}.
\]
This is nonincreasing as successful decisions resolve, with
the respective coefficient and snapshot fixed. A shared
near event and a mandatory half cancel exactly. A successful
shared far event decreases the ratio by \(1-\omega_i\);
on a surviving tag it does **not** spend an additional
relative haircut. A nonshared successful event increases
positive conditional gross without increasing this forecast.
Maturing an item removes it from the pending sum. A failed
formal tag can release its own forecast only if that fee
will no longer be billed to it; a known low ban is normally
kept in the signed book and is not such a deletion.

At block entry use the **bin-profile pointwise** old prebook
bound, not an average over chosen tags. With
\(M_x=2^{-D}W_xG^+_{1:D}(x)\), write the positive initial
gross as at least \(\xi M_x\) and the incident mixed forecasts
as at most \(\kappa M_x\). For \(\kappa\le\theta\xi\) this
gives \(\sum_j f_{j,x}\le\theta w_x\) at entry, and then at
every later live snapshot by the ratio formula. The proper
relative bound is \(\kappa/\xi\), not \(\kappa\). The old
terminal reset can make \(\theta\) as small as any **fixed**
constant; it need not counter an accumulated repricing factor.

At a marked decision put all shared pending terms into
\(F_x\) and all mature or fully reserved unshared terms into
\(L_x\). In the after-event units the pending entry is
\(\beta^+(w_x-F_x)-L_x\). The same ratio bound holds in these
after-event units because the shared factors are removed
together. Its effective positive stake is in
\([(1-\theta)w_x,w_x]\). Actual success gains
\((1-\beta^+)(w_x-F_x)\); actual failure loses at most
\(\beta^+(w_x-F_x)\). Sum terms only after this split, even
on shared physical slots. A gross comparison \(a\le w\le A\)
therefore becomes \((1-\theta)a\le w-F\le A\). In the
priced-tranche test it costs
\(-\log(1-\theta)\) in the logarithmic spread.

## 3. Can forecasts and actual fees live on the same incidence?

Yes for the **formal** whole-bin high inventory of the old
mixed-row proof; no for an arbitrarily thinned physical set.
Only the forecasts have a pointwise budget. The actual fee
can concentrate on one low label, and at maturity needs only
an aggregate inequality on the *same frozen conditional
fiber*. The old max-over-low-pivot exchange is exactly a
way to obtain it:

* fix the supporting high assignment and its prior high-only
  outcomes, and exchange the maximizing low pivot over its
  original fine bin in the safe shell;
* these high-only outcomes, whether chosen adversarially from
  weights or not, remain identical under that swap, since the
  physical predicates do not read the changed low identity;
* the count of aligned windows per bin member gives the old
  \(K s_i/(t_hXR_{h-1})\) multiplier. Summing the old lower
  support count over \(i\) turns it into \(K E/(t_hXR_{h-1})\)
  per supporting expanded profile (constant conventions as
  in `round-04-two-block` and `round-06-composite-game`).
  All prefix discounts and any applicable mandatory half are
  the same in that exchange. By omitting post-maturity near
  discounts, no claim of a future low-conditional near fraction
  is needed when replacing the forecast by the actual charge.

The price coefficient can be made bin-stable using the
uniform upper \(E/(WA)\) for the applicable old child profiles;
the real inherited arbitrary incidence is not averaged into
\(W_x\). The nominal whole-bin child library in
`round-09-residual-interface` supplies common gross under a
within-bin swap. Expanded-shell spill outside the credited
fiber must still be paid as in the old shell/escrow argument,
or trimmed with a bin-stable buffered admission; it cannot
be charged to vanished labels at the new marked epoch.

In particular do not filter that gross incidence by a
previously known low-identity ban. Keep that ban as an
**incurred** price, and exclude only the proposed physical
skinnies that contain its paid projection. This is already
the rule in `round-05-near-socket`. Conversely a cleared
high-only ban deletes the whole formal tag (or row) at its
legitimate introduction; an exchange of a low pivot does not
change this high-status event. Its old-ban ghost is retained
in the *saved positive inventory for error vouchers*, not
resurrected as a live marked stake. Release its prospective
forecast only if its future charge path really closed.

Why this distinction matters: a low-pivot window can have
actual fee \(m\varepsilon\) concentrated on one of \(m\)
same-bin entries and be funded by forecasts of
\(\varepsilon\) on each. Deleting the other entries by a
low-identity veto and refunding their forecasts leaves
\(\varepsilon\) to pay \(m\varepsilon\). A small pointwise
forecast ratio is not a pointwise bound on the later
realization. The conditional whole-fiber swap, or a budget
for precisely this missing incidence, is essential.

## 4. Resulting coarse end equations and limits

Keeping shared prices until maturity gives the old mixed
cap per mask, with only positive prefix prices:
\[
 2^{-D} K E\,\frac{G^+_{1:h-1}}{t_h X R_{h-1}} .
\]
There is no \(\Lambda_{<h}\). All the prefix factors have
already been serviced while the fee was shared and pending.
Dropping every post-maturity near attenuation was already
allowed in this coarse expression. In the previous audit
notation \(b_h^+=2^{r_h}u_h/g_h^+\),
\[
 T_D=\sum_h\frac{(2^{r_h}-1)u_h}{t_h g_h^+}
                 \prod_{v>h} b_v^+,
 \qquad
 W'\ge 2^{-D}WG^+_{1:D}(\xi-K z_0T_D).
\]
Old inherited low \(P_i\)'s were full at block entry except
for the mandatory halves: \(P_i'\le2^{-D}P_i\),
\(Q_i'\le2^{B-D}Q_i\). They belong on the senior side of a
mark, not in its small pending forecast. An actual high-only
ban at its introduction loses at most the then prospective
**positive** suffix main, regardless of the refunded
liabilities; its cap remains \(2^{-D}WG^+_{h+1:D}\) under
the old removal order. This preserves the old \(E'\) and
\(S_D\) with \(g^+\). One must not create a new “future
high-only ban forecast” with this argument: that is a
positive deletion cap if a ban actually occurs, not a term
whose discounted budget was promised in the pending ratio.

Thus the maturity split avoids the prior prefix obstruction
without a use of the rank-tail repricing mean. It still
requires the actual matched clock: if the new mark permits
emergency maturity before a proper-support predecessor,
precharges an existing old debt twice, removes a low-identity
fiber before the swap, or spends a pending branch refund on
an unrelated physical job, the above proof no longer pays it.
None of the algebra renders an unscored physical guard
optional on a separate still-live liability path.
