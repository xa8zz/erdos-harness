# Fractional common pin: a direct linear clamp

This audits the parent's alternative to the paired-residue proof in
`intrinsic-pin.md` and verifies its constants independently.
It is a shorter nominal proof, valid with pin \(p=1/32\) or \(1/64\);
it does not require the common residue asymptotic.

Use the bulk integer ternary list \(E_0\) of total \(t=28r\)
as before. Append one common labelled pin of cost \(p=1/K\),
\(K=32\) or \(64\). Let \(C-2t=\Delta>8\) be fixed.
For every intrinsic exit \(0<V<p\), the foreign list \(F\) has
total \(C-t-p-V\) and every member at least \(V\).
The marked majority filler \(d=C-t-p-V\) is larger than \(C/2\).
The three marked heads are \(d\mid E_0\mid p\), stable away from
the pin endpoint as in the integer-pin note.

All marked post-band masks with the majority filler have
remaining capacity \(t+p+V\). Since every marked cost is a
multiple of \(p\) and \(0<V<p\), this is the marked lattice
capacity \(t+p\) in every support. Split the exact marked future
log bill into supports without and with the pin:
\[
 L_{\rm bulk}=\sum_{S\subseteq E_0}\ell(b_S(t)),\qquad
 L_p=\sum_{S\subseteq E_0}\ell(b_{S+p}(t+p)).
\]
The claim is that the future masks of any foreign intrinsic
completion, also split without/with pin, supply
\[
                       L_{\rm bulk}+L_p-O_\Delta(1)
\]
uniformly over such \(V,F\).

## 1. Masks without the pin in the high-foreign-mean branch

Apply M3 `b6be094` and `3c51c19` to the unchanged bulk marked
list \(E_0\), unused capacity \(p+V<2p<.1\), and foreign
list \(F\). Its total is exactly \(C-t-(p+V)\), as required.
The actual future cutoff must be increased from \(t\) to
\(t+p\). In the high-foreign-mean branch this does not lose
the theorem's constructed lower families: the unchanged
independent law has linear margin above that cutoff; the forced
foreign list in the small optional case alone exceeds
\(t+p\) because \(\Delta>8\); the omit-one forced repair
has linear future margin on typical selected bulk subsets.
Thus the proof supplies the same \(L_{\rm bulk}-O_\Delta(1)\)
using actual post-band masks without the common pin.

Do **not** assert this standalone without-pin comparison
in the saturated low-mean tilt: M3 may force all bulk
marked coordinates and rely on merely a nonempty foreign
subset. An arbitrarily diffuse foreign list can have tiny
selected mass below \(p\) despite many selected coordinates.
The next section's mandatory-pin low-mean branch instead
pays the entire combined reference itself.

## 2. Exact upper for the pin-mandatory reference

Set \(\lambda=\log2/37\) and \(m(s)=\min_{n\ge1}e^{ns}/n\).
Define
\[
 D_p=e^{-\lambda(t+p)}m(\lambda p)
                     \prod_{x\in E_0}(1+m(\lambda x)).
\]
Under the corresponding dominant bulk odds, typical selected
bulk counts have the same linear abundance and min/max
heavy-copy capacity margins as in `b6be094`.

For the mandatory pin choose the multiplicity
\(n=1+53K\), leaving the *integer* bulk capacity \(t-53\).
The 37-residue repair of M3 works for this bounded shift
with defect at most 1.01920. The chosen pin multiplicity
has defect less than 1.0001 above its exact minimizing
dual count. The independent exact power checks give
\[
\begin{array}{c|c|c|c}
 K & \text{minimizer} & n=1+53K & \text{defect interval}\\ \hline
32 & 1708 & 1697 & [1.000021397361,1.000021397362]\\
64 & 3416 & 3393 & [1.000023364234,1.000023364235].
\end{array}
\]
Since \(1.01920\cdot1.0001<1.020\), this yields
\[
                         L_p\le 1.020 D_p
\]
for all sufficiently large \(r\). To control atypical
terms, give the pin just one copy and use
\(b_{S+p}(t+p)\ge b_S(t)\). The unpinned atypical/cut
upper in `b6be094` is \(o(D_0)\), also \(o(D_p)\)
because \(p\) is fixed and \(D_p/D_0\) is a fixed
positive factor. Its small-cardinality cut is
\(O(r D_p e^{-.0007 r})\). No new pin breakpoint audit
is needed.

## 3. Mandatory-pin masks for the large optional case

Use the forced list \(A=\{x\in F:x>110\}\) and optional
mass \(\epsilon=\sum_{x\in F\setminus A}x\), as before.
Force the pin into every support in the low/high-foreign-
mean dual arguments of `b6be094`. Its selected mass and
the cutoff shift are bounded constants, so all linear
typicality and tilt margins in those arguments remain.
In the saturated low-mean branch the *whole* pinned mark
is selected, so a nonempty foreign subset suffices.
The old exponential surplus
\(e^{.24r-O(r^{2/3})}D_p\) dominates **both**
\(L_{\rm bulk}+L_p\), since \(D_p/D_0\) is a fixed positive
factor. Thus in this branch there is no need to use the
without-pin family at all.
In the high-mean branch, if \(\epsilon\ge.85\) the original
optional calculation gives \(G>.0246\). Now
\(\lambda V<.0188/32<.00059\), so
\(G-\lambda V>.0240>\log1.020\).
The future log charge is at least
\((1-o(1))D_p e^{G-\lambda V}\), exceeding \(L_p\).
This also covers arbitrary diffuse optional lists of
unbounded arity.

## 4. Mandatory-pin masks for the small optional case

Assume \(\epsilon<.85\), and write \(d=V+\epsilon<.89\).
The forced list \(A\) alone exceeds \(t+p\). Put \(b=\min A>110\).
For every \(S+p\) with cardinality at least \((t+1)/b\),
strip extra forced copies by doubling an included marked
coordinate whose current total allocation costs at most \(b\).
This is feasible since total marked allocation is at most
\(t+p+d<t+1\). The remaining marked capacity is
\(t+p+d\), so the first forced-only future family supplies
\(\ell(b_{S+p}(t+p+d))\) on this cut.

### Why its exact loss is linear with coefficient at most 1/45

Fix a typical \(S\). At capacity \(t+p+d\) there exists an
allocation whose inverse product divided by its \(\lambda\)-dual
is bounded independently of \(r\): use the baseline residue
repair above, leaving unused capacity at most \(d\), multiplying
its defect by at most \(e^{\lambda d}\).
Every optimizer has no larger defect.
There are linearly many selected middle atoms. At the
dominant breakpoint, an allocation of at most three copies
to a middle atom has a fixed defect at least
\((4/3)e^{-15\lambda}>1\).
Thus **some** middle atom has count at least four in every
optimizer for all sufficiently large \(r\), uniformly
in \(d\in[0,.89]\).

Let \(n_p\) be the pin multiplicity in such an optimizer.
Dropping one copy of that middle atom (count \(m\ge4\))
frees 15 capacity units and buys \(15/p\) more pin copies.
The product would increase if \(n_p p<15(m-1)\).
Hence optimality implies \(n_p p\ge45\).
To restore the baseline budget \(t+p\), remove exactly
\(\lfloor d/p\rfloor\) pin copies if necessary:
all costs are multiples of \(p\), and the enlarged total
exceeds the baseline by at most this many ticks.
This removes at most a fraction \(d/45\) of the pin count.
Therefore
\[
  b_{S+p}(t+p)\ge(1-d/45)b_{S+p}(t+p+d).
\]
By concavity of \(\log(1+x)\),
\[
 \ell(b_{S+p}(t+p+d))
        \ge (1-d/45)\ell(b_{S+p}(t+p)).
\]

For atypical supports the weaker factor \(1-d/p\) is
always valid: if \(d<p\) there is no lattice capacity
change at all, and if \(d\ge p\) the lower bound is
nonpositive. Thus their entire deficit is
\(o(dD_p)\), uniformly even when \(d\) approaches zero,
because their baseline sum is \(o(D_p)\) and \(p\)
is fixed.

Away from the omitted small-cardinality cut, the total
first-family deficit is therefore at most
\[
              [\,1.020/45+o(1)\,]\,d D_p.
\]

### Distinct singleton optional families pay the deficit

If \(\epsilon=0\), \(d=V<p\) and there is no loss.
Otherwise the intrinsic condition implies
\(\epsilon\ge V\) and \(d\le2\epsilon\). For every
individual optional \(x\), use also the distinct future
family \(S+p+A+\{x\}\). The \(\lambda\)-dual sum for it
is \(D_p e^{-\lambda d}m(\lambda x)\).
Restricting to typical \(S\) changes it by relative \(o(1)\);
there is linearly much unused one-copy mass to make
the true product exponential, so the corresponding
log charge has the same lower asymptotic.
Summing with \(m(\lambda x)\ge e\lambda x\) gives
\[
              (1-o(1))D_p e^{-\lambda d}e\lambda\epsilon.
\]
The directed rational lower
\[
  \frac{e\lambda e^{-.89\lambda}}{1.020}
       \ge \frac{1224906111}{25000000000}
       = .04899624444 > .0488 > 2/45
\]
proves this pays the whole first-family deficit, with
uniformly positive coefficient of \(\epsilon D_p\).
In particular there is no tacit fixed lower bound on
the optional mass.

### Pay the omitted cut separately

The singleton margin just obtained scales with
\(\epsilon\), so it must **not** be used to absorb the
omitted cut if \(\epsilon\) is arbitrarily tiny.
Instead use the existing independent M3 repair.

If \(b>.01r\), the cut has bounded cardinality
and bounded summed log charge, by the weighted
small-cardinality estimate from `3c51c19` (including
the one small pin only helps the copy product bound).
Thus its loss is \(O(1)\).
If \(110<b\le.01r\), add the disjoint family
\(S+p+(A\setminus\{b\})\) for one specified least
forced atom; typical bulk subsets have linear
future slack and linear remaining copy budget.
It pays \((1-o(1))D_p e^{-\lambda(b+d)}\), which
dominates the \(O(r D_p e^{-.0007r})\) omitted cut.
That family is disjoint both from the first forced-only
masks and from the optional singleton families.

This proves the claimed mandatory-pin lower
\(L_p-O_\Delta(1)\) in the high-mean branch, and with
section 1 the full nominal future-energy comparison.
The low-mean branch separately pays the entire combined
reference as just explained. These cover every intrinsic
\(0<V<p\).

## 5. Actual perturbation caveat

The margin on the optional branch is robust. If the
actual marked-cost perturbation and total feasible
marked allocation error are bounded by \(\xi\), compare
the forced-only budget outward to the nominal
\(t+p+d+\xi\). When optional atoms exist and this
crosses a new tick, \(d+\xi\ge p\) implies
\(\epsilon\ge(p-\xi)/2\). Since \(p\) is fixed, the
extra small \(\xi\) loss can be absorbed by the strict
singleton margin; nominal atypical deficits and
dual costs perturb by small factors after fixing \(r\).
When \(d+\xi<p\) the nominal capacity is unchanged.

As with the integer pin, no-optional exits arbitrarily
near the pin endpoint may cross a lattice tick after
perturbation. A uniform pointwise assertion over that
thin strip is not supplied by nominal arithmetic.
M3's intrinsic residual density bound permits paying
its entire integrated mass by choosing the perturbation
width tiny after \(r\). Use a strictly interior mark
exit slab for the exact marked reference. The
fractional pin does not by itself settle the signed
physical prefix/child accounting.

## 6. Integrated intrinsic fibre consequence with fresh child gross

The pin avoids the need to synchronize a much tinier
*macro* output residual in this prefix comparison.
In normalized capacity units write \(a=p/C\), or its
slightly perturbed counterpart. The intrinsic foreign
residual lies in \((0,a)\). The M3 intrinsic density
bound at fixed \(E\) is \(O(a^{-2})\,dv\), independently
of its foreign arity. The marked majority-filler raw
fibre on any fixed interior interval, for example
\([a/8,a/4]\), is bounded below by a constant times
\(dv\): its only extra atom is \(1-t_{\rm total}/C-v\),
of size near one half. This interval also has strict
separation between the pin atom and the child residual.

Conditional on an already standardized fresh child
gross coefficient whose remaining-capacity tilt is
\(v^{-c}\), the entire foreign positive prefix stake,
away from the perturbation boundary, is therefore at
most
\[
 O(a^{-2})e^{O_\Delta(1)} e^{-(L_{\rm bulk}+L_p)}
                              \int_0^a v^{-c}\,dv .
\]
The marked positive reference is at least a constant
times
\[
 e^{-(L_{\rm bulk}+L_p)}
                       \int_{a/8}^{a/4}v^{-c}\,dv .
\]
For fixed \(0<c<1\) the integral ratio is constant.
The perturbation endpoint strip is paid separately
by its raw bounded density, choosing the perturbation
width sufficiently small after \(r\), as above.
Thus the integrated **positive gross** stake ratio
is \(O(a^{-2})e^{O_\Delta(1)}\), with log ratio
\(O(\log r)+O_\Delta(1)\). No \(1/u\) loss of a
microscopic marked output slab enters this comparison.

If a physical gate actually ends at the intrinsic
exit and invokes the fresh child there, the nominated
marked gate contains just the pinned E and its one
majority filler. At the parent gate's pre-\(t+p\)
stage no predicate containing this majority filler can
have been scored, so the within-gate earlier positive
losses are deterministic E-eligibility losses, not
arbitrary thinning of its future filler fibre. Earlier
ancestor interactions or incoming physical bans are
a separate ledger item. The preceding comparison
uses the new child's standardized gross, not an
assumption that inherited negative books or
previously thinned child inventories are homogeneous.
Any admissible high/low boundary restriction on
foreign profiles can be dropped for this positive
upper bound, but must still hold on the marked
reference and on every actual continuation offered.

## Exact diagnostics

`check_fractional_pin.py` finds the minimizing pin
counts by integer powers of degree \(37K\), compares
the chosen count's exact algebraic defect to
1.0001, and verifies the stated linear singleton
margin and middle-copy defect rationally.
`check_pin_residue.py` replays the original 340
dominant-breakpoint comparisons and supplies the
directed \(\lambda,e\) bounds used in these checks.
