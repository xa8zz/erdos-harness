# End-product effects of exact-output marked substitutions

This is an ideal finite-word estimate used in the proposed
strictness assembly. It distinguishes a complete replaced window
from an end cut *through* its expensive high head.

Work in the triggered prefix code of `6eb4468`. Shrink the
public post-trigger first-exit threshold, if necessary, so its
nominal upper residual \(V_{\max}\ll2^{-r} w_0\); the logarithm
of its reciprocal remains polynomial in \(r\). Choose the fixed
capacity shift \(\Delta>8\) nonintegral and with positive
distance from the integers. Then the sum of all E-only coupon
charges at full capacity is the same for every sufficiently
small perturbed sibling with the prescribed type counts:
capacity witnesses have \(O(r)\) total copies and integer
nominal costs, so their side of that threshold is stable.
The reduced-budget marked coupons are secured by the separate
positive \(w_0\)-slack before the pad.

Keep the complete old prefix \(P\) through the tiny trigger
unchanged. In units of its remaining budget, the foreign
window exits at \(v\), and the proposed marked \(d,E,\mathrm{pad}\)
exits at exactly \(v\). Keep a whole later suffix at exactly
the same absolute costs. Suppose \(A(P)\ll2^{-r}\) for the
M4 slack state of `6992b77`; the ordinary incoming small
prime gives this at a good cut. The intrinsic log energy of
the marked window is at most the foreign energy plus
\(C_\Delta\), uniformly in foreign rank. Indeed its E-only
masks are present among the foreign masks, up to the identical
sibling cost just noted. Its \(d+\) E-subsets without the pad
cost at most \(L(E)\), with the empty and full choices
included. The extra full prefix to the pad costs one half;
every other new product with the pad misses a core atom of
nominal cost at least four. Their sum is \(O(2^rw_0)\).
In the foreign window all masks with local cost above the
marked level cost at least \(L(E)-O_\Delta(1)\), disjoint
from its E-only masks. The full \(F_{\rm all}\) comparison
and the excess-rank calculation in `6eb4468` therefore
increase \(\log(2^{R_{\rm atoms}}u/G_{\rm noncomp})\) by at
most an absolute constant on the complete intrinsic window.
The angular product increases by at most three.

## Only far-reaching new masks matter on a later suffix

A later interval whose first codeword is a distance \(\ell\)
past this edit has its far atoms of total
\(v_{\rm far}\le v\,2^{-\ell}\), up to a harmless one-window
index convention. For any list of total \(v\),
\[
  \sum_{\substack{|T|=k\\T\cap{\rm far}\ne\varnothing}}
           \prod_{y\in T}y
         \le v_{\rm far} v^{k-1}/(k-1)! .
\]
Distinguish one far hit and then drop constraints in the
remaining elementary symmetric sum.

Use the full old prefix \(P\) and a proper subset of the marked
local atoms. The missing atom leaves normalized slack at least
\(w_0/C\), including when just the new pad was omitted.
For a \(k\)-subset of the later labels, allocate
\(1+\lfloor(w_0/C)/(2 k y)\rfloor\) copies per axis.
Multiplying the last display by \((2Ck/w_0)^k\) bounds its
cost. Summing over proper marked submasks and \(k\) gives
\[
               O(2^r C v_{\rm far}/w_0)=O(2^{-\ell}),
\]
because \(C v\ll 2^{-r}w_0\) and
\(\sum k^k z^{k-1}/(k-1)!\) is bounded for small \(z\).
All factors are in the same units (here \(C\) is the nominal
full capacity). If only a proper subset of the old prefix
was used, the slack-product witness of M4 `6992b77` instead
gives total \(O(2^r A(P)v_{\rm far})=O(2^{-\ell})\):
use its nonempty-future bound with
\(\prod(4k y)\), the same far-hit sum, and sum \(1/C_S\)
over proper old subsets. The full old and full new prefix
leaves precisely \(v\), so its suffix-only prices are
identical. Masks not touching the edited labels at all also
have identical costs. The total **increase** in any set of
later-minimum log charges whose minimum is in that far part
is consequently \(O(2^{-\ell})\), with no bound on the
first two future ranks. One must not multiply a naive
three-neighbor rank factor across an unbounded-rank straddler.
For a cut at the window end take \(\ell=0\); older
proper-prefix charges reaching the marked local atoms
without later ones are separately \(O(2^rA(P))=O(1)\).

## Consequences for repeated changes and the end caps

Consider a contiguous interval **of complete codewords**.
An edit after it cannot affect coupons grouped by their
smallest atom inside it. For an edit inside it, include all
intrinsic changed masks, the bounded older-proper/local bill
and the bounded changed charges reaching any later part of
the interval. This is \(O(1)\) in its log end-product by
the complete-window estimate and the real compulsory-half
correction. Edits before the interval cost
\(O(\sum_{\ell\ge0}2^{-\ell})=O(1)\) when at most one
effective edit per codeword is used. The useful bound is
therefore a fixed constant times the original product times
\(\exp(C\,\#\{\text{triggered windows in the interval}\})\).
The fractional reserve in `58e8dd9` was deliberately allowed
to include precisely this factor.

At a true end term inside a *replaced* window, the partial
charge can be enormous in \(r\); no \(O(1)\) partial claim
is made. But it is at most a fixed \(D_r\): the marked local
list has bounded fixed length and all new older-proper or
cross charges are bounded as above. The very small actual
\(v\) does not increase \(u_h/t_h\) beyond one. Permit
edits only at least \(L_r\) code positions from both finite
letter ends. Choose \(L_r\) after \(D_r\). The exponentially
decaying prefix/suffix product bounds of `58e8dd9` then pay
\(D_r\sum_{\ell\ge L_r}e^{-\kappa\ell}\) for all new
partial end terms. For unmodified partial heads, edits inside
the applicable interval pay their per-trigger reserves; a
changed window before the interval pays only its far-reaching
bill. These statements are about paths with those original
end bounds. They do not grant them on an arbitrary seed word.

To avoid a hidden, history-dependent closure, one can use an
observable proxy rank \(\bar r=\max(R_{\rm atoms},r+3)\)
on triggers and the actual rank on the rest. The post-edit
total rank including its trigger is \(r+3\); codeword shrink
is identical. Thus the old-hole upper-envelope update of
`58e8dd9` and its rank-slope proxy cannot increase at this
step or farther along the unchanged suffix. At a robust old
angle cut, every nonzero signed sum starting no later than the
new marked window dominates its whole remaining tail; later-only
sums coincide with the original ones. A later robust cut that
was good therefore stays good. In particular earlier good
substitutions cannot invalidate the later good-flag tests if
they use only these monotone proxies, the local window geometry
and the fixed allowed indices. All ordinary sibling variants
at one standardized window share the same proxy rank and
residual, and their own sums satisfy the common hard guard.
Under just these flag definitions one can order effective
substitutions forward, with one final variant per changed
window. This argument does not cover arbitrary extra
conditioning on the unrevealed shape sequence, a different
reward's exact total, or physical S statuses.
