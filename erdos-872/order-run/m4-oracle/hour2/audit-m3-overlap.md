# Blind audit of M3 `30c8136`

**Pass on the both-starter lower bound \(n/(\log n)^{24/35}\).** The
guarded \(2/3\) and \(5/8\) claims also pass with their stated, essential
guard and compatibility hypotheses. Neither is used in the \(24/35\)
proof, which still half-drafts each visible child.

* **Geometry.** For \(t\le6/5,\ 0\le u\le1/2\), \(v\ge1/80\),
  \(z_{j+1}\le176,\ R_{j+1}=tu\le3/5\). Conversely \(z_j\ge
  2+4R_j\), so \(u_j\le1/2\) is inductive. Thus \(\log x=(1+R_h)s_h+
  O(1+k\eta)\) gives a common \(x^{.62}\) child window and lower
  product \(<x^{.38}\). The \(n^{o(1)}\) root product gives the large
  \(q\) step with relative, not absolute, debt \(o(1)\).
* **Widths and hostile window choice.** The true width before flooring is
  at least \(s_h/a_++1-o(1)\); \(s_h/a_+\) exceeds
  \(\log x/(1.61a_+)\) by a uniform positive margin using 1.6 versus
  1.61 and \(s_h/s_i\ge5/3\). This gives \(D\le W<2D\), including at
  integer rounding boundaries. At the same node a strict support
  extension repeating the pivot has the same stride and no greater
  width, hence fits in the old window at its start. At a child, the
  fixed product has gained \(p_h\), lowering the width by at least
  integer \(D-1\). Any new interval of size at most \(W-D+1\) fits in an
  old window: its first element is at most \(D-1\) past the old start.
  Truncation at the end of the bin cannot invalidate containment.
  If the pivot becomes smaller, the remaining attacking pivot prime must
  be a singleton fixed factor.
* **Tags.** Adjacent window colors have incomparable tags at equal
  support. Any strict support inclusion decreases both exponents weakly
  and at least one strictly, even in a color change; tag-free leaves
  have the same property. A future equal-support window would itself
  be a pending joint window. In the strict-support case, closed joint
  coverage forces the attack to divide a previously protected carrier;
  retaining each needed pivot there follows from hereditary viability.
  Thus one pending skinny prohibition suffices, not one per covering
  window. There are at most two windows containing any given skinny
  product. This bounds early child damage by \(O(x^{.76})\). Two
  distinct absent tags after an S opener exist below \(2\log n\)
  since deleting even the largest prime from that primorial still
  leaves product \(>n\).
* **Accounting and renewal.** Within each fixed group, expanding each
  window's worst original pivot to the *entire* bin preserves weights,
  ranks and the admissible \(t\) trajectory. The number of windows per
  member is at most \(1/D+1/N\), with the \(N\ge(\log n)^2\) term
  absorbed uniformly into the 1.61-to-\(13/8\) slack. The rank
  subset factor times the two draft discounts is exactly \(1/4\);
  relative debt is \(Kt/[4(1+tu)]\) as claimed. In a dual row, \(v\)
  and \(u'=[1/2+(u/2-13/32)t]/(1+t)\) increase with \(u\) and
  decrease with \(t\). The coordinate and upper cutoff argument from
  `011b014` therefore applies, with bounded positive \(\phi\) and
  uniformly bounded variation on the fixed compact domain. The positive
  strict margin is adequate: \(d_{\max}<30\) on this compact domain,
  so \(b'=11/35+1/100000\) still gives a row minorant above 1, and
  \(\delta=1/200000\) leaves positive slack after the endpoint loss.
* **Guarded drafts.** In the complete-graph draw the gain over potential
  loss is \((A+D)/3\), with \(A\) opened weight and \(D\) incident
  forbidden-edge minimum weight removed. This is at least \(2u/3\) for
  second-heaviest \(u\): either both leaders are opened or their banned
  link contributes \(u\). A single delete or ban cannot cost more.
  For a matching, opening a pair \(a\ge b\) has surplus \(a/2+b/4\),
  exactly the worst deletion cost; opening the largest-surplus component
  covers any next reply. The \(5/8\) reading requires **balanced**
  pairs, not arbitrary weights. Under the local embedding assumptions,
  a one-label reply can damage only one subgame or virgin, a two-label
  divisor bans at most its own pair, and the label-free guard handles
  divisors of the common skeleton. A multiple of a virtual local claim
  cannot be a damaging divisor of a future locally legal claim. None
  of this supplies a guard for arbitrary unconditioned integers.

**Independent exact regeneration.** `audit_overlap.py` derives each
integrand directly from rational \(t,u,v,u'\), not the submission's
combined `A,B,F` formula. Integer Newton roots implement all outward
rounding. All 64 rows are in `overlap-64.csv`; the least is row 63,
\(482390727/482099200>1\), with 2,167 retained endpoint cells per
row. The independent old-laminar upper sum is exactly
\(1372301794003/1408000000000<1\). Another 91,475 adversarial
legal successor checks on randomized complete and matching games
preserved the two weighted potentials (including zero weights).

`audit_two_color.py` tested physical replies on the submitted
1,536-target, 1,050-bit fixtures. Out of 174,625 legal probes, 42
deliberately selected replies carried a larger exponent on the first
tag, 42 on the second, and 48 had equal exponents. Across six completed
local schedules there were 4,256 actual P moves, 499 fat claims,
36 compound prohibitions, 6 virtual claims and no illegal proposal.
The original six schedules, 699,720 interval checks, 254,253 complete
and 45,516 matching states were separately reproduced.
