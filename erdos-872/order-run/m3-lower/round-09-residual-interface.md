# Residual density and a pointwise child inventory

These are interfaces for the unresolved Hamming strictness problem,
not a proof of that strict inequality. They separate raw completion
mass from the per-prefix future energy in `b6be094`.

## The unrestricted canonical residual has bounded density

Under the unweighted canonical root law
\(\rho(dh)=\prod da_i/a_i\) on ordered first-crossing heads,
the residual \(U=1-\sum a_i\) has a bounded density on \((0,1/2)\).
In particular this is stronger than just \(\Pr(U\le u)\ll u\)
for purposes of conditioning on a physical remaining scale.

Use the root law in `a2-upper/round-01-exponent.md`: its mass is
one, \(\Pr(U\le u)=d(1/u-1)\), and \(d(v)\ll1/(1+v)\). Put
\(D(t)=d(e^t-1)\), \(W(t)=\omega(e^t-1)\), zeroing Buchstab's
\(\omega\) before 1. The cited Laplace identity is
\(D+D*W=1\) on \(t\ge0\). The weighted variation
\(\int_{[0,\infty)}e^s |dW(s)|\) is finite: there is one jump
at \(\log2\); on the smooth branches substitute \(z=e^s-1\)
and use \(\omega'(z)=[\omega(z-1)-\omega(z)]/z\) above 2
and the factorial decay of its unit-interval oscillations.
Differentiating the convolution in distributions now gives
\(-D'=D*dW\) on positive times. Its absolute value is
\(\ll e^{-t}\int e^s|dW(s)|\); thus \(D\) is locally absolutely
continuous and the transformed CDF has density
\(-D'(-\log u)/u=O(1)\). No assumption of a bounded derivative
at the original Buchstab jump is needed.

## Condition on the exact labels of one Hamming target

Fix ordered, distinct marked atom logs \(E\) in an actual
unit-capacity normalized profile, of least size \(a>0\). Consider
the **unweighted** integral over all additional atoms in the
prefix through the canonical head containing the last marked
atom. Its outgoing residual \(v\) has density \(O(a^{-2})\),
uniformly even as \(v\downarrow0\), provided an additional atom
is integrated or a smaller tail crosses. An empty foreign list
gives instead its obvious single deterministic residual; it is
not feasible in the sub-half gate where the head must cross.

Indeed first integrate the other atoms of size \(\ge a\).
Their ordered simplex mass, with the budget constraint discarded,
is at most
\(\sum_{m\ge0}(\int_a^1 dz/z)^m/m!=1/a\).
There is no multiplicity of head decompositions: sorted labels
and first crossings uniquely determine the boundaries. The
product of the local root measures is the absolute-coordinate
product \(\prod dz/z\), by the triangular change of scale.
If the last marked atom closes its head, integrate one of the
additional large atoms against the sum constraint for the
outgoing \(v\); this costs at most \(1/a\), leaving the same
ordered exponential sum for all the others (equivalently,
distinguish a variable and use \(m/m!\)). If the head does not
yet close, its budget \(w\) after the last marked atom satisfies
\(w\ge a\). The smaller remaining part through the first
crossing is a constrained subset of one canonical head at
budget \(w\); dropping order restrictions against the preceding
atom only enlarges its mass. Its residual density in \(v\)
is \(\ll1/w\le1/a\) by the first section. This proves the claim.

If continued until the first complete residual below a fixed
\(v_0<a\), each additional normalized root has raw probability
mass one and residual density \(\ll1/w\) at entering budget
\(w\ge v_0\). Complete budgets at least halve, so there are at
most \(O(1+\log(1/v_0))\) such further opportunities. This gives,
for the final crossing, a density
\(O(a^{-2}(1+\log(1/v_0))/v_0)\,dv\). One may sharpen this
bound, but its logarithm is only \(O(\log(1/a)+\log(1/v_0))\).
Reinstating the tilted raw law on a complete prefix multiplies
by \(v^{-c}\), by telescoping the residual ratios. For the
ternary gate \(a\asymp1/r\); choosing \(C=56r+\Delta\)
with fixed \(\Delta>8\) ensures every outgoing residual after
the last E atom is \(<a\le 1/2-t/C\), so a majority filler
with the *same* outgoing residual is possible. A very tiny
residual can cross just before the last almost-equal light;
the desired exact 242-atom head needs the usual perturbation
clearance.

An independent useful crude check is \(Z_{m+1}\gg Z_m\)
for the unrestricted unhalved word partitions at fixed \(c\):
prepend a single prime with residual in \([.01,.02]\). Its
new exterior supports use only later atoms of total \(\le.02\).
On a \(k\)-subset assign copies \(1+\lfloor1/(2kx)\rfloor\);
the total extra log bill is bounded by a convergent
\(\sum_k(2k)^k(.02)^k/k!\), uniformly in future ranks.
The prime interval has fixed positive measure. This does not
by itself supply a uniform narrow *endpoint-slab* partition
ratio.

## Pointwise normalization when a whole fixed block is supercritical

For the previously audited **fixed supercritical block** one
can arrange the gross child value at every nominal capacity
\(x\) to be exactly \(K_N x/(\log x)^c\), with a common
sublogarithmic/exponent-arbitrarily-small seed loss. This statement
retains a per-terminal inherited price book. It is not the
assertion that *an arbitrary pre-existing signed terminal
inventory* was already homogeneous.

Fix the block menu, cutoffs, debt cap and outer game size \(N\).
Use the original bins of ratio \(1+\eta\), with
\(\eta=(\log N)^{-K}\) and a fixed sufficiently large \(K\).
Choose a base floor \(Y\) growing
faster than any power of \(\log N\), e.g.
\(Y=\exp[(\log N)^\theta]\) for arbitrarily small fixed \(\theta>0\).
Alternatively \(\log Y=\exp\sqrt{\log\log N}\) gives sub-log-power
seed loss and still dominates the bin and frontier census.
At every selected suffix \(\alpha\) use the global nominal
budget \(x=N/\prod_{p\in\alpha}p_{\mathrm{bin,upper}}\).
For an entered \(x\) above a fixed suitable power of
\(Y\), generate high tuples from the compact menu by their
nominal bins. Give the entire high-bin fiber the *same* child
capacity \(x_H=x/\prod_{p\in H}p_{\rm bin,upper}\), not a
different lower program after each swap of a label. All actual
completions fit; a terminal base shell such as \([.6x_H,.95x_H]\)
leaves room for the accumulated \((1+\eta)^{O(\log\log N)}\)
factor relative to the top half shell. Use whole bin cubes,
discarding the tiny end-bin ambiguities. The residual log of
the nominal and physical capacities differs by
\(O(\eta\log\log N)\) across the whole construction. The actual
terminal suffix's log sum differs from its nominal log capacity
by \(O(1+\eta\log\log N)\), including the base shell. This
is \(o(1)\) in normalized root coordinates uniformly from
\(\log x\gg\log Y\). Keep actual tag log sums in the debt
denominators. The old mixed/packet guards still use their
full nested physical widths, not the terminal product.

At the base, a full-bin family of primes in the contracted
upper shell has size \(\gg x/\log x\). The ordinary weighted
singleton half gives per-prime uniform credit up to \(1/2\);
one raw endpoint error per local start is unchanged. Thin these
credits and their single-atom ban prices by the same factor
to reach exactly \(K_Nx/(\log x)^c\) at every admissible base
capacity. Taking \(K_N\asymp(\log(Y^{O(1)}))^{-(1-c)}\) suffices.
Stop at the base threshold with bounded overshoot on log scale;
take its fixed power of \(Y\) large enough that compact high
atom minima and overshoots each give numbers at least \(Y^2\).
All local primes in a used layer remain far above \(\log^A N\).

Induct on decreasing nominal residuals. If the children have
this normalized positive gross and the uniform tagwise debt
cap, then the block's prospective gross over one full high-bin
assignment is its bin-stable credited factor times exactly
\(K_N x_H/(\log x_H)^c\). All incoming real prohibitions are
still paid by the per-terminal coefficients in the signed game;
do not add them to this positive function or assert independence
of their incidence. The near-escrow inventory and the expanded
bin exchanges are valid on the nominal child family: replacing
a label never changes either its high-bin tuple or which child
program is being invoked. Once the tags are summed, absolute
prime multiple counting gives \(\prod da_i/a_i\) from the
reciprocal labels \(x_H/x\); the remaining capacity contributes
\(u^{-c}\). The old Mertens lower sums therefore give more than
\(K_Nx/(\log x)^c\) by the same strict supercritical volume,
uniformly throughout the inductive range. Multiplying the new
per-tag positive credits **and all their inherited upper prices**
by a common scalar \(\le1\) keeps \(E/(WA)\) unchanged and
sets the desired exact gross. Such a rescaling is valid for a
lower guarantee even if a given signed realization is negative:
one may take its nonnegative part. The existing raw prehit
error remains additive. Across the tree errors are still
\(o(N/\log N)\) by the minimum-prime floor and the census of
distinct canonical suffixes. Finally \(\theta\) may be taken
small compared with any strict exponent margin.

This normalization explains a possible **conditional** row
comparison. If a new gate can end at its marked or foreign
residual \(v\) with the same paid low interface, its already
constructed child contributes a common scalar at \(v\), so
integration uses \(v^{-c}dv\) rather than a guessed ratio of
unrelated old label inventories. This is one freshly constructed
library of gross coefficients, not a claim about an arbitrary
adaptively multiplied or previously thinned child. At a permitted
entry its true guarantee subtracts actual inherited bans and
frontier errors from the certified gross. A variable terminal head count
is kinematically possible when all profiles use the same scale
separation: end on the first complete residual below a public
\(\tau\) cutoff **and require every pre-end atom above the
buffered high threshold and the child below the low one**. The
first crossing alone need not give that separation. No subsequent
high-only process is opened there.
The signed halves are per actual head and the positive haircut
can use the maximum count for the finite macro. A new *profitable
closed menu* with this gate, uniform end caps and a common
admissible trailing family is still required before substituting
this argument for the full Hamming strictness proof.
