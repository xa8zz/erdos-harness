# Comparing the two renewal clocks without equating two different games

Write \(\gamma=1-\alpha\) for gain over \(n/\log n\). Both existing
pressures can be put in the SAME Laplace variable \(e^{-\gamma s}\):

* In A2's root blocks \(s_j=-\log u_j\), \(u_j\) the quotient log-size
  fraction. Thus \(u_j^{-c}=e^{s_j}e^{-\gamma s_j}\) when
  \(c=1-\gamma\). In its \(d\)-block transfer, multiply the original
  root law by \(2^{-d}e^{\sum s_j}\prod_j H_j\), where \(H_j\) are
  precisely the documented, possibly path-dependent coupons.
  Its Laplace mass is now *exactly* \(2^{-d}Z_d(1-\gamma)\); mass
  \(<1\) at some depth certifies an **upper** game bound.
* In the proposed M3 debt kernel, put
  \(g(t)=\log((1+t)/(t v(t)))\). Its measure before discount is
  \(v(t)\,dt/t\), pushed forward by \(g\). Its Laplace mass is
  \(\int t^{\gamma-1}v(t)^{1+\gamma}(1+t)^{-\gamma}dt\);
  excess over 1 on an admissible range is used in a **lower** bound.
  The effective clock is \(s+\log z\) for \(s=\log\log p\); this
  preserves a per-\(H\) exponent when the endpoint difference of
  \(\log z\) is \(o(H)\). Extending admissible \(t\) or abandoning this
  control is not free. This comparison does not audit M3's bridge.

This alignment is algebraic, not equality of kernels. A2 retains only
aggregate terminal-tag coupons while drafting its roots; M3 pays for
all hostile projections before drafting its chosen suffixes and
credits only surviving target plays. Neither knows the full incidence
of a later interdicting move with the *other* side's future carriers.
One kernel integrates over typical quotient **mass**, the other over
protected prime **target paths**. For common duals they would have to
bound the same conditional continuation game, not just use the same time
variable.

## What is the ideal half-draft ceiling?

If all steps retain \(1/2\) at actual consecutive prime gaps
\(\ge\log B\), the renewal gain solves
\(\gamma B^\gamma=1/2\). Indeed configurations of \(r\) spacings in an
interval of length \(H\) have volume
\((H-(r-1)\log B)_+^r/r!\); at density \(\rho=r/H\) the gain is the
supremum of \(\rho[1+\log((1-\rho\log B)/(2\rho))]\). This yields
the same root, at \(\rho=\gamma/(1+\gamma\log B)\).
At \(B=4\) it is **.3205928723** (ideal exponent **.6794071277**).
The opening-game upper bound \(c=.551\) alone forces
\(\lambda\le .449 B^{.449}\) for any correct constant-retention
lower mechanism allowing *all* eligible paths, since otherwise its
gain would exceed .449. This is a consistency condition, not a proven
local survival function.

Replacing \(v\) by \(1/2\) in the *effective-coordinate* integral is
different unless the admissible paths are kept straight. With \(0<t<T\)
and \(q=T/(1+T)\) the ideal mass is exactly
\[
       2^{-1-\gamma}\sum_{j\ge0}\frac{q^{\gamma+j}}{\gamma+j}.
\]
The roots at \(T=.25,.5,8/11,1,2\) are respectively
.277114, .313461, .337725, .361488, .425276. With \(T=\infty\)
the integral diverges logarithmically for **every** \(\gamma\).
In particular .638512 (= 1 minus the root at \(T=1\)) is **not** an
estimate of the true exponent just by setting \(v=1/2\). If both a
direct \(B=4\) constraint and an effective-coordinate cap are imposed,
both have to be enforced; a state-independent \(T\) can over-admit paths.

**Final peer version.** M3 `011b014` uses \(G=2/T>2\), \(T\uparrow1\),
not a fixed \(B=4\); its normalized debt is bounded on each compact
admissible interval. Its final \(v=1/2-t/(4\log2)\) has root .308482,
giving in particular the reported \(9/13\) lower length exponent.
The [nested partition theorem](round-01-packing-ceiling.md) shows why
no better **uniform** inverse-size constant in that same recurrence is
available even with unequal splitting or nonbinary partitions.

## A real common transfer on a specified game; a missing theorem on integers

A finite interface type \(z\) specifies one alternating local game
including the local starter. Its completed history \(h\) returns a
finite multiset of *child ports* \((s_e,z_e)\), each with positive
clock advance. Define the operator
\[
 (\mathcal T_\gamma w)_z =
       \operatorname{val}_{B_z}\left(\sum_{e\in h}
                            e^{-\gamma s_e} w_{z_e}\right).       \tag{6}
\]
Here both players optimize the **same local terminal-weight game**;
this is not an independently invented primal mass times a dual
discount. The operator is monotone, positively homogeneous and
continuous for finite game trees. A recursively specified branching
game that resolves all child ports independently with their prescribed
starters has exact depth-\(d\) discounted value
\(\mathcal T_\gamma^d{\bf1}\). This follows by backward induction;
free interleaving or a move hitting two ports would be a different game.

For any \(w>0\) the smallest and largest ratios
\((\mathcal T_\gamma w)_z/w_z\) bracket its asymptotic multiplicative
growth by iterating the two vector inequalities. If \(\mathcal T\)
maps the nonzero closed positive cone to its interior, normalizing
\(\mathcal T w\) on the simplex and applying Brouwer provides a positive
eigenvector. Then
\[
 r(\mathcal T_\gamma)=
 \sup_{w>0}\min_z\frac{(\mathcal T_\gamma w)_z}{w_z}
 =\inf_{w>0}\max_z\frac{(\mathcal T_\gamma w)_z}{w_z}.
\]
This is an actual common Collatz--Wielandt lower/upper certificate;
mass one is the equilibrium renewal equation. Numerical illustration
in `toy_transfer.py`: two types use different small divisor boards,
each played vertex produces a port of clock \(\log x\) and parity type
\(x\bmod2\). The common root is .491152286129, with both row ratios
within \(4.1\times10^{-13}\) of 1. **Toy only.** No claim this root
or these types apply to the integers.

For the arithmetic game the missing statement is **block sewing**:
identify port/interface information and prove that, for strategies
distinguished by the two inequalities of (6), cross-band moves,
interleavings, and carrier preemptions distort the terminal mass by
at most \(e^{o(H)}\) over the *whole* play. The
[true residuals](round-01-moment-wall.md) rule this out uniformly
if the assertion requires relative control at every state and
interface data are just pooled log profiles plus bounded-order prime
marginals. A restricted optimal-trajectory proof or interfaces
retaining the identities of high-order shared divisors remain possible. Neither a stationary
integer-game transfer nor an exact numerical \(\alpha^*\) is claimed.
