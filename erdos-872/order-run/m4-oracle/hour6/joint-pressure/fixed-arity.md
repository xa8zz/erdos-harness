# A uniform bounded-arity pressure gap for genuinely joint static budgets

**Theorem.** Restrict the canonical root law to ranks \(1,\ldots,K\),
\(K\ge49\). Let \(P_K^\star(c)\) be its before-half static pressure with
the ideal per-subset integer prices \(\gamma_E^\star=1/b_E^{\mathbb Z}\).
A measurable label-symmetric *joint* static price system has
\[
                  P_K^\gamma(c)\ \ge\ P_K^\star(c)+\delta_K
                  \qquad(0\le c<1)
\]
for a positive constant independent of \(\gamma\) and even of \(c\) on
this interval. A sharper multiplicative lower bound, below, depends on
\(c\). No useful numerical size is asserted.

**Scope is essential.** The condition is one donor budget across all
offered slot types in a common sum/rank layer at a fixed parent and fixed
external context. In particular all tied Hamming types are tested
*together* against all arithmetically feasible donors, not just compatible
target completions. Common external conditions such as a previously fixed
prefix can vary from parent to parent. The proof requires the arithmetic
test for each such menu. It does **not** separate the more generous class
in `all-subset-obstruction.md` that expressly permits a separate phase for
each support type: \(\gamma=1/b_E^{\mathbb Z}\) itself passes those
separate tests. A price separately tailored to an entire target with no
joint constraint across the alternative targets has the same problem.
The assertion is about a continuum static pressure, not actual game play.

## 1. One-root replacements cost uniformly bounded log weight

Use independent, *locally normalized* root profiles
\((\mathbf a_j,u_j)\) for the raw measure
\(\mu_{K,c}=u^{-c}\prod da_i/a_i\) on the disjoint union of ordered
root domains, with total mass \(M_{K,c}\). With at most \(K\) factors
the smallest head atom is strictly larger than \(s_K=2^{-K}\): each
noncrossing prefix leaves at least half the previous residual, while
the crossing last atom exceeds half the entering residual. Also each
root leaves \(u<1/2\). Thus \(0<M_{K,c}<\infty\) for \(c<1\).

At parent \(i\), let \(L_i\) denote the sum of \(\log(1+1/b_E)\) over
nonempty exterior subsets of all its remaining atoms through the end
of the finite word. Each such subset omits a head atom of size
\(>s_K\). For a subset of \(k\) positive sizes \(x_j\), give the
\(j\)-th atom \(1+\lfloor s_K/(k x_j)\rfloor\) copies. This is strictly
feasible, so its log cost is at most
\((k/s_K)^k\prod x_j\).

The chronological atom list satisfies \(x_n\le2q^n\),
\(q=2^{-1/K}<1\) (\(n\) starts at one). Thus the degree-\(k\)
elementary sum is bounded by
\[
 A_{K,k}=\frac{2^k q^{k(k+1)/2}}{\prod_{\ell=1}^k(1-q^\ell)} .
\]
This follows by summing over increasing indices; the product in the
denominator stays bounded away from zero. Define the finite constant
\[
 B_K=\sum_{k\ge1}(k/s_K)^k A_{K,k-1}<\infty .
\]
If a subset must hit some atom in heads \(j,j+1,\ldots\), \(j\ge i\),
the sum of its degree-\(k\) products is at most
\(2^{-(j-i)}A_{K,k-1}\): charge it to one hit, and use the total
remaining mass bound \(2^{-(j-i)}\). Thus these affected coupons
in \(L_i\) cost at most \(B_K2^{-(j-i)}\). In particular \(L_i\le B_K\).

Fix every root shape except \(j\). Changing \((\mathbf a_j,u_j)\)
can indeed rescale **every later atom** at every earlier parent. But
all coupons entirely before \(j\) are unchanged, all affected ones
fall in the just-bounded sum, and parents after \(j\) see unchanged
locally normalized profiles. Removing the \(j\)-and-later terms
from parents \(i\le j\) therefore leaves a constant independent of
the replacement, plus a residual log cost in \([0,2B_K]\). Under
the length-\(d\) **ideal** Gibbs law
\(\mathbb P_d^\star\propto e^{-\sum_iL_i}\prod_i\mu_{K,c}\),
\[
 \mathbb P_d^\star(d\mathbf a_j\mid\mathbf a_{-j})
 \ \ge\ e^{-2B_K}\,\mu_{K,c}(d\mathbf a_j)/M_{K,c}.
\]
The matching upper inequality has \(e^{2B_K}\). This is uniform in
word length, position, and exterior history.

## 2. A full-dimensional marked rank-49 mixture

Use the exact `d3e7393` witness \(r=48,\ \ell=12,\ C_0=192.5\).
Take \(w=2\) and \(a_i=1+\epsilon_i\) with the \(\epsilon_i\)
independently uniform in fixed disjoint positive intervals in
\((0,10^{-4})\). Use labels \(a_i/C_0,(a_i+w)/C_0\), one of each
in the donor. For each of the \(N=\binom{48}{12}\) light-choice
patterns \(J\), let \(E_J\) choose exactly one label per pair.
All costs are \(t=(120+\sum\epsilon_i)/C_0\), the donor fits with
strict slack, and every individual integer cap is exactly
\(b=2^{36}\) throughout these open boxes. Indeed the nominal better
products cost at least 193; an attaining product costs at most
\(192+192\cdot10^{-4}<C_0\) after perturbation. Internally nongeneric
parameters have probability zero.

Draw \(J\) uniformly and independently draw \(u\in(.0025,.003)\)
uniformly. Use the whole rank-49 root consisting of the unique
largest filler \(1-u-t\) and these 48 atoms. Its first atom is
below \(1/2\); before all 36 heavy labels are used the remaining
12 lights alone outweigh any heavy; before the last light, a
remaining light plus \(u\) outweighs the current light. The last
light exceeds \(u\). Thus exactly the final prefix crosses, with
strict room; the marked 48-support is exterior because it omits
the filler.

This law \(\nu\) on roots is **not singular**: for each pattern the
map from \((\epsilon_1,\ldots,\epsilon_{48},u)\) to the 49 sorted
atoms, including the filler, is affine with absolute determinant
\(C_0^{-48}\). Its density is bounded and supported in a compact
interior patch. Consequently \(\mu_{K,c}\ge\mu_{K,0}\ge m_0\nu\)
for a fixed \(m_0>0\). There is no requirement that 96 coordinates
of a random *root* satisfy a tie. The correlated 96-label **donor**
provides the constraint; every individual 49-atom target patch
has full dimension.

At fixed parameters and residual \(u\), every pattern has the *same*
filler, total slot cost, rank, and scaling of the later roots.
Joint admissibility gives \(\sum_J\gamma(E_J)\le1\). Individually
\(\gamma(E)\le1/b_E\) by the usual clone donor. Hence the marked
log survival increase \(D=\log(1+1/b)-\log(1+\gamma(E_J))\ge0\)
has
\[
    \mathbb E_\nu D \ge
    \eta_0:=\frac{1/b-1/N}{1+1/b}>0 .
\]
No continuity or identification of one consistently underpriced
pattern is needed.

## 3. Pressure

Let \(D_j=0\) off the marked root patches; on them it is the log
increase for their unique non-filler support. Each marked coupon
has its own first-incomplete parent. All other coupon increases
are nonnegative. The conditional minorization implies
\(\mathbb E_d^\star D_j\ge e^{-2B_K}m_0\eta_0/M_{K,c}\) for every
site, including boundary sites. By Jensen,
\[
 \frac{Z_d^\gamma}{Z_d^\star}
 \ \ge\ \mathbb E_d^\star e^{\sum_j D_j}
 \ \ge\ \exp\{d\,e^{-2B_K}m_0\eta_0/M_{K,c}\}.
\]
Take \(d\)-th roots (or liminf for depth-varying admissible menus).
Since \(P_K^\star\ge M_{K,c}e^{-B_K}\), an additive choice is
\(\delta_K=e^{-3B_K}m_0\eta_0\) by \(e^z-1\ge z\). After the
compulsory half both pressures and this gap are divided by two.

## 4. Why the uniform replacement argument fails at unbounded arity

Even changing a **rank-one** terminal root in a two-root word can
have unbounded influence. Take a first root of \(m\) near-equal
atoms, initially \(a=1/(m+.9)\), leaving \(u=.9a\). All proper
prefixes fail and the last crosses, strictly. In the second and
last root, use a prime head of relative size \(s=.52\) or \(s=.96\).
Consider the \(m\) exterior subsets that omit precisely one
first-head atom and add this child atom. In units of \(a\), one
copy of every \(m-1\) fixed head leaves \(1.9\) for the child.
With one additional head copy it leaves \(0.9\), and two extra
copies are impossible. Their exact capacities are consequently
\[
 \max\{\lfloor1.9/(.9s)\rfloor,\ 2\lfloor1/s\rfloor\}
 =\begin{cases}4&s=.52,\\2&s=.96.\end{cases}
\]
All other changed earlier-parent charges are nondecreasing in
\(s\); the terminal prime has no exterior charge of its own. The log
survival loss is at least \(m\log(6/5)\). This persists on fixed
small intervals about the two \(s\)'s and open, distinct-cost
perturbations of the first profile (depending on \(m\)). Thus even
the conditional probability of a fixed large-prime interval
relative to a fixed small-prime interval can tend to zero, ruling
out a uniform conditional lower bound vs the raw law over all
exterior histories. Already at one site the coatom charges of a
large near-equal head suppress its own density exponentially.
This disproves the proposed *uniform comparison*, not an unbounded-
arity strict pressure gap by other means. Nor does a bounded-\(K\)
gap alone compare \(P_K^\gamma\) to the larger \(P_\infty^\star\).
