# Integer pair locks and all-rank smooth offers coexist

Use a donor of capacity \(R\), with distinct label costs \(a_i>0\) and
multiplicities \(k_i\ge1\). The eligible supports all have cost \(t\)
and are internally linearly independent over the rationals. The
[compulsory locks](locked-upper.md) have already been deleted, so every
remaining label on a support is \(\le s=R-t\). Bare singleton labels
receive their exact floor offer separately. For every other support \(E\)
put \(d=|E|\) and call it **pair-locked** when the sum of its two
cheapest labels exceeds \(s\). Give it the offer
\[
 g(E)=\begin{cases}
  (1+\lfloor s/\min E\rfloor)^{-1},& E\text{ pair-locked},\\
  d^d\prod_{i\in E}a_i/R^d,&\text{otherwise}.
 \end{cases}
\]
Here \(\min E\) means the minimum cost. The first price is the full
integer optimum: with the base copies installed it is impossible to
repeat two distinct labels, and repeating the cheapest label is best.
In particular this upgrades **every pair with \(t>R/2\)**, without
deleting the smooth offers at any rank.

**Theorem.** These offers obey the simultaneous unit donor budget.
To see this use the following equivalent formulation of the
[all-rank homogeneous theorem](https://github.com/xa8zz/erdos-harness/blob/5f73d51/erdos-872/order-run/m4-oracle/hour6/real-budget/harmonic-budget.md):
given a common real vector space and vectors \(z_i\), a family of
supports \(U\), each centered (\(\sum_{i\in U}z_i=0\)) and of vector
rank \(|U|-1\), has
\[
            \sum_U |U|^{|U|}\prod_{i\in U} x_i\le1
            \quad(x_i\ge0,\ \sum_i x_i\le1).
\]
The original proof constructs precisely such vectors by quotienting
by a common sum. Alternatively lift the \(z_i\) to \((z_i,1)\) for
each size class when they have common rank; for mixed ranks simply
apply the displayed tangent-operator proof directly. In every
remaining positive-coordinate face, the span of the surviving vectors
has dimension at least \(|U|-1\) for each surviving edge, as required.
Centered supports cannot properly contain one another, because their
sole relation is the constant-coefficient sum.

If no pair-locked support occurs this is the homogeneous theorem.
Otherwise fix one such \(E\). Every other support \(F\) omits at most
one label of \(E\), since all omitted labels are present at cost at
most \(s\) outside \(F\). Positivity excludes containment; thus
\[
          F=(E\setminus\{v\})\cup U,\quad U\cap E=\varnothing,
          \quad \sum_{i\in U}a_i=a_v,\quad |U|\ge2 .
\]
A singleton replacement would be the same aggregated cost. Such an
\(F\) is not pair-locked: two of its replacement labels already cost
at most \(a_v\le s\). In particular \(E\) was the unique pair-locked
signature. The replacement sets \(U\) from distinct supports are
distinct, since their cost sum identifies the omitted \(v\).

Represent the donor costs in their finite-dimensional rational vector
space, **quotient by the span of all of \(E\)**, and extend scalars to
\(\mathbb R\). Each \(U\) is centered in this *same* quotient,
including replacements of different \(v\)'s. Its vector rank is
exactly \(|U|-1\). Indeed, lift a putative second relation to a
combination in the span of \(E\), eliminate its coefficient at \(v\)
using \(a_v=\sum_U a_i\), and use internal independence of \(F\).
Only a multiple of the displayed centered relation can remain.

Put \(a=\min E\), \(J=1+\lfloor s/a\rfloor\). At most one label of
\(E\) repeats, since repeating two costs more than \(s\). Call its
multiplicity \(k\); put \(k=1\) if none repeats. When \(k>1\), every
refinement must omit that repeated label: otherwise the other
omitted label and an extra copy of the repeated one together cost
more than \(s\) outside \(F\). All retained core labels therefore
have multiplicity one. The total donor mass \(D\) outside \(E\) and
its copies is at most \(s-(k-1)a\).

The smooth offer on \(F\) is no greater than the smooth offer on \(U\)
at capacity \(s+a_v\): in the unconstrained real product maximum
permitting positive counts, fix every retained core count to one and
then balance the rest. Apply the centered-support theorem to the
outside donor mass fractions \(k_i a_i/D\), with zero load when
\(D=0\). Since \(|U|\ge2\) and \(D\le s\), their **joint** load is
at most \((D/(s+a))^2\). The load including \(E\) is thus at most
\[
          \frac{k}{J}+
          \left(1-\frac{ka}{s+a}\right)^2\le1\qquad (k<J).
\]
For the last inequality put \(B=(s+a)/a<J+1\); if \(k\le J-1\),
\(J(2B-k)-B^2\ge J(2B-J+1)-B^2=J-(B-J)^2\ge0\).
At \(k=J\) the outside mass is less than \(a\), so no refinement fits.

If a separate singleton of cost \(t\) occurs, the non-singleton
supporting donor effectively has capacity \(R'=R-kt\). For a
pair-locked support at the **full** capacity, \(t>s\), so no full
singleton can coexist at all. For the other offers the original
smooth price scales by \((R'/R)^d\), \(d\ge2\), and the singleton
floor slack is just the displayed inequality. The original
compulsory-lock argument supplies the common normalizations before
this step.

## A different compatible mixed rule

Depending on the theorem for degree-three and triple-locked residuals,
one may instead use exact integer on pair-locked supports, clamped
real on degree at most three or on triple-locked supports (sum of the
three smallest \(>s\)), and zero on the rest. If a pair lock is
present, any contributing refinement has \(|U|=2\): if it has more,
its three cheapest coordinates cost at most \(\sum_U a_i=a_v\le s\),
and the retained core has size at least one. The retained-core/AM–GM
bound still works with clamped real because these two remaining real
counts at the balanced solution are at least one
(\(s+a_v\ge2a_v\)). Use the same joint quotient proof. With no pair
lock this reduces to the triple-lock theorem. This is *not* a proof
of adding every triple-lock real bonus to all smooth offers.

## Numerical interface

`locked_transfer.py --pair-locked-smooth` applies the first rule to
every actual known exterior support. The native lower prices are
monotone in every factor cost. Entering the pair-lock region can only
increase the smooth price. Stripping a newly compulsory label can only
increase the smooth price by AM–GM (forcing its count to one); in
a pair-locked support the slack \(s\) and the least residual label do
not change unless the residual is exhausted. The previous smooth
degree-three baseline on synthetic coordinates is retained. Fine tag
windows delete the finitely many pair-sum/slack and floor equalities
alongside the old thresholds. For internal independence the fixed
cutoff bounds support sizes, so one need only exclude the finitely
many primitive relations forced by the finitely many possible
incidence matrices of tied patterns—not a uniform lower bound on
all rational relations.

At \(c=3/5\), 130,000-particle depth-16 estimates (cutoff 0.0012,
rank at most 8, seeds 7691 and 18131) put this rule at
1.995339/1.997006 before division by two, versus 2.000216/2.001596
for all-rank smooth after locks alone. These are *not* rigorous signs.
The `1440/72` directed mesh gives 2.0325961369 at \(3/5\), too large
to certify contraction there. The previous certified exponent
remains \(119/200\). Reproduce from this directory:

```sh
python3 quotient_checks.py
g++ -O3 -march=native -std=c++20 decoder_particles.cpp -o /tmp/quotient-particles
for mode in 15 16; do for seed in 7691 18131; do /tmp/quotient-particles .600 130000 16 "$seed" .0012 8 "$mode" 0 | tail -1; done; done
python3 locked_transfer.py 3/5 --grid 1440 --bins 72 --types 6 --cap-grid 24000 --memory 3 --third 360 --dimer-bins 12 --fourth 120 --pair-locked-smooth
```

The exact checks cover 127,401 finite donor layers (one nongeneric
overweight subfamily, no liftable one), two distinct refinements of
one pair-locked signature with total load \(39073/51200\), and 280
directed native products.
