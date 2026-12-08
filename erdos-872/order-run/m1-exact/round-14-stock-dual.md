# Exact recursive minimax for every finite complete one-hit inventory

S deletes one item, P collects an available vector in a finite
downward-closed menu \(C\) containing every unit vector, for linear
reward \(w\cdot c\). This is the complete-stock model of H13.
For coordinates \(I\), write \(C_I\) for the restriction to that
face. Define recursively \(v_\varnothing=0\) and
\[
\begin{split}
 D_J&=\{q\in[0,w_J]:q\cdot y\ge v_J(y)\quad\forall y\ge0\},\\
 A_{I,i}&=\{p\in[0,w_I]:p_{I-i}\in D_{I-i},\
          (w-p)\cdot c\le p_i\quad\forall c\in C_I\},\\
 v_I(x)&=\min_{i\in I}\ \min_{p\in A_{I,i}}p\cdot x .                 \tag{1}
\end{split}
\]
Then \(v_I\) is **exactly** the fluid minimax. In particular it is
concave, positively homogeneous, and polyhedral. Rational \(w\) yields
rational books. These LPs depend on the menu, never on stock size.
An optimal fluid S policy chooses an initial type from (1), hits it
until exhaustion, and chooses the next type from the *actual remaining*
stock. A once-for-all ordering is different and can be strictly worse.

M2 `25335fb`, `endgame/face-price-program.md`, independently records
the same recursive closure with a soft-min proof and \(O(n^{2/3})\)
error. The bounded-deficit primal below is a stronger finite result;
it does not attribute the face recursion exclusively to M1.

**Upper.** Assume the faces are known exactly. Fix \(i,p\) in (1).
While \(i\) is live, strike it. On the next response, P score plus
new \(p\)-reserve does not exceed old \(p\)-reserve because
\((w-p)\cdot c\le p_i\). When \(i\) is gone, use its actual face
strategy. Its finite minimax is at most \(v_{I-i}\) by superadditivity,
hence at most \(p_{I-i}\) times the remaining stock. If \(i\) was
absent from the start, immediately use that face. This proves the
upper for all finite stocks. It also works for genuinely incomplete
physical P menus when S can still delete the requested type, and
any additional S collateral only removes other items for free.

**Converse, including the boundary matching.** Let \(v\) be the
actual fluid value, already concave, homogeneous and Lipschitz by
H13 superadditivity. It is differentiable almost everywhere in the
positive orthant. At any such \(x\), put \(p=\nabla v(x)\). The
supporting-plane inequality and homogeneity give \(0\le p\le w\),
\(p\cdot x=v(x)\), and \(p\cdot y\ge v(y)\) everywhere, including
every face. In particular \(p_{I-i}\in D_{I-i}\) for all \(i\).

Let \(h(p)=\max_{c\in C_I}(w-p)\cdot c\), and play
\(m=\lfloor n^{3/4}\rfloor\) whole rounds from \(\lfloor nx\rfloor\).
Every pickup and every type remains available since all \(x_i>0\).
For every resulting stock \(z\), uniformly in both plays, H13's
square-root block bound and differentiability give
\[
       V(z)=n v(x)+p\cdot(z-nx)+o(m).
\]
Indeed \(\|z-nx\|=O(m)\), the differentiability remainder is
\(o(m/n)\) at scale \(z/n\), and the finite error is \(O(\sqrt n)\).
The starting finite value is \(n v(x)+o(m)\) too. Fixed S plays
a largest \(p_i\); irrespective of P's choices its upper is initial
value plus \(m(h(p)-\max p)+o(m)\). Fixed P plays a vector maximizing
\(h(p)\); irrespective of S it obtains the reverse inequality
with the same expression. The finite Bellman principle therefore
implies \(h(p)=\max_{i\in I}p_i\). For a largest coordinate \(i\)
the very same global supporting price \(p\) lies in \(A_{I,i}\).
Hence (1) cannot overestimate \(v(x)\). Such points are dense;
both sides are Lipschitz (the minimizing books are in the compact
box \([0,w]\)), so they agree everywhere. This closes induction
on \(|I|\), including ties.

**Finite construction.** If the face value is the minimum of
finitely many books \(E\), its dominating prices are
\[
             D=(\operatorname{conv}E+\mathbb R_+^J)\cap[0,w_J].
\]
Separation proves the reverse inclusion: an exterior point has a
separating normal \(y\ge0\), since the set is upward closed, and
then violates the face support at \(y\). Take the vertex lists
of the lifted rational polytopes and repeat. `stock_polytope.py`
implements the same halfspaces by enumerating extreme rays of
each nonnegative normal cone (normalize \(\sum_jy_j=1\)).
Only componentwise maximal pickups are needed in the lifted
inequalities because \(p\le w\).

`check_stock_polytope.py` recovers, without hand-supplying a policy,
the two triangle values \(75/16,39/16\), the ordinary prime
knapsack value \(1225/12\), and the comparable-prime value \(169/4\).
The resulting rational envelopes also upper-bound 10,976 finite
Bellman states. The block bound already gives matching P to
additive square-root error; [the elementary primal](round-14-stock-primal.md)
strengthens this to uniformly bounded loss with a constructive P response.
Complete P availability matters in the
converse; the M3 `1d9fa9c` empty/prepared physical lines, which
have different multi-hit S availability, are not counterexamples.
