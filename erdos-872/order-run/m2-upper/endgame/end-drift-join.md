# End drift of exact-output reachability closure

The seam/end part works with a **token-indexed** rank envelope.
The signed book uses funded *prospective* positive prices \(g^+\),
not realized win indicators. The last step is conditional on the
already needed local scoped funding and maturity guarantees; it
does not infer them from nominal positive mass.

## 1. Compare the final reachable word to its seed

Use exactly n original q-token positions in a letter, with
nominal exits resynchronized in the original bins. Keep a positive
entry/exit buffer free of edits, and space all possible interior
edited sites by at least L token positions (a marked pair may be
counted as one site). For the seeds restrict to the high-probability
critical token product estimates:
\[
       \log P_b^{I}\le-d n,\qquad \log P_J\le-d n,
       \quad b_h^{I}=2^{r_h}u_h/g_h^{I},\quad J_h=3^{r_h}u_h .
\]
Here \(g^I\) is the ordinary ideal exterior coupon product grouped
by the actual minimum pivot head, and \(D\) raw mandatory
halves do not occur in it. These estimates use n **tokens**,
not a fixed raw head count; for the critical q-law their
fractional moments are \( (Cq^\beta)^n\). Choose the
good-seed restrictions before imposing the finite-rank/compact
cut. Base seed angular and mark frequency restrictions are
the previous common-letter extraction.

For a final reachable word, replay a single replacement to
its *final* version at each distinct changed site in increasing
order. At each comparison its preceding actual primitive
heads are now precisely the ones in the final word, and
its tail can be the not-yet-edited seed tail. It is enough
that the final past at each such gate passes the good-past
test, as follows from the rule retaining every previously
good gate. The replay need not itself respect a later
angular/cash filter: the following numerical bound holds
for **any** feasible farther suffix, and matching exact
window outputs makes every intermediate word canonical.
This is why one can count sites rather than the number
of visits to a site in a closure history.

There is a finite mark-dependent upper on the extra ordinary
exterior coupon energy at one replay step, uniform down to
the actual tiny window exit and in all following ranks:

* Prefix-only masks are unchanged. For earlier omitted
  head h with a mask reaching into the new window or
  beyond, divide by its actual released slack
  \(A_h\ge X_{h+1}\). The immutable incoming reset makes
  the total post-gate mass \(X_g\) small relative to
  \(A_h\), also when the reset head itself is omitted
  (there its own majority atom is the slack). For a
  fixed older-part submask and k tail atoms, assign
  extra copies equally from this slack. Summing the
  inverse-price bound gives
  \(\sum_{k\ge1} k^k(X_g/A_h)^k/k!=O(X_g/A_h)\).
  Sum possible older masks over h using the actual
  good backward \(2^r u\) or \(3^r u\) envelope;
  this is the old incoming-reset crossing bill.
  It does not require the first two post-window ranks
  to be small.
* For omission inside the marked replacement there
  are at most \(2^{O(r)}\) marked partial masks.
  The smallest internal atom of the standardized
  chart has a fixed lower bound in its entering
  units, and the entire tail after the exit is much
  smaller. The same slack series gives a bounded
  total new cost, plus the finite prefix-only
  replacement bill. It suffices to bound this by
  \(C_r\), not to take an exponent ratio on an
  endpoint strip. In particular an \(O(1)\) nominal
  integer-clamp comparison outside a strip is not
  needed for this drift step.
* A later omitted head uses the full earlier completed
  prefix, whose atoms are all compulsory. Its suffix
  prices are identical by the exact exit. No extra
  compulsory half is associated to the window itself.

Since the total residual is unchanged and the new
rank is bounded in the fixed mark chart, the whole-letter
\(\log P_b^I,\log P_J\) each increase by at most \(C_r\)
per distinct site. (Equivalently for the b-product, use
\((B-D)\log2+F_{\rm all}+\log R\) if \(F_{\rm all}\)
includes mandatory halves.) With L large and n large
after L this absorbs only \(d n/2\). The result is an
isolated bound for **every** reachable letter, not a
statement about the distribution of edited letters.

## 2. The correct end envelope after variable raw head counts

Do not transfer an original linear slope in **raw head
distance** from the cut. One changed token can remove
many raw heads. Also do not require the *whole token’s
total rank* to be bounded by an absolute K at a near-end
token: even an all-prime token can have length of order
\(\log(1/q)\). Use this test, from the critical token
rank-tail argument, in each good seed letter.

Let \(T=-\log q\), let j index tokens backwards from
the end (j=0 last), let k be the number of later heads
in the same token, and p the number earlier in it.
For fixed small \(\eta,\zeta>0\) require
\[
    r_h\le K+\eta\min(k,p)+\zeta (j-2)_+ T .               \tag{R}
\]
Also require the first two raw ranks to be at most K.
At ordinary critical q-token horizons these are arbitrary
high-mass fixed choices, uniformly for all sufficiently
large T: for each token, rank tails from either end are
uniformly exponential using the weighted occupation bound,
and following j-token partitions have a uniform cap.
The tail probability for failures in token j is bounded
by \(C e^{-\alpha K} e^{-\alpha\zeta(j-2)_+T}\).
Both q-parts of this statement are important. A crude
union over the \(O(T)\) raw heads of a token or a q-dependent
one-token partition bound would not suffice to fix the
seam cost before the Hamming rank.

Freeze at least the first and last few tokens, and give
every editable token an immutable token distance from
the end so that \(\max r_{\rm standardized}\le
K+\zeta(j-2)_+T\). This is a finite end buffer chosen
after r and q, not a change in K. Define the corresponding
proxy as the maximum of the retained token's actual
rank data and the allowed replacement at its logical
site; these site bounds cannot increase when the
replacement is made. On untouched tokens all raw
within-token distances k,p remain the same; on edited
tokens the rank bound is valid regardless of their
new k,p because it does not need the \(\eta\) term.
The first two actual heads are immutable. This
implements (R) through shortening without applying
an uncorrected head slope to the new word.

For a head h in token j the budget ratio from just
after h to the letter end is at most \(2^{-k}q^j\).
Let \(s_h=r_h+r_{h+1}+r_{h+2}\), using the first two
bounded ranks of the next letter when needed. Lookahead
within its token has k no larger, and lookahead across
token boundaries has start-distance at most one.
Thus
\[
 s_h\le 3K+3\eta(k+2)+3\zeta(j-2)_+T .
\]
By the M4 ancestor estimate, all masks originating h
that meet a later specified suffix contribute at most
\(C2^{s_h}\) for a raw cut fewer than three heads away,
and at most \(C2^{s_h}R_{\rm cut}/R_{h+1}\)
otherwise. The second follows by keeping the total
mass of the marked far atoms in the symmetric-sum
estimate. The adjacent exceptions have j≤2, so have
no T term. Summing nonadjacent terms gives a constant
bounded by
\[
 C_K\sum_{k,j\ge0} 2^{-(1-3\eta)k}
      \exp(-[j-3\zeta\log 2\,(j-2)_+]T).
\]
Take \(3\eta<1\), \(3\zeta\log2<1\). This proves a fixed
upper \(D_0\) before r and rank-dependent q. In a
physical buffered bin proof one can replace q by \(2q\)
and absorb the fixed small changes of T in the margin.
The estimate tolerates arbitrary labels beyond the
first two bounded lookahead heads, not arbitrary
unbounded-rank lookahead at the adjacent seam.

That qualification is necessary. Take a left
majority head of mass .51 and let its remaining
.49 contain a canonical head of \(3k\) almost
equal atoms of cost close to \(.49/(3k+1/2)\),
with small distinct perturbations. It crosses on
its last atom. For every k-subset of that later
head omitting the majority, AM–GM bounds its
clone product by \(6.2^k\) for large k even at
the old unit capacity. Its inverse log coupon
is at least \(\tfrac12 6.2^{-k}\). Summed over
\(\binom{3k}{k}\) subsets the incoming cost grows
exponentially, since \(27/4>6.2\). Thus a literal
adjacent bound on *any* first two later heads
would already fail for a rank-one left letter.

**Incoming charge across the entire left prefix.**
For an earlier letter separated from the specified
suffix by m entire letters, keep the extra factor
\(q^{n m}\) in the preceding estimate. Adjacent
exceptions for that old letter are then no longer
adjacent to the specified cut (for n≥3), and the
refined bound applies. If the earlier letter's next
two heads were needed, they are already fixed from
the following good letter. Summing across all left
letters gives \(D_0/(1-q^n)\), uniformly for the
whole suffix. Incoming at a partial cut within a
letter is at most the incoming charge at its start
plus a fixed partial-letter internal bound.

For a complete letter, the actual ideal log b-product
differs from its isolated log product by at most this
incoming charge: coupons with minimum in the letter
can acquire earlier omitted ancestors but never
later labels. Therefore every run of m complete
letters has
\[
      \prod b^I_{\rm full}
        \le \exp\left[-d n m/2+\frac{D_0}{1-q^n}m\right].
\]
For any partial start/end multiply by a fixed compact
letter constant, independent of the outer K. The
letter size n can beat the seam charge with room,
before choosing the outer K. This uses full **token**
counts to measure shrink even if raw heads are shorter.

## 3. Physical signed quotes and the hybrid price

For the original-bin nominal book use upper bin
costs and buffered canonical/stop tests. At fixed
letter and r there are finitely many local integer
choices; take sufficient packing/error clearance
before N. Intended one-sided lattice masks are
handled on their buffered side, not by continuity
through a floor. Exact-output joins use the common
projected nominal exit, so actual label perturbations
do not invalidate (R), the deterministic physical
owner, or the retained margins. Shrink comparisons
need only their conservative buffered inequalities.

On safe near footprints the actual ordinary full
accepted capacity gives the corresponding ideal
coupon. For long far spans use the actual dyadic
first-hole bound in released slack. If a support
first omits head h and its minimum label is s, the
ideal inverse clone bound and this dyadic fraction
are both \(O(s/(\eta_h X_h))\). Count earlier subset
choices up to the pivot. On compact letter shapes,
after its first/last partial factors the bound has
the product \(A=2^r u\) of intervening letters;
\(A\le J\) and the complete-letter J contraction
remains valid on all edited states. Summing spans
over more than a fixed number of letters gives a
geometrically small log loss **per pivot letter**,
uniformly in K and in any earlier prefix. Enlarge
C on the fixed adjacent cone; then its far-hole
sum per pivot is <1/2 and
\(-\log(1-\mathrm{holes})\le2\,\mathrm{holes}\).
Finite affine/top-set errors are paid by the old
vouchers and uniform haircut, not inserted as
unknown discounts into each g-factor. This order
chooses the near cone/voucher constant before K.
Band-unsafe letters can use the ordinary restricted
price and drop the local bonus; their pathwise
bounded log loss per exceptional letter preserves
the contraction after L is large. Or use the
separate one-head phase bridge after the macro.

For the signed join the funded local gate must
transport the **precommitted** per-tag future
increments, with
\[
       \beta_{\rm ordinary}\le\beta^+\le1
\]
on the changed paid predicates. The matched auction
funds the sum of those requests; its *realized*
winning fraction is not the price \(g^+\).
The maturity split keeps the genuine positive
prefix prices for pending mixed fees and carries
senior actual liabilities separately. Consequently
in this already specified book
\(g_h^+\ge g_h^{\rm phys,ordinary}\) and
\(b_h^+=2^{r_h}u_h/g_h^+\le b_h^{\rm phys,ordinary}\)
headwise. If the deliberately small ordinary
haircut is included in g instead of a common
\(\xi\), account its bounded per-letter log cost
as well; never both. No comparison of forged
``actual'' win-indicator products is used.

The per-tag quote condition really matters. An
aggregate Hamming surplus alone cannot imply a
pathwise lower envelope on realized/individually
assigned \(g^+\): two \(m\)-slot equal-coupon
classes of weight two and one can earn more than
the ordinary total by winning the former and none
of the latter, while those latter paths would
have infinite inverse coupon product if assigned
zero. The funded gate pays fixed prospective
increments and pays/removes actual deaths at their
own prices instead. If that funding fails the
end estimate for the proposed signed book has no
meaning; it cannot be rescued by the ideal drift.

The high-ban supplement raises the additive new
high-price envelope by \(1+\Gamma_C\) once. It is
not a repeated discount in \(g^+\), and cannot
multiply carried old-low prices at every restart.
The cone size \(J_C\) is a count of **raw** heads
from remaining scale \(\le Cs\) to \(\ge s\)
and finitely many nearby supports, independent of
the letter count after C is fixed. Since the far
sieve lower is uniform and the per-atom haircut
may be kept \(\ge1/2\), \(\Gamma_C<\infty\)
is fixed before K. Same normalized bonus factors
in later letters occur in both its compared
after-stakes, not as an aperture power of K.

## 4. Endpoint and restart closure

After ordinary/phase losses take the full signed
b-product bound on m letters to be \(A e^{-\kappa m}\)
with fixed \(\kappa>0\). Within a fixed compact
letter \(2^{r_h}\), \(H_h=\sum_i2^i a_{h,i}\)
and \(1/g_h^+\) are uniformly bounded, including
the incoming seam at its start; \(u_h/t_h<1\)
by the actual canonical crossing. Summing the
geometric letter bounds proves uniform preterminal
\(S_0,T_0,P_0\). The \(S_0\) factor may be increased
by the bounded one-time high-ban coefficient.

Append the ordinary majority reset. For each
first earlier omission, vary its smallest reset
pivot in the released slack. The sum of inverse
prices, including the nearby genuine boxes, is
\(O(T_0)\); the far portion of the reset guard
has negligible small-hole sum by the same
distant-letter bound. Thus \(g_*\ge g_0>0\)
uniformly in K as its relative residue u tends
to zero. With \(b_*=2u/g_*\) we have
\[
 \begin{split}
 P&=b_*P_0,&
 T&=b_*T_0+u/((1-u)g_*),&
 S&=S_0+2(1-u)P_0/g_*.
 \end{split}
\]
Choose a fixed cap M (including \(1+\Gamma_C\))
before the reset interval, take u small to make
\(K_m M T\le\xi_0/4\) and \(P\le\xi_0/4\),
and take K large to amortize that **fixed**
terminal-reset mass. The angular gap requires
u small relative to the previously buffered
letter/seam threshold; this is another fixed
condition. Once K and the finite program are
chosen, take \(\omega\) small enough that
\(\xi=(1-\omega)^{B_{\max}}\ge\xi_0\).
The actual trace quote is \(2^{-D}WG^+(\xi-K_m zT)\)
and the inherited numerator is bounded by
\(2^{-D}WG^+(zP+(1+\Gamma_C)S)\), in the
parent log units, with **actual D**. Therefore
both positive W and the bounded signed cap carry
to the next restart without a game phase bounded
by N.
