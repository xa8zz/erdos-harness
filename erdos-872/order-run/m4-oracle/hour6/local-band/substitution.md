# Exact integer clone budget: substitution closure

For a tied support family, say it has an **augment-only certificate**
if for every donor with integer counts the following total is at
most one:
\[
\sum_{F}
\frac{\prod_{i\in F}k_i}{B^+_F(C;k)}.
\]
Here \(C=\sum_i k_i t_i\) is donor mass, the sum is over supports
contained in the donor (zero counts are allowed outside them), and
\(B^+_F(C;k)\) is the maximum count product using only its labels,
with count on each label not less than the corresponding \(k_i\).
Extra capacity beyond the donor can only help. An ordinary
certificate instead uses \(B_F\) without the non-shrinking
constraint.

**Closure.** In an augment-only family \(\mathcal F\), replace each
label \(i\) of cost \(t_i>0\) by a family \(\mathcal G_i\) on its own
disjoint pool, every support in that family having cost \(t_i\).
Each joined target chooses an outer support \(F\in\mathcal F\) and
one inner support \(E_i\in\mathcal G_i\) for each \(i\in F\), then
takes their union. The joined family need not use every combination.
If all inner families have ordinary certificates, the joined family
has an ordinary certificate. If they all have augment-only
certificates, the joined family has an augment-only certificate.

Let \(C_i\) be physical donor mass in pool \(i\), \(k_i=\lfloor
C_i/t_i\rfloor\). A pool with \(k_i=0\) contains no complete supported
inner target. For an inner target \(E_i\) and any positive integer
count vector costing at most \(C_i\),
\[
\min_{j\in E_i} n_j\le\lfloor C_i/t_i\rfloor=k_i,
\]
because the distinct target costs sum to \(t_i\). Spend at most one
whole extra \(t_i\) to increase such a coordinate by 1. This multiplies
the product by at least \((k_i+1)/k_i\). Repeat at budgets
\(C_i+\ell t_i\): the multipliers telescope. Thus extending budget
to \(C_i+(m_i-k_i)t_i\) increases the optimal box by a factor at least
\(m_i/k_i\) for any integer \(m_i\ge k_i>0\). The lemma also holds
for any feasible starting box, and never decreases a coordinate.

Choose the outer optimal augment-only count vector \(m\) on \(F\).
Its extension cost is at most \(\sum_{i\notin F}k_i t_i\), which is
physically available in the omitted pools. Keep the **full** physical
base budget \(C_i\) for each selected pool, not just \(k_i t_i\).
Increase each selected inner box using the extension lemma. The
union of these boxes is physically feasible and gives
\[
\frac{\prod_{x\in\bigcup_i E_i} k_x^{\rm phys}}{B_{\bigcup_i E_i}}
\le
\frac{\prod_{i\in F} k_i}{\prod_{i\in F}m_i}
\prod_{i\in F}
  \frac{\prod_{x\in E_i}k_x^{\rm phys}}{B_{E_i}(C_i)}.
\]
Use \(B^+\) instead of \(B\) throughout if local augment-only
certificates are available, since the constructed vector is then
augment-only. Summing first over the inner support choices bounds
each product of sums by one. Summing the remaining outer terms
gives at most one by the outer certificate.

Consequences include Cartesian joins (one outer support), disjoint
unions of tied-family pools of equal cost (an outer family of
singletons of equal cost, each using all virtual counts), and
replacement of each label by a packet of fixed total cost.
The argument does not require rational independence and does not
claim arbitrary overlapping pools have this property: disjointness
is what keeps reuse of donor mass and of counts exact.
