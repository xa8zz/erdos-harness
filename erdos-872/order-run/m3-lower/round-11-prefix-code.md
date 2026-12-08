# An exact-residual Hamming window in an unambiguous bounded prefix code

This changes the sampling clock, not the rules of the physical
game. It resolves a genuine compatibility problem in a proposed
Hamming closure: replacing a foreign canonical segment by a
marked one can preserve its **exact** exit and all later absolute
labels without padding to the old number of heads.

## The clock and its pressure

Use the full ordinary canonical alphabet and its after-half
partition \(Z_m\). Fix a small public local exit \(v_0>0\)
and a designated preceding prime reset interval \(P\).
At a code boundary read one complete head. If it is not a
prime in \(P\), that is one complete codeword. If it is,
keep reading canonical heads after this reset until their
product residual is first at most \(v_0\), measured relative
to the budget just after the reset. The codeword ends there.
Every head at least halves, so the codeword has length at
most \(H=1+\lceil\log_2(1/v_0)\rceil\). It is prefix-free
and decodes left to right on the actual canonical list. An
incomplete suffix at an ordinary cut has fewer than \(H\)
heads. No hidden old clock or witness index is used.

Write \(Z^{\rm cd}_k\) for the partition on exactly \(k\)
complete codewords with the same genuine full-path coupons
and **one half per actual head**. At the ordinary critical
crossing,
\[
     \lim_k (Z^{\rm cd}_k)^{1/k}=1,\qquad Z^{\rm cd}_k\ge1 .
\]
Dropping nonnegative cross costs gives submultiplicativity.
The upper limit is at most one by summing the ordinary
\(\exp(o(m))\) partitions over \(k\le m\le Hk\).
If the code limit were less than one, parse each ordinary
\(m\)-word into its maximal complete codewords and its one
incomplete suffix, and drop the cross costs. Then
\[
 Z_m\le\sum_{k\ge m/H-1}^{m} Z^{\rm cd}_k
                   \sum_{d=0}^{H-1}Z_d ,
\]
contradicting the ordinary critical pressure. Fekete's
lemma gives the pointwise lower bound.

The constants needed *before* choosing the Hamming rank can
also be kept uniform. Let \(M\ge2\) dominate the total raw
tilted one-head mass and \(p\) the raw mass of the trigger
interval. Its position can be taken arbitrarily close to
zero. A triggered window has raw mass at most \(2pM^H\).
Choose \(p\) so \(2pM^H\le(4eM)^{-H}\). Paths with at most
\(k/H\) triggers in \(k\) windows have at most \(2k\) ordinary
heads, so their total is \(\le\sum_{m=k}^{2k} Z_m\).
The remaining paths have raw mass at most
\((2M)^k (2pM^H)^{k/H}\le e^{-k}\). Consequently
\(Z^{\rm cd}_k\le C_\epsilon e^{\epsilon k}\) for any
fixed \(\epsilon>0\), with \(C_\epsilon\) independent of
the exit \(v_0\) under this trigger choice. The same simple
rare-trigger argument bounds the one-codeword exponential
total-rank moment uniformly: replace \(M\) by a uniform
one-root exponential-rank moment and shrink \(P\) if needed.
This needs only one fixed positive exponent for which the
ordinary moment is finite.

For the M3 fractional end/angular moments let \(I<1\) be
the appropriate audited one-head bound including its own
proper-mask price. For a single ordinary codeword it remains
at most \(I\); for a triggered codeword drop cross costs and
sum over the extra heads. The combined bound is at most
\[
         I+p_{\rm moment}\sum_{h\ge1} I^h<1
\]
with a fixed margin by taking \(P\) small, where
\(p_{\rm moment}\) is the trigger-prime integral in that
particular moment (it tends to zero). For the end product,
the ordinary coupon retained after multiplying its inverse
to the power \(2/5\) is still positive, so dropping cross
costs has the upper direction. The bounds tensor across
complete codewords. One may also prepend a single nontrigger
prime with residual in \([.01,.02]\), as in `3c51c19`, to
obtain a fixed lower ratio \(Z^{\rm cd}_{k+1}/Z^{\rm cd}_k\);
submultiplicativity supplies an upper one. This does not
yet prove the entire quasi-record good-past/marked-frequency
argument in the new clock.

## Replace a triggered window at the same exit

Use the ternary core in units with marks of nominal costs
\(4,15,37\), mass \(t=28r\) and budget \(C=56r+\Delta\);
the incoming reset is fixed on both sides. For this paragraph
write \(V\) for the unused budget of the window in **these
nominal units**, so \(0<V\le C v_0\). All marked atoms
are present before the exit on any word containing \(E\),
since the remaining budget at the exit is below their least
cost. The outgoing full normalized suffix is then independent
of the number of heads just consumed.

Choose two tiny scales in nominal units:

* Let \(w_0=e^{-r^2}\). The nominal indexed/template perturbations
  are much smaller than \(w_0/r^2\), preserving all integer
  marked budget witnesses at unused budget \(w\in[3w_0,4w_0]\).
  Choose the perturbations generically on that scale so that
  every nonzero signed subset difference *within any one
  marked transversal* has magnitude at least \(b>0\) and no
  inadmissible full-donor projection is tied at the marked
  cost. One can keep \(\log(1/b)=O(r^2+r\log r)\): for the
  independent index shifts and independent small type shifts,
  the nonidentical forbidden bounded-coefficient relations
  number \(\exp(O(r\log r))\). Use a rational grid of that
  many choices times a factor two in the tiny interval; each
  nonconstant equality rules out at most one value on one
  coordinate. Distinct rational sums are at least an inverse
  common denominator apart. Small full-dimensional boxes
  retain half this gap. Identically tied balanced sibling
  signatures on the **donor** are intentional, not forbidden
  ties on one terminal profile.
* Choose \(C v_0\ll\min(b,w_0)\), still
  \(\log(1/v_0)=O(\mathrm{poly}(r))\). No arithmetic
  clearance proportional to the possibly arbitrarily tiny
  *actual* \(V\) is required.

For each \(V\) replace all the post-trigger heads in the
window by a majority prime of cost \(d=C-t_{\rm actual}-w\),
the full marked head \(E\), then a prime of cost \(w-V\).
The first residual is well above the cutoff and the marked
head ends at \(w>Cv_0\). Its last nearly equal light is
selected before the crossing because their perturbation
differences are smaller than \(w\); every earlier internal
noncrossing has the original positive or buffered margin.
The last prime is a majority and crosses the code boundary
at precisely \(V\). This works even when \(V\) is far below
the template perturbations. It is **not** legitimate simply
to demand that the unperturbed \(E\)-head still closes on
its final light at such \(V\).

At fixed \(E,V\), vary \(w\in[3w_0,4w_0]\). The extra
absolute-coordinate raw density is
\[
               dV\int_{3w_0}^{4w_0}
                            \frac{dw}{d(w)(w-V)}
                    \asymp \frac{dV}{t},
\]
uniformly down to \(V=0\); normalized coordinates just
rescale both sides. The exit tilt is the **same** on both
branches. The foreign first-exit raw density after pinning
\(E\) is bounded by the intrinsically conditioned and
stopped-root estimate in `3c51c19`, with logarithm
\(O(\log r+\log(1/v_0))\). Through that exit `b6be094`
and `3c51c19` charge the post-\(t\) masks by
\(L(E)-O_\Delta(1)\). Complete-prefix masks reaching farther
pay the exact common independent suffix price and are
disjoint from those purely in this window. In the marked
window proper-core/cross-suffix terms have spare at least
the least core atom; summing over arbitrary tiny later
subsets costs \(O(2^r w_0/\min E)\) by the mixed-product
estimate in M4 `6992b77`. The final pad's own proper
coupons can be bounded by a constant when its residual
ratio is small uniformly, as it is here. This removes a
head-count/output-slab coupling, not a selective prior
physical ban.

Finally every nonzero signed sum within the new window
after the trigger is \(\gg C v_0\), uniformly over its
possible exits. The majority exceeds all the other atoms
by a fixed nominal margin. An E-only nonzero sum exceeds
\(b\). When the pad is used, the E-part is either near a
nonzero integer or has magnitude \(O(r\max|\mathrm{perturbation}|)
\ll w_0\); the pad has size at least \(2w_0\). A prefix
through the incoming shield whose old signed sums satisfy
the robust \(kR\) clearance of `59db708` cannot cancel
the new entire tail. The absolute suffix after exit is
unchanged. Under these hypotheses a marked substitution
preserves robust angular clearance as well as the exact
output. This note does not establish the physical signed
portfolio, its positive template density, or strictness of
the true exponent.

The following counting point prevents a wrong exponential
end-product bill when the number of actual heads changes.
The marked post-trigger word has \(r+2\) atoms; every foreign
one carrying \(E\) has at least \(r+1\), since some outside
mass fills more than half the budget. Its angular product
\(3^{R_{\rm atoms}}\prod u_j\) therefore increases by at most
three. Writing \(F_{\rm all}\) for the coupon energy INCLUDING
the one half per genuine head, one has exactly
\[
 \log(2^{R_{\rm atoms}}/G_{\rm noncomp})
      =(R_{\rm atoms}-D)\log 2+F_{\rm all}.
\]
After the first E-bearing foreign head ends, the remaining
nominal budget is below 37 plus the small perturbations.
While another E atom remains it is at least 4 minus those
perturbations. Because heads halve, at most four subsequent
heads can still contain E. Thus the total foreign excess
rank \(\sum(r_j-1)\) is at least \(r-5\), whereas the marked
word's excess rank is \(r-1\). Arbitrarily many extraneous
singleton heads do not change this comparison. On the local
window the marked E-only pre-\(t\) coupons also appear in
the foreign word; post-\(t\) comparison and the small pad
bill give \(F_{\rm marked}\le F_{\rm foreign}+O_\Delta(1)\).
The unchanged shrink then incurs at most a **constant log**
end-product bill on a complete replaced window. This compares
its intrinsic bill, not every ancestor interaction or every
partial product through the middle of the marked E-head.

`python3 -B check_stopped_code.py` gives a small exact
prefix-free/total-mass replay and tests the old-state reset
recurrence in `round-11-ancestral-stock.md`.
