# Audit: precharging adds a prefix ratio to the mixed-low end cap

The local gross-only marked decision is valid once its expense is
actually prebooked. Its substitution into the old end equations
is not obtained by changing only the stationary drift of
\(2^r u/g\). The mixed-low term near the end sees a cumulative
**prefix** ratio. The tail result \(\mathbb E_Q f_{\ge r}\to0\)
does not by itself pay that term in the existing reset argument.

## 1. Two books and the relevant raw maxima

Use the M3 head convention, descending \(h=1,\ldots,D\), with
head ranks \(r_h\), \(B=\sum_h r_h\), residual fractions \(u_h\),
\(R_h=\prod_{v\le h}u_v\), \(A=X R_D\), and
\(t_h=\min_\ell a_{h,\ell}\). Define

* \(g_h^+\): the **undiminished** positive product, including raw
  far filters \(a_i^0\), ordinary near prices, and the actually
  certified marked positive price \(\beta_E^+\);
* \(g_h^-\): the same product but using negative price 1 at the
  precharged marked near predicates, where the old negative
  product would have used a near price. Do not remove a filter
  or remove a factor the old upper cap already discarded.

Write \(G^\pm_{a:b}=\prod_{a\le h\le b}g_h^\pm\),
\(\lambda_h=g_h^-/g_h^+\), and \(\Lambda_{a:b}=\prod_{a\le h\le b}
\lambda_h\). Mandatory halves are still ordinary signed halves,
not precharged. The positive haircut \(\xi\) goes in the lower
main, never in a raw expense cap.

There are three distinct bounds in `round-05-near-socket`:

1. The **raw fiber count** of a far filter is \(a_i^0 m_i\);
   it is neither \((1-\omega)a_i^0m_i\) nor additionally
   discounted by a marked positive price.
2. The **near top-set voucher** multiplies the maximum positive
   slot after-stake by \(O_K(\delta m_A+1)\). The old proof
   already upper-bounds that maximum by post-event **positive
   gross**, exchanging the repeated atoms through the saved
   prefilter/pre-ban inventory. At a marked event the required
   maximum is exactly a gross maximum. Use the actual later
   positive prices and haircuts in the voucher, not \(g^-\).
   It needs no new negative multiplier, provided the enlarged
   mark's errors are of this same locally fundable size (or
   separately escrowed). A newly named later job has no voucher
   just because this past snapshot existed.
3. The **actual mixed-low maximum** is the maximum of a sum of
   inherited \(P_i\)'s over the chosen low pivot labels in the
   expanded shell. Swapping the low label preserves the entire
   already tracked high conditioning, including marked moves.
   It gives the same raw \(\text{constant}\cdot E/s_h\) bound
   on its own fiber. It says nothing about how many high-marked
   fibers survive. The old near attenuation across those fibers
   came from ordinary *signed* coupons, not from this raw swap.
   Once marked coupons are gross-only, such a cap cannot be
   restored by applying the positive survival to the expense.

The two-end equations below assume the geometric guard and
voucher hypotheses remain valid, and every future adverse fee
has its real bin-stable upper prebook. Repricing is not a proof
of either hypothesis.

## 2. The corrected mixed coefficient

For a mixed high mask whose first incomplete head is \(h\),
the old per-mask normalized upper cost in
`round-06-composite-game` / `round-07-bounded-heads` is
\[
 2^{-D}K E\,\frac{G_{1:h-1}}{t_h X R_{h-1}} .
\]
Its past far count caps are still the raw \(a_i^0\), no later
far discount need be assigned to the now-arbitrary incurred
debt, and the genuine near factors it retains are now priced
with the negative rule. In the old coarse grouping the safe
replacement is \(G^-_{1:h-1}\), not \(G^+_{1:h-1}\). One can
use the exact incidence list for a smaller cap if some marked
factor was not needed by that mask or was charged a different
way. This uniform coarse algebra gives, with
\(z_0=E/(WA)\) and \(b_h^+=2^{r_h}u_h/g_h^+\),
\[
\begin{split}
 W'&\ge 2^{-D}W G^+_{1:D}(\xi-\kappa^-),\\
 \kappa^-&\le K z_0 T_D^{\pm},\\
 T_D^{\pm}
 &=\sum_{h=1}^D
 \Lambda_{1:h-1}\,
 \frac{(2^{r_h}-1)u_h}{t_hg_h^+}
 \prod_{v>h} b_v^+ .
\end{split}
\]
The mask count is \((2^{r_h}-1)2^{\sum_{v>h}r_v}\).
Use \(A/X=R_D\) to divide the mixed upper cost by
\(2^{-D}W G^+_{1:D}\); this leaves all the prefix quotient
\(G^-_{1:h-1}/G^+_{1:h-1}\). The factor \(K\) follows the
bounded-head convention; the one-atom socket writes \(K_0/2\).

This prefix term cannot be removed by the terminal-gross
normalization of `round-09-residual-interface`: that
normalization scales the positive library and inherited upper
prices by the same scalar, leaving \(z_0\) and the quotient
unchanged. Nor does a favorable refund on *another* branch
give a uniform raw prefix attenuation in the worst-case cap.
An actual conditional occupancy cap for the prospective low-fee
fibers, or a tighter debit rule, could replace this estimate.
Unconditional trim per type or total unweighted wins do not
in themselves give that conditional cap.

## 3. Outgoing \(P,Q,E'\) and the other end

For a previously low atom, the conservative old price ignores
near discounts entirely. Thus
\[
 P_i'\le2^{-D}P_i,\qquad
 Q_i'\le 2^{B-D}Q_i .
\]
The \(2^{B-D}\) is the increment in individual-atom powers of
two, not a change in mandatory halves.

For a new atom \((h,\ell)\) there are two ways to write a safe
upper cap. The same cutoff proof prices a high-only ban at the
atom's introduction as the **lost prospective positive main**;
the liabilities on that dead target only refund and are not
part of this loss. In this separate accounting its cap remains
\[
 P'_{h,\ell}\le 2^{-D}W G^+_{h+1:D}.
\]
This uses the old prospective positive suffix (ignore its
haircut) and skips earlier near factors; it relies on the same
proof that later pivots have not already been paid before this
ban removal. If instead the implementation transports it as
a generic already negative term under the new rule, it can use
the weaker \(2^{-D}W G^-_{h+1:D}\). One must not silently invoke
the positive-loss interpretation for an unrelated, surviving
negative term.

Let \(G^\#\) denote the chosen suffix book. Put
\(H_h=\sum_{\ell=1}^{r_h}2^\ell a_{h,\ell}\) and
\(B_{<h}=\sum_{v<h} r_v\). Then the atom formula is
\[
\begin{split}
 Q'_{h,\ell}&=2^{B_{<h}+\ell}P'_{h,\ell},\\
 E'&\le2^{B-D}E+
 2^{-D} W X\sum_h2^{B_{<h}}R_{h-1}H_hG^\#_{h+1:D},\\
 \frac{E'}{W'X}
 &\le
 \frac{z_0\prod_h b_h^+
 +\displaystyle\sum_h \frac{H_h}{g_h^+}\prod_{v<h}b_v^+
                    \,\frac{G^\#_{h+1:D}}{G^+_{h+1:D}}}
 {\xi-\kappa^-}.
\end{split}
\]
The sharper positive-loss implementation preserves the old
algebraic \(S_D\) with \(g^+\). The generic negative version
adds a suffix \(\Lambda_{h+1:D}\). The mixed prefix ratio is
present even when the sharper \(S_D\) is used.

## 4. Why small stationary tail energy does not suffice here

The stationary assertion in `signed-mark-reserve.md` is sound
as a mean-log statement. The integrable full coupon cost
dominates the repricing logs, and moving a coupon to its pivot
group preserves their mean by stationarity and nonnegative mass
transport. Thus \(\eta=\mathbb E_Q\log\lambda_h\) can be made
small. The ordinary log drift of \(b_h^+\) is no worse than
before; even an auxiliary \(b_h^+\lambda_h\) or
\(3^{r_h}u_h\lambda_h\) has negative mean log whenever \(\eta\)
fits inside the corresponding strict margin. The actual angular
count \(J_h=3^{r_h}u_h\) itself is geometric and is unchanged.

But \(T_D^{\pm}\) is **not** a sum of suffix products of
\(b_h^+\lambda_h\). Already its last summand is
\[
\Lambda_{1:D-1}\,
 \frac{(2^{r_D}-1)u_D}{t_Dg_D^+}.
\]
Even a toy constant sequence with \(b_h^+<1\), \(J_h<1\)
and \(\lambda_h=e^\eta>1\) arbitrarily close to one
has this growing prefix. Control by the old two-end estimates
does not follow. This is an algebraic obstruction to that
inference, not a lower bound on the true mixed cost.

More quantitatively, suppose the old interior word has bounded
ordinary end constants, \(d=D-1\), and the retained sampler has
\(\Lambda_{1:d}\le L_d=e^{\bar\eta d}\). With the sharper
positive-loss \(S_D\), the usual cap \(z_0=O(1/\xi)\) and
\(\kappa^-\le\xi/4\) can be recovered by an ordinary unmarked
terminal prime with \(u_D\asymp \xi^2/L_d\) with small prefactor.
The factor \(L_d\) is genuinely needed in this *certificate*
whenever the incoming cap is not negligible. If the weaker
negative \(S_D\) is used, taking its worst-case bound scales
the incoming/outgoing cap by \(L_d\), and the same calculation
uses \(u_D\asymp \xi^2/L_d^2\). The last-prime raw density
near zero is \(u^{-c}/(1-u)\); shrinking the sewn terminal window
costs respectively \(L_d^{-(1-c)}\) or \(L_d^{-2(1-c)}\) in
addition to the old haircut cost. A bounded unweighted residual
density does not remove that volume cost.

Consequently this direct repair needs the **retained positive
surplus rate** to exceed \((1-c)\bar\eta\) (or twice that with
the weaker outgoing cap), plus the ordinary haircut/seam losses.
Small \(\eta\) compared with an old fixed negative drift margin
does not compare it to a possibly much smaller new positive
mark gain. Taking a long macro to amortize a rare mark and
taking a high-rank limit are not automatically interchangeable.
An occupancy proof removing the prefix factor would change
this conclusion; the tail statement by itself does not.

## 5. Refunds, mark drops, and physical nonpositive jobs

For a pending actual terminal term \(\beta^+w-e\), a real
success gives \((1-\beta^+)w\) and a real failure refunds the
posted \(e\) while losing \(\beta^+w\). A failed term does not
create a later physical job whose expense can be claimed or
whose imaginary service can repay a different terminal's bill.
An inherited or shared liability on another live term stays
outstanding. Ledger memos must therefore be per contributing
term before they are summed on the shared slot.

If one merely **cancels** an optional still-pending mark while
its term lives, returning to ordinary service changes the
potential by
\[
  \beta(w-e)-(\beta^+w-e)
   =-(\beta^+-\beta)w+(1-\beta)e .
\]
The negative rebate here is legal only if the ordinary signed
predicate and its coupon remain physically funded. If it is
not to be served, one cannot claim its \(\beta\) attenuation;
dropping projected positive revenue is not the same as an
actual branch failure. A prebook for a later uncertain fee
must fund it until its incidence is bounded or the real term
is closed. Choosing not to open a ghost branch does not open
extra room in someone else's conditional maximum.

Finally a zero/nonpositive *score* does not erase an
unscored physical prerequisite. It is harmless not to take
that marked score if every paid live job that would require
the actual carrier has been dropped or already guarded.
Repeat-only shadows, actual mixed-skinny replies and previous
remote group obligations can still be needed by unrelated
positive targets through the same physical slot. These retain
the old concrete-clock and collateral accounting. In
particular the ordinary near rule allowing negative score
clipping is not a license to ignore a required lower shadow
or to spend the same reply both on it and on a gross burst.
