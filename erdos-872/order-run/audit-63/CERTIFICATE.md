# Independent hostile audit: the Wave 2 fixed-law upper endpoint

**Verdict: VERIFIED as a mathematical enclosure of the ideal crossing.** I found no load-bearing gap and reproduced the entire right-endpoint calculation from the exact sources. The stated right endpoint is not the result of the 7,077,888-cell computation. That count is for rank-3/4 source primitives of the separate **upper-pressure** computation at `.601`, which supplies the *left* endpoint. The right endpoint at commit `60233af12167d977f1a5de5f11b64866b465bc10` comes from a **lower-pressure** bound using 2,148,096 fine cells and 26,627 grouped/body cells, with 2,753 resolving-grid points. Nothing here proves the two players' game exponent is equal to the ideal crossing.

## Numbered source references

References below use `erdos-872/order-run/` at `60233af`, except the explicitly later ones. `L/` abbreviates `m1-exact/lower_quad_certificate/`.

1. `m1-exact/round-12-two-sided-crossing.md`:3–19,21–41,43–69; `m1-exact/make_refined_shapes.py`:25–45. These distinguish the two computations. The upper count is \(128\cdot128\cdot192+32\cdot32\cdot40\cdot96=7,077,888\).
2. `m4-oracle/hour6/joint-pressure/unrestricted.md`:10–26,40–42,60–81,198–206 (model definition; only the finite-word direction is needed here); `m1-exact/round-07-bare-rank-wall.md`:13–19 (reverse coordinates).
3. `L/jensen_cells.py`:9–46,54–105; `L/quad_sign_inputs.py`:11–69; `L/multi_sign_inputs.py`:8–24; `L/dimer_sign_inputs.py`:6–17 (mass generation).
4. `L/tight_support.py`:10–80, `L/tri_vertices.py`:8–29, `L/quad_vertices.py`:12–30, `L/refine_native.py`:8–38 (geometric supports/ordered sidecars).
5. `L/assemble_refinement.py`:19–80, `L/freeze_law.py`:25–44, `L/allroot_aggregate.py`:5–21, `L/tagcdf_quad.cpp`:26–41,114–154 (partitions, weights, and state transitions).
6. `L/tagcdf_quad.cpp`:71–112,155–173,202–273,276–335,357–390; `m1-exact/round-07-banked-dimer.md`:18–76 (integer offer and finite-capacity recursion).
7. `L/tagcdf_quad.cpp`:179–201,281–304; `L/NOTES.md`:74–79 (additional normalized/vertex bank choices).
8. `L/tag_cdf_tight.hpp`:7–81; `L/tagcdf_quad.cpp`:112,155–158,337–372; `m1-exact/round-08-tagged-renewal.md`:15–34,55–99 (exact count/mass renewal and bound for tag price).
9. `L/dimer_sign_row.py`:7–32; `L/trimer_rows.py`:8–75; `L/tilt_slope.py`:7–49; `L/sign.py`:9–20 (directed likelihood, bias, slope, and exact rational sign).
10. `L/replay.sh`:3–37, `L/rebuild_base.py`:13–40, `L/checks/quad.inputs`, and `L/checks/quad.cost` (frozen source and numerical provenance). Later `m4-oracle/hour11/two-sign-audit.md`:20–72,105–112 independently reports a previous full rebuild but is not this audit's local reproduction.
11. Later scope only: `m1-exact/round-13-clipped-pressure.md`:32–59,61–98; `m1-exact/FINAL-M1.md`:10–34 (19,267,584-cell chart for the improved *negative* sign; separate high-grid fixed-law positive sign).

## 1. Definition and finite-word inequality, including quantifiers

For a canonical root \(h=(a_1\ge\cdots\ge a_r>0)\), let \(R_j=1-\sum_{i\le j}a_i\), \(u=R_r\). Require \(a_i\le R_i\) for \(i<r\), \(a_r>u>0\). In particular \(u<1/2\), and every root atom is larger than every atom of its scaled suffix. The root measure is \(d\nu_c=u^{-c}\prod_i da_i/a_i\) on the disjoint ordered root domains. For each nonempty exterior support \(J\) at a parent, define
\[
b_J(t)=\max\{\prod_{j\in J}n_j:n_j\in\mathbb Z_{\ge1},\ \textstyle\sum_{j\in J}n_j x_j\le t\}.
\]
Here \(t=1\) in the parent's own units and exterior means \(J\) does not contain that parent’s full head. If tracing a subset from the original word, earlier full heads are locked: in a full earlier head one copy of each atom leaves residual strictly less than the smallest of those atoms, so at the earliest doubled full head extra copies would violate feasibility. Thus one exact compulsory \(1/2\) per complete prefix is excluded in the before-half convention; each remaining support is assigned once to its first omitted head, including supports with no selected atom at that head. A prefix without any nonempty exterior support is not charged twice.

For every \(d\ge1\), let \(F_d=\sum_{i=1}^d f_i^{(d)}\) be the finite summed charge \(\log(1+1/b_J(1))\). For every path, extending it only adds supports to earlier parents, and does not change feasibility or cost of any already present support. Hence \(f_i^{(d)}\le f_i^{(\infty)}\) on every infinite extension. The full partition sums \(Z_d(c)=\int e^{-F_d}d\nu_c^{\otimes d}\) are submultiplicative, since on concatenation one pays at least the charges of either isolated block with unchanged local units. Also \(Z_d(c+t)\ge2^{td}Z_d(c)\) for \(t>0\). These facts apply to full \(Z_d\), not to a padded/pruned model.

For each finite integer policy state \(s\), draw category \(j\) with \(p_{sj}=K_{sj}/\sum_k K_{sk}\); conditional on \(j\), draw cell \(C\) with probability \(w_C/m_j\), \(m_j=\sum_{C\in j}w_C\); conditional on \(C\), draw its exact normalized \(\nu_{.602}\) law. Update the state deterministically from \(s,j\). Cells are disjoint modulo null faces and have genuine positive \(\nu_{.602}\)-mass. The state space is finite, so some stationary law \(\pi\) exists. It is enough to initialize with \(\pi\) even though the initial state need not be recoverable from the word.

Write \(q_{s,c}=dQ_s/d\nu_c\) on the emitted support. For every \(d\), put the same \(\pi\) on the initial state of the raw product measure as on the trial law; restrict the raw product to the trial-law support and apply Jensen to the likelihood ratio under the joint trial law. Since \(F_d\le\sum f_i^{(\infty)}\), stationarity gives
\[
\tfrac1d\log Z_d(c)-\log2
\ \ge\ \mathbb E_\pi[-\log q_{s,c}(H)-f_1^{(\infty)}]-\log2.
\]
The expectation on the right is under **one** fixed law for all \(c\), not a re-fit. Thus any uniform numerical lower bound on this quantity lower-bounds \(\log P^\star(c)-\log 2\). No reverse variational principle, ergodic equilibrium of the unrestricted shift, tail-limit exchange between ranks and depths, or physical game transfer is needed. A trial law supported on ranks ≤4 is valid for the full partition integral; ranks ≥5 are not being priced approximately or discarded from an alleged upper bound.

## 2. Geometry, mass, and within-category law

- Rank 1 has \(a=1-u\) and the cubic \(u\)-grid. Rank 2 has \(a=(1-u)/2+w s\), \(w=\min(u,1-3u)/2\), \(b=1-u-a\). Absorb \(w\) into the \(u^{-c}du\) reference, independent of uniform \(s\) on a shape cell. Bounds for the mean of \(u\) use lower numerator / upper mass and converse. Convexity of \(-\log a-\log b\) and then Jensen of the exponential yield the reciprocal product of the two mean upper bounds; no false product-independence is used.
- In rank 3 the exact \(a\)-interval is \([(1-u)/3,\min(1/2,1-3u)]\), and \(b=(1-u-a)/2+yh\), with \(h=\min(3a-1+u,u,1-3u-a)/2\). The \(a\)-width switches at \(u=1/6\), a grid boundary. Absorb \(u\) times that width into the \(u^{-c}\) reference. At each shape endpoint \(s_0,s_1\), \(h/u\) is a minimum of fractional-linear functions with affine numerators, so the minima over \(u\) use endpoints, including the stated one-sided limit at zero. For each \(u\), concavity in \(s\) proves a two-term linear chord minorant. Its two terms give independent triangular \(s\)-reference measures with means \((2s_0+s_1)/3\) and \((s_0+2s_1)/3\). The code takes an upper bound for \(E h\) from its concavity in \((u,a)\) and a lower bound from separate concavity in \((u,s)\) (successively interpolate each variable). Those two bounds have opposite signs in the means of \(b\) and the third atom; both resulting atom means are rounded **up** before the reciprocal-product lower bound. The last \(u\)-slab can be omitted when its chord lower mass is zero.
- In rank 4, set \(t_i=R_{i-1}/a_i\). The domain is exactly \(t_4=1+z\), \(0<z<1\), \(t_i=2+s_i(t_{i+1}-1)\) for \(i<4\), \(0\le s_i\le1\), ignoring null faces. The triangular Jacobian is \(\prod da_i/a_i=\prod dt_i/t_i\), then the shape widths cancel internal \((t_i-1)^{-1}\) factors. The resulting density against \(z^{1-c} dz\,ds\) is \((1+z)^{c-1}f(t_1)g(t_2)g(t_3)\), where \(f(t)=t^{c-1}(t-1)^{-c}\), \(g(t)=(1-1/t)^{1-c}\). \(\log f\) and \((c-1)\log(1+z)\) are decreasing convex; \(\log g\) is increasing concave. Therefore evaluating the first two at an upper mean bound and the last two via endpoint log chords with a lower mean bound is lower-directed. The harmonic mean used in the code is at most the corresponding geometric mean and has the correct monotonicity in its endpoint entries. Multiplying these after Jensen on the **sum of logs** is valid even though the \(t_i\) are dependent.
- All active mass builders enclose \(u^{1-c}\) by integers at scale \(10^{24}\); `powerer` verifies the integral-root sandwich by exact integer powers, regardless of its floating initial guess. Fractions carry moment arithmetic, and only final lower masses are floored at \(10^{16}\). Neither float-based grouping nor the baseline shading proposal is proof evidence: groups retain endpoint unions and exact weight sums, and the final frozen/refined weights are checked positive and below the new certified raw integers.
- If a refined raw integer is \(m_C^{raw}\) and the parent ratio is \(w_0/m_0\), the emitted weight is \(\lfloor m_C^{raw}w_0/m_0\rfloor\). Hence \(\nu_{.602}(C)10^{16}/w_C\ge m_0/w_0\). The old integer log credit remains valid even though the law **changes** when making the refined cells. The final policy is checked against the weights, credit, and state/cell evidence **of that same refined law**. In the \(\nu_{.602}\)-normalized drawing on one cell its likelihood term is exactly \(\log((m_j/p_{sj})(\nu_{.602}(C)/w_C))\). The category credit is the \(w_C/m_j\) average of directed lower log bonuses.
- For trimer charts work in \((u,a)\), splitting each trapezoid on the three switch lines \(a=1/3,\ a=1-4u,\ a=1/2-u\); their common intersection is \((1/6,1/3)\). All clipped polygon vertices appear at chart boundary/line intersections or that crossing. With \(y\) fixed at either endpoint, each atom is affine on each clipped polygon; at fixed \(u,a\), it is affine in \(y\). A budget inequality with nonnegative chosen counts and nonnegative reserve parameter is therefore certified at the upward-rounded charts. For quads, fixing earlier shape coordinates and writing \(F_i(t)=a_i\) with \(t_i=t\) gives \(F_{i+1}(t)=F_i(2+s_i(t-1))[s_i+(1-s_i)/t]\), nonincreasing by induction. Holding \(t_i\) fixed, earlier relative coordinates increase \(R_{i-1}\) and \(a_i\). This proves the mixed directions of the individual extrema, not just bounds for all-low/all-high corners. The sidecar rows are emitted in the same native lexicographic order as the mass rows, with explicit alignment checks in the refinement script.

## 3. Whole coupon cost, including the last tag

For every state, bank \(B\in\{1,2\}\) (or reciprocal bank \(B=0\)), and capacity \(t=1+1/v\), \(0<v\le1\), the tabulated internal price upper-bounds the expected charge of **all** future subsets of size at least two. For \(B>0\), charge is \(\log(1+1/(B b_J(t)))\); for \(B=0\) it is \(1/b_J(t)\). At a new head, split on its selected submask \(S\). The disjoint parts are (i) subsets ending there, with \(|S|\ge2\); (ii) those with \(|S|\ge1\) and exactly one selected later atom; and (iii) those with at least two selected later atoms, for any \(S\). At the outer parent allow only proper \(S\), include direct nonempty subsets, and include the exactly-one-later case even for \(S=\varnothing\). This is why neither a singleton-only suffix nor the empty-set exclusion disappears or gets counted twice.

**For every cell, every actual profile in that cell, and every admitted bank offer**, the reserve for old counts \(k_i\) is lower-bounded. For the base selected sum use \(\min(\sum_{i\in S}a_i^+,1-u^- -\sum_{i\notin S}a_i^-)\); for the omitted sum use \(\max(\sum_{i\notin S}a_i^-,1-u^+ -\sum_{i\in S}a_i^+)\). Extra copies cost their upper endpoints. The code takes the maximum of two resulting lower bounds, one directly for the residual and one for residual minus \(u\). Division by a positive \(u\) uses \(u^+\) on nonnegative reserve and \(u^-\) for the negative signed intermediate, with a no-offer value when the needed latter endpoint is zero. Baseline all-ones gives future capacity at least 2 in the outer proper-mask case and at least \(1+2/v\) inside.

For the outer vertex and normalized alternatives: the trimer bound universally tests \(1-\sum k_i a_i\ge Tu\); at \(u=0\) only the budget is tested. In a quad, \(w_j=\sum_{i\le j}(1-k_i)a_i/R_j\) satisfies
\[
w_j={t_jw_{j-1}+1-k_j\over t_j-1}.
\]
It is increasing in \(w_{j-1}\), and its derivative in \(t_j\) at a lower input has sign opposite to \(w_{j-1}+1-k_j\). The computation chooses that adverse outward endpoint, then floors the signed result (rather than truncating a negative fraction towards zero). If the chosen denominator is singular, it supplies no favorable offer. Thus \(1+w_4\) is a lower bound for \((1-\sum k_i a_i)/u\). Discrete bank menus may omit good choices without invalidating any inequality. A finite bank product combines with the recursive bank; larger products fall back to the scaled reciprocal estimate. Different minimizing old offers for part (ii) and part (iii) are valid because these are **different supports**, not one joint budget.

For part (iii) make a continuation offer with \(v'\le v\) only if its rounded resolving-grid index is strictly earlier (outer may use the whole internal grid). The index lookup asserts exactly the first rounded grid value ≥ its directed argument. One-copy continuation always suffices because \(v'\le v/2\) inside and \(v'\le1\) outside. Capacities become less favorable when the query on \(v'\) is rounded **up**. Below the grid:
- Giving all extra slack \(1/v\) to the smallest atom gives reciprocal cost ≤ \(v\min J\).
- Giving each of the two smallest half that slack gives cost ≤ \(4v^2\min J\operatorname{secondmin}J\).
All other axes take one copy; flooring their additional counts is covered by the extra one copy. For all states, `D` majorizes the expected sum of all nonempty subset minima, and `D2` the expected sum of products of two smallest on nonsingletons; the initialization `4*Q` is checked to be a supersolution before downward iteration. This implies domination of each finite-depth truncation by induction starting at zero, and then of the increasing limits. Singleton minima sum to exactly one, so `D−Q` is a valid nonsingleton linear envelope. `D2` adds the one-later contribution using that all suffix atoms have total mass one. This checks the subgrid branches, not only the signs of recorded prices.

For part (ii), let \(\Lambda_s\) be the expected counting measure of all future **individual** atoms in future residual units. Its mass-weighted integral is one by telescoping residuals. Write \(N_s(z)=\Lambda_s((z,1])\) and \(M_s(z)=\int_{(0,z]}x\,d\Lambda_s(x)\). These have exact recursions
\[
 N_s(z)=E_s[\#\{a_i>z\}+N_{s'}(z/u)],\quad
 M_s(z)=E_s[\sum_{a_i\le z}a_i+u\,M_{s'}(z/u)] .
\]
For the count use high atom endpoints, round \(z/u^+\) down; for the mass use low atom endpoints for inclusion but high endpoints for their weights, round \(z/u^-\) up and use \(u^+\) outside. For \(z\ge1\) the boundary is \(N=0,M=1\); zero lower \(u\) is handled by \(M(1)=1\). Arity-four grouped residual endpoints round outward again; other ranks use the native ones. Dependency indices are at least \(\min(T,2i)\), so parallel bands reference only completed bands. Counting uses strict \(>\), while mass includes threshold equality.

For every later atom \(x\in(0,1]\), an admitted menu \((p_j,t_j)\) of products and reserve lower bounds grants clone capacity at least \(b(x)=\max_j p_j\lfloor t_j/x\rfloor\), with a one-copy old fallback supplying positive capacity at \(x=1\). For every integer \(m\ge1\),
\[
b(x)\le m \quad\Longleftrightarrow\quad x>T_m:=\max_j{t_j\over1+\lfloor m/p_j\rfloor}.
\]
Sum the **positive** loss differences against \(N_s(T_m)\), using thresholds rounded down, through \(m=L\), with coefficient \(\ell_B(L)\) at the cutoff. For \(B>0\) a difference is exactly \(\log(1+1/[m(B(m+1)+1)])\); the reciprocal difference is \(1/(m(m+1))\). On \(x\le z=\min(1,T_L)\) use \(b(x)\ge\max_j p_j(t_j-z)/x\), and evaluate \(M_s(z)\) with \(z\) rounded up. The alternative global bound uses \(z=1\) and total tag mass one. Deleting the terms below the guaranteed integral pack at \(x=1\) is valid; flooring \(T_m\) and ceiling \(T_L\) wind up on the **opposite, correct** sides. Taking the smaller of two such complete upper bounds is safe.

## 4. Precision, stationary argument, and arithmetic

`loss` uses a positive atanh series at \(x=1/(2k+1)\) with terms rounded up and an explicit \(3x^{25}/25\) upper tail (the rounded \(x\) is still less than \(1/2\)); outside its table \(1/k\) is an upper bound. For lower likelihood logs normalize the integer ratio to \([1,2)\). Its atanh parameter is in \([0,1/3)\); each of 17 terms is floored at scale \(10^{14}\), and the analytic tail is <1 unit. Negative dyadic exponents use the **upper** \(\log2\) enclosure so the log remains lower. The finite-state bias is a proposal rounded to an integer, then the row minimum of \(r_s+(Ph)_s-h_s\) over recurrent states is verified with downward integer division; stationary averaging exactly cancels the bias. The upper slope bias is handled by the row maximum and ceiling. Connectivity and the active set are checked by exact state transitions. Changing the floating proposal does not alter the correctness of the final inequality.

For the same law \(Q\), its log likelihood at \(c\le c_0=.602\) decreases by \((c_0-c)E_Q[-\log u]\) per root. Noninitial prime cells use the known exact cubic grid (the stored \(10^9\)-scale lower endpoint is too coarse near zero). In the first window \([0,h]\), the true density relative to \(u^{-c_0}\) has increasing weight \(1/(1-u)\); the covariance of that increasing function with decreasing \(-\log u\) is nonpositive. Its conditional mean therefore is at most \(-\log h+1/(1-c_0)\) under the original reference. Other cells use the nonzero integer lower endpoint, or the truncated log at \(10^{-64}\). The omitted positive log is bounded by \(4(10^{-64}/u)^{1/4}\). For every emitting state the law/raw density ratio is at most \(\max_{s,j}10^{16}p_{sj}/m_j\), since \(w_C\le10^{16}\nu_{c_0}(C)\). In rank \(r\le4\) every atom exceeds \(2^{-r}\) (failed crossings retain at least half and the last crosses), so integrating over \(u\) and dropping restrictions on the \(r-1\) other unit coordinates bounds the raw fractional moment by \(\sum_{r=1}^4 2^{r^2}/(1-c_0-1/4)\). This proves the uniformly small remainder used by the slope check.

For this frozen law the archived category masses sum to \(28,767,290,173,643,129\), each ≤ \(344,032,149,863,925\); policy row totals are in \([9,999,999,999,984,\ 10,000,000,000,013]\). The CDF integer indices are below \(32769\cdot512\), the resolving grid has 2,753 points, and the tag count is bounded by \(60Q+30\) (at most 4 new atoms plus rounding per each of 15 descending threshold bands, \(Q=10^9\)); the tag mass is capped at \(Q\). In the archived parameter range the smallest atom endpoints are ≥ \(Q/16\); the maximum interior capacity is 1025, and even an unadmitted balanced proposal has each multiplicity <20,000. Its product and stored bank product fit signed 64-bit. Signed reserve products use 128-bit before division, `rem*Q` in the chart is ≤\(Q^2=10^{18}\) when nonnegative, and the quad recurrence has at most a factor 2 per early step and <97 at a nonsingular last lower endpoint. Menu capacities are capped at \(10^7Q\); products of caps and banks are below \(2\cdot10^{33}\). The per-cell summed debit is <\(80Q\) since each direct option has price ≤\(Q\), the linear bound gives `val` ≤\(3Q\), and every tag has a smooth fallback ≤\(Q\). Using the exact mass and row budgets, the weighted accumulation is well inside signed 128-bit. Checked rounding and nesting mean 2-thread addition order is immaterial. A hostile toy deliberately choosing too much composite mass tripped the first `D` supersolution assertion rather than passing on an unjustified initializer; the frozen policy must pass this test.

The recorded directed gain \(g=94941418874/10^{14}\) and slope upper \(A=319937273165581/10^{14}\) give
\[
c_0-g/A=96253648513402881/159968636582790500
=.6017032498966607\ldots<.60170325 .
\]
At the exact requested decimal, the strictly positive lower log surplus is
\[
g-(c_0-.60170325)A=132248455353/400000000000000000000
\]
and \(P^\star(.60170325)\ge2+2[g-(c_0-.60170325)A]=400000000132248455353/200000000000000000000>2\). In fact every \(c\in(c_0-g/A,c_0]\) has strictly positive margin. At the exact fractional endpoint the verified bound is only \(P^\star\ge2\), not a strict sign. Monotonicity proves the crossing upper, including the sharper fraction (equivalently take the infimum of these strictly positive signs).

## 5. Independent numerical checks and limitations

The full source replay from a `git archive` of **`60233af`**, with `taskset -c 0,1`, `OMP_NUM_THREADS=2`, and no repository writes, **passed in 27m11.72s** (peak RSS 1,036,788 KiB, 997 MiB scratch). The default matrix rebuild (no cache flag) was requested at `.60170325`. All four original baseline digests and all six final input digests matched, with the intended fine/body counts and 1,324,800 trimer sidecar rows. The newly built integer matrix passed its exact SHA-256 check, and `cmp` against the archived expansion passed byte for byte; it has SHA-256 `92f60941e62ee55a90e98685ae94c78b86d53d8886d5dc86919f37d06ea588ea`. The log gives the exact rational right endpoint and strict sign at the requested decimal. The 7,077,888-cell source job and unrelated `.601` transfer were not started; their documented parallel elapsed times and transfer memory requirements are not comparable to this two-CPU right-endpoint replay. The 19,267,584-cell chart is the optional stricter negative sign, not a refinement of the fixed-law positive matrix.

Independent toy checks, executed against the actual compiled production C++:

- `audit-63/check_toy_price.py`: all 16 ordered pairs of ranks 1–4 and 8 conditional matrix entries, against brute-force exact integer knapsack in original units for every finite two-head exterior subset. The comparison is to an **upper** enclosure of the true brute-force finite log price (exact rational atanh partial sums plus the explicit omitted tail). With and without both sidecars, the production matrix exceeded these finite exact benchmarks by more than `.118515`. The positive gaps include genuine post-depth-two coupons; this check is not a reproduction of the claimed narrow global sign.
- `audit-63/check_cdf.py`: three states, four mixed head ranks, four resolving meshes, with exact and widened supports. All 3,846 count and mass comparisons passed against an independent exact depth-by-residual-exponent calculation with a rigorous all-depth cutoff for `> z`, including equality and the total tag mass boundary.
- I expanded the archived standard matrix and checked its exact SHA-256 (`92f60941e62ee55a90e98685ae94c78b86d53d8886d5dc86919f37d06ea588ea`). The stock sign verifier on the **locally reconstructed** inputs and that archived matrix reproduced the exact target sign, gain, slope, and the three drift diagnostics (`.48767774824441`, `.67868946161696`, `-2.14145836239642`).
- Separately, `audit-63/check_stationary.py` proved the arithmetic on that byte-identical matrix without using the stock relative-value bias or log functions. With directed 26-term rational atanh bounds, calculate the exact \(\ell^1\) one-step residual of an integer fixed-point probability proposal. Every state picks category 0 twice with probability at least \(\delta = \min_s p_{s0}^2>0\), which sends all histories to state 256. Thus \(\|x-\pi\|_1\le 2\|xP-x\|_1/\delta\), at most `8.74342485589506792e-23` on this run. The independent lower gain floor and upper slope ceiling are `94941418896` and `319937273165525` in units \(10^{-14}\), giving a lower log surplus `3.30848781495687869e-10` at the exact target.
- Optional arithmetic only: the archived chart hash matches `f33301a7e4c4c0e9549736d6170f7982f73a5509a29c026db0252cc4b40e1c79`. The recorded endpoint numerators satisfy the stated integer Hölder inequality at `.60108794`. These arithmetic checks are not an independent audit of the optional negative-sign source chart or its transfer.

For the cell-count identification, I also spot-checked the separate `60233af` producers `m1-exact/reverse_upper_cells.cpp`:9–24,34–58 and `m1-exact/reverse_upper_tables.py`:8–17: they use the same canonical chart but **upward** raw mass endpoints (decreasing \(f\) at the lower endpoint, increasing \(g\) at the upper endpoints, last-factor right-power primitive with decreasing denominator at the left endpoint). The old reserve price now uses upper packing caps, unlike the right endpoint's feasible lower offers. A primitive straddling a largest-axis bin can send its mass to both bins, which is only an overcount in the upper-direction task. The historical banked gzip has SHA-256 `f989d1f33216e6fa21373744f4b92c718d70cddc05bc444c72893088bd73caef` on this checkout. This source spot-check does not independently certify the entire negative-sign transfer or its final reported number.

## 6. Higher resolving grid at `cf8a8df`

The six law, cell and sidecar inputs and the numerical sources are unchanged from `60233af`. The only differences in the certificate directory are the high option of the replay script and its two recorded matrix/check files. The resolving bands become `960 960 800 560 400 256 160 112 64 48`, the CDF mesh \(49152\), and the tag cutoff \(192\) instead of \(160\). In §4 replace \(32769\cdot512\) by \(49153\cdot512<2^{31}\), the resolving grid count by \(4321\), and \(60Q+30\) by \(64Q+32\) (at most 16 dependency bands). The cutoff is still below 256. Neither the base packing budget nor the lower residual bound changes. The signed integer estimates of §4 continue to hold.

I also rebuilt **the higher-grid matrix** from C++ (`M1_REPLAY_THREADS=4 M1_QUAD_REFINEMENT=high`), reusing the six independently regenerated, hash-verified common inputs. This was not a second build of the common inputs. The fresh computation took 946.9 seconds and passed the expected matrix SHA-256
`9da3ad3a80ef89b4f2fb57d90684d2c2aaefa09006df42e3fce66faffb7f68fe`.
`cmp` also matched the expansion of `checks/recorded.quad-hi.cost.gz` byte for byte. The three upper row diagnostics were `.48767774824441`, `.67868946161696`, `-2.14148304767971`.

For the high matrix the recorded gain is \(g'=97339641076/10^{14}\) with the same slope bound \(A\). Thus
\[
 c_0-g'/A=96252449402301881/159968636582790500
 =.60169575398292019\ldots .
\]
At \(.601696\), the directed lower log surplus is \(4919377103961/6250000000000000000>0\), giving
\(P^\star(.601696)\ge6250004919377103961/3125000000000000000>2\).
The independent stationary check on both the archived and newly compiled outputs gives a gain floor of 97339641098 and a slope ceiling of 319937273165525 in units of \(10^{-14}\); the directed lower surplus is at least \(7.87100564970242156\cdot10^{-7}\).

## Reproduction

From `erdos-872/order-run/`, with Python 3, Bash, GNU C++20 and OpenMP, and **without** Python optimization:

```sh
export OMP_NUM_THREADS=2
python3 -B audit-63/check_cdf.py
python3 -B audit-63/check_toy_price.py
script=m1-exact/lower_quad_certificate/replay.sh
work=$(mktemp -d)
unset M1_USE_RECORDED_MATRIX M1_QUAD_REFINEMENT
bash "$script" "$work" .60170325
python3 -B audit-63/check_stationary.py "$work"
M1_QUAD_REFINEMENT=high bash "$script" "$work" .601696
python3 -B audit-63/check_stationary.py "$work"
```

The second run reuses the hash-verified common inputs, not the matrix. `M1_USE_RECORDED_MATRIX=1` instead decompresses the recorded matrix: a check of its sign arithmetic but **not** a source regeneration. The two Python toy checks compile the actual C++ sources in temporary directories.
