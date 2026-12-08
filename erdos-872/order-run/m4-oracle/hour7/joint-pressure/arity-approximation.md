# The full ideal pressure is approximated from below by finite head ranks

For \(0\le c<1\), before or after the compulsory halves,
\[
               P^\star_\infty(c)=\sup_{R<\infty}P^\star_{\le R}(c).
\]
The inequality \(\ge\) is immediate. The reverse does **not** follow
from monotone convergence at fixed depth followed by a depth infimum.
Here is a cut argument without uniform energy over all arities.

Normalize the full tilted root measure to probability \(\mu\), with
mass before normalization \(M(c)\). Use the ideal equilibrium \(Q\)
from `../../hour6/joint-pressure/unrestricted.md`. For normalized
raw measure let \(p=\log P^\star_\infty(c)-\log M(c)\). Write
\(D_m=D(Q_{1:m}\Vert\mu^m)\), \(F_m\) for the full ideal
nonnegative log loss on those heads. The variational equality yields
\[
    D_m+\mathbb E_Q F_m\ \le\ -mp,\qquad \mathbb E_Q r_0<\infty.
\]
Including instead every full-prefix half adds exactly \(m\log2\)
to this whole discussion.

Fix \(0<e<1/3\) and small \(\delta>0\). By integrability/stationarity,
\(r_{-n}=o(n)\) almost surely (first Borel–Cantelli). Choose finite
\(H\) so that with probability at least \(1-\delta\) an \(m\)-word
has both its first two ranks at most \(H\) and
\[
                r_{m-j}\le H+e j\quad(0\le j<m).
\]
This choice works uniformly over \(m\ge2\): use stationarity at
the two ends and a union bound, not independence.

Concatenating arbitrary words obeying these endpoint conditions
costs at most \(C_H<\infty\) per cut, **independent of \(m\) and of
any separate global rank cap**. Indeed the three-head estimate in
the preceding paper charges coupons of parent \(j<i\) reaching a
cut \(i\) by \(C2^{r_j+r_{j+1}+r_{j+2}}2^{-(i-j)}\). For every
prior block its own right end is no farther than the current cut,
and the first two ranks of the appended block are bounded. Thus the
three-head exponent is at most \(3H+3e(i-j)+O(1)\). Sum the
geometric series. This bounds the actual extra loss on appending
the whole next word: masks contained on the left and masks with
full left prefix followed by a right selection keep their old
cost, since prefix counts cannot repeat. No cutoff on the right
word's future shape was used.

Only now fix \(m\gg C_H/\delta\), then choose a rank cap \(R\)
so that clipping *this fixed finite block* to ranks \(\le R\)
leaves the good event \(G\) with probability \(b\ge1-2\delta\).
Set \(q=Q_{1:m}(\cdot\mid G)\). The binary entropy chain rule and
nonnegative costs imply
\[
 b[D(q\Vert\mu^m)+\mathbb E_q F_m]
  \le D_m+\mathbb E_Q F_m+\log 2 .
\]
Use independent \(q\)-blocks as a finite-volume trial on the
rank-capped model. Their relative entropy adds, and their total
energy is at most the sum of their internal energies plus one
\(C_H\) per cut. In the limit of whole blocks, relative to the
same **full** \(\mu\) reference, the capped log pressure is at least
\[
               p/b-\log(2)/(bm)-C_H/m .
\]
This lower bound applies to the actual capped limit, since its
submultiplicative sequence has the same rate on lengths divisible
by \(m\). Send \(\delta\) down to zero. The prefactor \(M(c)\)
then restores the original unnormalized pressure on both sides.

Thus any strict full all-rank gain has a profitable finite-arity
subalphabet. This conclusion alone does **not** supply the two
signed and angular drifts in M3's playable finite-rank theorem
`13fa7b6`, nor a true-game upper or lower at the ideal crossing.
