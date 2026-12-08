# Short-near / long-far active ancestral transfer

This audits the proposed replacement for a shield bound that
would otherwise depend on the post-saturation forward tail
quantile. The two directions of the tail estimate must be used
on the **same fixed raw weighted product cubes**, not on an
arbitrary physically selected conditional continuation.

## 1. Uniform near bound, with all current variables unfreezed

Fix a reached genuine older prefix through the incoming tiny
shield, with outgoing budget \(R_i\). For a first omitted
older head \(j\) its missing atom releases slack
\(\Delta=t_jR_{j-1}\) even after buying one copy of every
selected coordinate. This also holds for a fake test donor
since the complete fake integer is feasible at the current
gate. Fix the selected old submask, consisting of \(h\) old
coordinates. Unfreeze **all** current coordinates; these are
the entire full donor option tuple in a fake cube or all
current \((d,E,Y)\) variables in a true marked continuation
cube. Their total cost is at most \(R_i\).

In a genuine unrestricted near optimum with current selected
submask \(T\) of size \(k\ge1\), the allocation lemma of
`f8a6d1a` gives
\[
     \frac1{\prod_{s\in T} k_s}
        \le \left(\frac{8(h+k)}{\Delta}\right)^k
                       \prod_{s\in T}x_s .
\]
The nested suffix topping rule gives a first-defect fraction
at most a fixed multiple of this inverse variable product
in the fixed-old fibre. The extra formal trimming in a
negative price class has the same inverse-product order.
All finite-density/bucket/rounding errors are separate.

Sum over \(T\) (dropping the near restriction for the upper).
The elementary symmetric sum is at most \(R_i^k/k!\), and
\(h+k\le(h+1)k,\ k!\ge(k/e)^k\). If
\[
                  z=8e(h+1)R_i/\Delta<1/2,
\]
the geometric sum is \(O(z)\). If \(z\ge1/2\), the probability
of at least one new near defect for this fixed old submask is
at most 1, which is again \(O(z)\). Thus there is no hidden
requirement to bound the current tail arity or even require
every individual old submask ratio to be tiny.

For the first omitted head \(j\), sum \(h+1\) over all
eligible old submasks: on \(n\) available atoms
\[
        \sum_{S\subseteq[n]}(|S|+1)
                   =2^n(1+n/2)\le3^n .
\]
Dropping the requirement of a proper submask of the first
omitted head only enlarges this upper. It follows that the
total paired active near first-defect fraction is at most
\[
 O\left(\sum_{j\le i}3^{\sum_{j\le v\le i}r_v}
                      \frac{R_i}{t_jR_{j-1}}\right)
     =O(K_i),
\qquad
 K_i=\sum_{j\le i}3^{r_j}\frac{u_j}{t_j}
                      \prod_{j<v\le i}3^{r_v}u_v.
\]

This estimate uses the actual current total cost \(R_i\),
not \(\sum_m3^{m-1}y_m\). It can therefore be paid by the
tiny incoming shield chosen at the *pre-saturation* good
cut, without knowing a huge later compact-alphabet constant.

## 2. Long-far and old mixed terms

Let the complete compact saturated letter alphabet have
ordinary \(J\)-product at most \(\theta<1\) in each full
letter. On this fixed alphabet all finite partial-letter
coefficients are bounded. In particular for a gate at
budget \(R_i\),
\[
       F_i=\sum_{\ell\ge1}3^{\ell-1}y_\ell/R_i
\]
is uniformly bounded over decreasing current true high
continuation atoms. The contribution of pivots separated
from the gate by at least \(H\) **whole** letters is
\(O_{\rm letter}(\theta^H)\). The backward sum \(K_i\) has
the same estimate on ancestors separated by at least \(H\)
whole letters. To see both, decompose into complete letters
with at most two partial endpoint letters. For an old
internal head, \(u_j/t_j<1\), so its solitary factor is
bounded by \(3^{r_j}\); a full letter contributes a fixed
finite packet of such terms, attenuated by every intervening
whole-letter J product. The forward sum is the same
decomposition with a finite packet of atom weights inside
each letter.

If a full true raw tagged continuation is needed below the
current macro, terminal and unsafe bridge ordinary primes
also have J product less than one (choose their residuals
small). The lower endpoint of the finite library contributes
only its fixed initial packet. Thus the same decomposition
extends to raw recursive lower paths. This is a statement
about the nominal tagged family, not about every adaptively
selected low-child label distribution.

For a one-minimum far or old mixed guard the first raw loss,
conditional on the fixed nonminimum labels, is at most a
constant times
\[
          m\,\min_{s\in T}x_s /\Delta
\]
(the ordinary dyadic mixed bound does not need \(m\), but
this larger expression suffices). Sort current atoms
decreasingly. With minimum at index \(\ell\), all other
current selected coordinates form a subset of the first
\(\ell-1\). Since \(m=h+k\le(h+1)k\), their sum contributes
at most
\((h+1)3^{\ell-1}y_\ell/\Delta\).
Summing old submasks again by \(3^{\#\rm old}\) bounds the
whole one-axis defect by \(O(K_iF_i)\).

Now score marks only outside the first and last \(H\) full
letters of the actual macro (letter ordinal is intrinsic
under the codeword parser). Choose \(C_{\rm phys}\) large
enough for the maximal compact ratio between any old
parent budget and a current atom within the two \(H\)-letter
cones on either side of the mark. This ratio is finite:
all atoms and complete/partial shrinks of the compact
alphabet have strict positive lower bounds. The terminal
reset's own pivot is comparable to its entering budget
independently of its tiny outgoing residual.

If an older parent and current minimum are both within
these cones, and the row is pure at this macro, it must
be classified as genuine near by that choice of C.
A true old-low mixed row necessarily crosses a macro
boundary: the older parent then lies beyond the first
H letters, or its true low pivot beyond the last H.
Therefore every remaining one-axis term lies in the
union of the two distant tails. Its total is at most
\[
 O(K_i^{\rm tail}F_i+K_iF_i^{\rm tail})
                      =O_{\rm letter}(\theta^H).
\]
Using only one of these tails would be incorrect, since
a distant old parent can strike a sizeable current atom,
and a close old parent can strike a very tiny current
atom.

The same calculation for a fake donor uses its fixed
full option count and total mass at most \(R_i\).
Skipping H boundary letters costs a fixed finite
multiplicative factor in total product weight, not an
asymptotic pressure loss.

## 3. Admitted near axes and a single nested ordinary reply

At a genuine older first-omission residual support, peel
the already contained complete prefix. Its repeatable
coordinates are all in the residual support, not the
peeled prefix. Since old atoms exceed current ones,
the minimum of a support with a new current variable is
current. A genuine near row has
\[
        R_i/C\le Y_j/C\le s_{\min},
          \qquad s_{\max}\le Y_j\le C s_{\min}\le C R_i .
\]
Thus every repeat axis is in \([R_i/C, C R_i]\), and all
near vectors in this proof are admitted if that cone is
inside one permanent repeat band. Choose a safe macro
entry with an extra \(\log C\) margin on both sides of
its total high log-log span. The enlarged exceptional
entry set is paid by the bridge of `58e8dd9`, with the
permanent period chosen last. This avoids dropping
an arbitrary marked subset by later band membership.

The old/current split is recognizable from an actual
incoming shield's large log gap. If an older support
omits some old labels the gap only grows. Include every
such potential cut in the immutable adjacent-log gap
list for the nested topping of `7781c7b`; no future mark
need have been observed. The deepest-fibre anchor proof
works for every listed cut on the same ordinary reply,
provided its concrete all-subset suffix tests are
registered. A struck all-zero class still uses this
raw rule; it is not ignored by the signed scheduler.

The raw largest-priced-edge anchor on current E-only
cheaper faces does not conflict with deepest-fibre
topping. All its indexed option costs lie in the fixed
range \(37/4\) (with tiny perturbations), which is below
the large-gap cut threshold. It has no internal such
cut. It cannot be an ancestor row containing a later
window's current labels either: those are below its
exact first-crossing exit, outside its E-only footprint.
Rows containing genuine small continuation variables
need nested topping but are not a required E-only
projection of that full fake donor.

Strict proper inclusion between two face supports
multiplies their nominal integer by at least the
minimum modeled prime, above the simultaneous
frontier slack. Incomparable cheap equal-cost
projections can run together, with their shared
aggregate priced edge-marginal/codegree argument.
These facts avoid a second response to the same
ordinary strike.

## 4. Local fixed-E variable-tail check

At the current Hamming parent, the genuinely marked
majority filler has cost above the mark band. It
cannot appear in a cheaper-than-mark support. Thus
fix the E tuple and take the remaining variable
continuation atoms \(Y\) (pad and everything smaller)
of total mass at most the tiny marked intrinsic
residual \(V'\) in current units.

For any genuine near \(S\cup T\), with \(S\subseteq E\)
and \(\varnothing\ne T\subseteq Y\), the unused slack
is bounded below by a fixed constant (e.g. \(1/3\)).
The same allocation product estimate gives the usual
`f8a6d1a` bound
\[
         O(2^r(r+1)V')
\]
on the union of new variable-tail defects, for each
fixed E tuple. Choose \(V'\) before the long compact
letter sufficiently small for this bound alone.

The remaining local one-axis far/mixed supports
with a variable Y coordinate must have their minimum
beyond the forward H cone, by the above C choice
and the skipped last H letters. Their sum is
\(O_r(F_i^{\rm tail})=O_{r,\rm letter}(\theta^H)\).
Thus one need not know the final A-letter constant
when selecting the original tiny marked residual.
E-only required faces use the separate priced
ordinary prep rule, rather than being counted as
Y losses.

## 5. Which measure is controlled

For each actual reached older complete-prefix assignment,
use the original immutable **nominal bin product cube**
of all remaining raw variables on that tagged profile.
Canonical incidence and all prices/flags/future boosts
are taken bin-stably. A saturation lift at exact U must
be represented by common nominal residual cells, not
by label-identity clipping inside one product bin.

The raw bounds above apply on that product cube with
its fixed nonnegative prospective coefficient, before
any new adaptive restrictions. Sum them over the actual
tagged weighted profiles. This proves an absolute loss
bound on the original financed weight (the same future
positive coefficients used in the reward), not a
conditional claim after arbitrary earlier predicates.
For example a raw loss set of mass \(\epsilon\) can
contain *all* of an arbitrary selected continuation
if that continuation has mass \(\le\epsilon\).

For the older joint \((d,E,Y)\) estimate, average over
E tuples and use the common bin-stable marked lower
reference in each one. By Markov only
\(O(\epsilon/\eta)\) of its E tuples can have lost a
fraction \(\eta\) of that reference. Delete those
required vertices from donor preparation; the degree
bound and fixed Q give a small weighted edge loss
on the original donor stock. Local fixed-E new
variable-tail defects are controlled as in §4.
The older active pure/mixed raw loss bound and
local sub-t E-only priced prep can therefore be paid
by choosing their **absolute** lost fractions small
relative to the fixed positive original prepared
stock. If future signed ordinary low fees are to
be included, prebook and bound them separately as
in the signed audit. An arbitrary already selected
lower child's conditional label law does not become
uniform by this argument.

Inactive direct prehits are still aggregate: use the
registered fake full donor \(N/m\) and all-prefix
\(N/b\) charges. No pointwise good E-tuple assertion
about their adaptive concentration is required.
The one-axis count is for new first physical holes;
earlier paid holes and irrelevant P-down formal
collateral are not counted twice.

## 6. Parameter order

The affordability of the incoming shield should use
the uniform **past** proxy of `58e8dd9`, not the
arbitrarily large finite partial end-product constants
of a saturated alphabet. Those code-record past
rank/J proxies are nonincreasing under exact-U
standardization. On retained good base letters
they give a uniform bound \(H_0\) at each seam.
Through repeated contracting letters, the past
contribution entering a letter is at most
\(H_0/(1-\theta)\). The product of J factors along
a prefix of that letter is at most its isolated
past \(K\)-sum: its first term is that same product
divided by the first head's minimum \(t_1\le1\).
Thus a bounded within-letter good-cut proxy also
bounds its full older prefix contribution. The
shield prime's recurrence makes \(K_i\) as small
as prescribed, at a trigger interval chosen before
the long letter and independent of a later forward
tail constant. This is the near part's essential
affordability improvement.

Fix the tiny geometry and local preparation margin,
obtain a profitable saturated compact alphabet
with its negative complete-letter drift, and only
then choose H to make the distant-tail term
\(O_{\rm letter}(\theta^H)\) smaller than the
reserved preparation loss. Choose C larger than
both the finite H-cone bound and the physical
hybrid pressure approximation needs. Then set
signed haircut and fixed near density/bucket
tolerances, remote/all-subset affine reserves, and
terminal debt cap/reset parameters. The count of
fixed-density near errors per target is bounded
independently of the eventual macro length by the
C-scale cone: at most \(O(\log C)\) intervening
heads and their bounded rank. Far/mixed finite-bin
roundings and direct prehit errors vanish after
the macro is fixed. A sufficiently long macro pays
the fixed first/last H-letter omission, terminal
constant and ordinary common-output slab price.
The permanent repeat-band period comes last.

## Conclusion

The short-near/long-far principal estimate is valid
under the concrete registered unrestricted-near /
one-minimum-far / aligned-old-mixed response
hypotheses. Its useful new feature is that the
affordable incoming shield and tiny intrinsic mark
residual need not anticipate a post-saturation
forward A-letter constant. The weighted transfer
must be made on the immutable full bin cubes and
paid by absolute deletion or the aggregate priced
prehit book; it does not certify arbitrary
after-selection conditional law. I do not see a
new geometric owner overlap from the nested split
or the phase-safe near cones.
