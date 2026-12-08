# Independent M1 single-smallest-pivot sparse-dimer sign

At \(c=.61\), the all-rank static pressure **before the root half** is
at least \(200102118774755/10^{14}=2.00102118774755\) using the supplied
integer categorical policy but a different physical grid, residual grid,
cost implementation, logarithm bounds and exact stationary solve.
Replaying the original 384 subdivision check gives precisely
\(200054203230254/10^{14}\). This checks the static input to `1005844`,
not the physical signed game handoff.

* A complete head is the forced half. For a dimer the two proper
  singleton stops cost their individual \(\log(1+1/\lfloor1/a\rfloor)\)
  and \(\log(1+1/\lfloor1/b\rfloor)\). They do **not** give two halves.
  For a continuation budget \(t=1+1/v\), a two-atom stop has capacity
  \(\lfloor(t-a)/b\rfloor\), repeating **only the actual smaller atom**
  \(b\le a\). Singletons use \(\lfloor t/a\rfloor,\lfloor t/b\rfloor\).
* After any subset of the head is selected, its complementary head
  mass \(z\) gives next parameter \(uv/(1+vz)\), obtained by directly
  rescaling the residual capacity. Summing over every subset (including
  both empty and full) stops uniquely at the last root used. At the first
  incomplete head the proper selections have \(v=u/(1-u)\) and, for a
  dimer, also \(u/a,u/b\). There is no rank cutoff in the recursion.
* Each immediate cost at \(t\) is at most \(v\min S\) since
  \(k\ge(t-\sum_S x)/\min S\ge1/(v\min S)\). Thus the affine supersolution
  starts from \(4v\); the independent code verifies and tightens its
  linear slope using 50 descending all-state integer updates. These
  are supersolutions for the monotone limit of every finite future, not
  a truncation at 50. On the independent grid \(v_i=(i/4096)^2\), use
  the linear bound for \(i<8\); elsewhere solve the entire positive
  recurrence rounding every possible next \(v'\) to its upper mesh knot,
  always strictly earlier. The ceiling index is found by exact integer
  square comparisons, not floating point.
* The prime cells are 32 equal-\(u\) subdivisions of each supplied *coarse*
  cubic policy category. For a lower prime mass use the linear tangent
  to \(1/(1-u)\) at the left endpoint along with integer brackets on the
  \(u^{.39}\) primitive. Dimer masses integrate the piecewise-affine shape
  width \(w(u)=\min(u,1-3u)/2\) exactly up to directed fractional powers,
  with 1024 residual and **40** relative-shape cells. At \(a=(1-u)/2+
  \theta w(u)\), one has \(ab=(1-u)^2/4-\theta^2 w(u)^2\); it decreases
  in \(\theta\) and in \(u\) on either side of \(1/4\). Its maximum is
  therefore the lower-left physical corner. (Above \(1/4\), the derivative
  numerator is \(-2(1-u)+6\theta^2(1-3u)\le4-16u\le0\).)
* The stationary policy first selects a category with its fixed weight,
  then a fine cell according to the directed *lower* cell masses, then the
  true conditional law there. Therefore the true likelihood divided by
  the proposal is at least total lower category mass / probability of that
  category. One may change fine cells without changing the categorical
  Markov chain.
* `stationary.py` reconstructs all 80 transitions from (age, most recent
  coarse digit, older half flag), checks that every dimer occurs only
  at age four, and solves the 80-state stationary distribution exactly
  over the rationals. It is unique, positive everywhere and sums to one.
  A separate 34-term fixed-point atanh log enclosure yields stationary
  log surplus at least \(51059387377/10^{14}\) including one half.
  Jensen and \(\exp x\ge1+x\) prove the displayed pressure. The dimer
  frequency lies in \([.02492588935166,.02492588935167]\). These are
  first-omission *parent* charges; regrouping to the last pivot preserves
  the stationary mean by nonnegativity/integrability, not pointwise per row.

```bash
gzip -dc dimer_gap4_policy.txt.gz >policy.txt
python3 -B expenses.py >tariffs.txt
python3 -B cells.py 4096 1024 40 >alternative.cells
g++ -std=c++20 -O3 resolvent.cpp -o independent
./independent policy.txt alternative.cells tariffs.txt 4096 >alternative.cost
python3 -B stationary.py policy.txt alternative.cost  # SymPy; exact solve
```
