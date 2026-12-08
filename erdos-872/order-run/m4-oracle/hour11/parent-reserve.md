# Detach all premiums at their common parent, then redeem a pooled shadow

There is no per-fine-band inequality after an \(L^1\) cut. There is
a *same-parent* inequality, in terminal units, with a reserve present
from the start. It leaves the deterministic reward law on **all** tags
unchanged before the parent is selected.

## The two absolute integrals that have to be compared

At a retained, formally entered marked parent \(P\), write \(\nu\)
for normalized base parameter measure on its synchronized chart.
Use the post-weighted measures: after removing the mark's *own*
prospective log factor, let \(\ell_F\) be the good-sector marked
lower density and \(u_F\) the total released upper density including
foreign tickets. Multiplying back the single omitted factor would
cost at most \(e^\epsilon\), not \(e^{\epsilon d_*}\). Include the
same prefix normalization in both densities.

For example, suppose the uncut center has \(\ell_F^0\ge a_P\)
simultaneously on a set of measure \(\rho_0\), \(u_F^0\le C a_P\)
there and \(\int u_F^0\,d\nu\le C a_P\) on the **whole promised
chart**. These follow in the full uniform comparison case. Suppose
pruning gives both \(L^1\) errors at most \(\zeta a_P\) per
signature, conditional on this same retained prefix. Pick \(\eta>0\)
inside the tranche spread margin. Then good whole-template cells
with \(\ell_F\ge(1-\eta)a_P,\ u_F\le(C+\eta)a_P\) for all \(F\)
have measure at least \(\rho_0-2Q\zeta/\eta\). Meanwhile
\[
   \sum_F\int u_F\,d\nu\ \le\ Q(C+\zeta)a_P .
\]
The last upper includes *all* the exceptional parameters, not just
the tested pool. A positive common set without this integrated upper
is not enough.

These are monetary measures on parameter space, not head counts.
For fixed \(g\), multiplying a per-pinned-slot stake by its marginal
number \(M_{gF}\) gives the corresponding intensity mass. The prime
product in \(M_{gF}=\prod_i m_i\) cancels the inverse product in
the normalized child stake at a pinned slot. The per-template
integration element is, up to common units and bounded chart
Jacobians,
\(\prod_i\sum_{p\in I_{i,F_i}}1/p\asymp
\prod_i [\log(1+\eta_{\rm bin})/\log p_i]\).
This is comparable to base-cell volume uniformly across the chart,
even when the *numbers of slots* differ by a power of \(N\).
Equivalently define the intensity as the pushforward of the actual
financed terminal measure; sum all slots, rather than comparing
per-slot values across different \(g\)'s. Keep fixed geometry/
Jacobian constants in \(C,\kappa\) below.

Use *actual whole-bin integrated* nominal upper/lower tables to
test good \(g\), not values of an \(L^1\) density evaluated at bin
centers. One implementation is to compile the unpruned finite
angular-safe macro into bin cells first and perform the backwards
conditional angular thinning on the finite tree itself. For fixed
finite horizon, approximation errors of marked/upper joint
intensities as functions of (prefix,base) need only be \(o(1)\)
in integrated absolute units: discard bin-prefixes of large
conditional error as additional bad leaves in the backward prune.
At fixed \(d_*,s\) their probability can be made
\(o(s^{d_*+1})\) by the final bin precision. Sum over the finitely
many center levels. Multidimensional cell averages converge in
\(L^1\) for each of the finite integrable densities; take genuine
safe interior cells for the physical angular/cap predicates and
pay their ordinary boundary error before pruning. Original step
coefficients and PNT product counts must realize those joint
measures. Do not sample a merely measurable normalized recursive
thinning at rational representative points.

## The operation on the real ledger

Immediately **after** the actual mandatory declaration of \(P\),
before any local cheaper pure H face is opened, remove only the
current parent's promised multiplier from all its local positive
tickets. Keep every still-future mark in the genuine after-prices,
and keep all already incurred vouchers and senior negative
reserves whole. Relative to the originally enhanced book the
instantaneous loss is at most
\[
  (e^\epsilon-1)\sum_{g,F,\ e\in gF}
               W^{>,{\rm nom}}_{\rm marked}(e)
       \ \le\ (e^\epsilon-1)Q(C+\zeta)a_P
\]
in the same normalized terminal units. Earlier unresolved *ordinary*
factors and physical declarations at that moment are at most 1;
any remaining positive marks are already in the quoted after-price.
Each actually marked tag identifies one designated face. Thus
this overpays even marked branches that will be extinguished.
Crucially, perform this one operation, **not** a separate request
for cash at each later \(t_g\).

Replace that premium at entry by a shadow on the original good
templates preseeded by their actual older receipts. A complete donor
has weight \(\mu_g=a_gM_g/P_g\) as in `physical-dispatch.md`.
Give it provisional reserve
\[
       c_{\rm tr}\mu_g\,2^{-k_{\rm cheap}(D)}
\]
where \(k_{\rm cheap}\) counts its still uncredited required cheap
faces across the remaining ranked strata; zero on a spoiled donor.
Choose \(c_{\rm tr}>0\) no larger than the uniform *future*
conversion furnished by the no-gray tranche: when this template
starts its true \(t_g\) clock, the actual fresh high/low potential
on its threshold substock is at least \(c_{\rm tr}\sum_{\rm ready}
\mu_g\). This follows from the uniform lower on the threshold,
fixed fraction pigeonhole, \(2^{-Q}\), and normalized degree
bound, even though the identities and threshold are not yet known
at entry. This is a contingent shadow in the proof, not an attempt
to spend an actual acquired terminal twice.

The stopped cheap-face comparison works with all later cheap
faces in the exponent: on the current stratum those are fixed
exponents for its donor. A P anchor gains its current marginal,
paired with the next effective S strike in its class; only the
ordinary codegree errors and one unpaired strike per open class
are lost. Distinct \(b_I\) groups may progress asynchronously.
At each group's own \(t_g\), substitute its actual high/low
potential for *that group's* remaining provisional reserve.
The priced switchback converts it to actual scalar after-value
as it runs. Other groups keep their own shadow; extra P collateral
is formally deferred. Thus the combined base ledger plus open
shadow, less its stated monetary errors, has its guarantee from
entry until all these clocks finish. The initial reserve is at
least \(\kappa(1-\eta)(\rho_0-2Q\zeta/\eta)a_P\) up to the
global prehit account, with \(\kappa\) including the finite
cheap factors, actual older/hidden first-loss allowances and
the tranche constant.

All the \(t_g\) and cheap strata here are **below the smallest
next compulsory head** at the same formal parent, with a common
frontier gap. Register the funded chart and its shadow jobs even
if other cash support is subsequently exhausted. No intermediate
choice of a different child, another parent or the angular output
can suppress the good clock. Hence a bad early fine band need not
borrow from a favorable **later unrelated** band: its promise was
replaced before either band opened by one already guaranteed
parent portfolio. Nothing is transferred across parents. If a
compulsory branch is possible between the bands, this argument is
false: the branch can eliminate all the supposed paying stock.

Choose the original promised \(\epsilon\) with slack in
\[
 (e^\epsilon-1)Q(C+\zeta)
     <\kappa(1-\eta)(\rho_0-2Q\zeta/\eta).
\]
Pick it from the uncut constants with spare factor, before seeking
the profitable compact center. Then take predictive \(s\) to
give the required \(\zeta\) at that fixed center. No reduction of
the already proved center gap after its rank truncation is needed.
An externally prescribed larger \(\epsilon\), mere positivity of
a common set without its booked upper, or a posterior available
only after a distinct parent has opened has no such guarantee.
