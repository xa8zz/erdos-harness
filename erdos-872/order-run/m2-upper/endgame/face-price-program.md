# Exact fluid price program for any finite number of stocked types

This is a minimax theorem for the **identity-forgetting count
game**. For the real divisor board its upper half is a Shortener
certificate if the indicated live strikes are available and
every P move respects the advertised count menu. The lower
half assumes P can make every listed available pickup. It
does not assert this for correlated or banned prime tuples.

Fix \(k<\infty\), nonnegative rewards \(w_i\), and a finite
down-closed pickup menu \(\mathcal C\subset\mathbb N^k\).
P takes \(c\) available slots and scores \(w\cdot c\); S can
strike **any one** available slot. Allow a zero P pickup, or
require a nonzero one while some scored pickup is available.
Types without any possible pickup can be omitted. Write
\(\mathcal C_J\) for the menu supported on \(J\). Put
\[
 \begin{split}
 K_\varnothing&=\{()\},\\
 E_{J,j}&=\{p\in[0,w]_J:\ p_{J-j}\in K_{J-j},\
               (w-p)\cdot c\le p_j\quad(c\in\mathcal C_J)\},\\
 K_J&=\operatorname{conv}\!\bigcup_{j\in J}E_{J,j},\qquad
 F_J(x)=\min_{p\in K_J}p\cdot x .
 \end{split}
\]
These are nonempty compact polytopes (they contain \(w\)).
For integer initial stocks \(nx+O(1)\), either starter has
value
\[
                  nF_J(x)+O_{\mathcal C,w,x}(n^{2/3}).
\]
Thus one has a finite recursive price program rather than the
intersection of simultaneous supportwise price constraints.
For real weights the polytopes may have real vertices; all
steps are rational for rational data.

**Upper strategy.** Start pairs with an S turn. A price in
\(E_{J,j}\) chooses one controller \(j\). S strikes \(j\),
then pairs the strike with the next P pickup even if the
strike itself exhausted \(j\). The loss of the linear
potential pays the whole reward. Continue until \(j\) is gone.
Then \(p_{J-j}\in K_{J-j}\); select a component of its convex
decomposition with no greater dot product on the **actual
remaining** stocks and recurse. Likewise select a component
at the initial state. If the controller has zero stock, switch
immediately. Thus the exact upper is \(F_J(y)\) for integer
stock \(y\) with S first, or \(F_J(y)+\max_{c\in\mathcal C}
w\cdot c\) if P gets an unpaired opening move.

**Two face facts.** For every \(p\in K_J\) and \(R\subset J\),
\(p_R\in K_R\). By induction check a component \(E_{J,j}\).
If \(j\notin R\), restrict its child. Otherwise restrict the
inequalities to \(\mathcal C_R\) and use the child's restriction
in \(K_{R-j}\). Take convex combinations. Conversely a price
in \(K_R\) extends to \(K_J\) by giving absent coordinates
their full rewards. It suffices to add one coordinate at a
time. For a component with controller in \(R\), the
restricted pickup belongs to \(\mathcal C_R\) by downward
closure, and its child admits the same extension by induction.
For \(R=\varnothing\) the full-reward vector is feasible.
In particular \(F_J\) agrees with the appropriate value on
each coordinate face and
\(F_J(x)\le F_{J-i}(x_{J-i})+w_ix_i\).

**Why P can match.** Let \(B=\max_{c,i}c_i\). For
\(q\in K_J\), take \(j\) maximizing \(q_j\), and set
\[
    \delta=\left[q_j-
        \max_{c\in\mathcal C_J}(w-q)\cdot c\right]_+ .
\]
If \(\delta>0\), \(q'=q-\delta e_j/(1+B)\) remains
nonnegative since \(0\in\mathcal C_J\). Its child belongs
to \(K_{J-j}\) by restriction, and every pickup residual
rises by at most \(B\delta/(1+B)\). Hence \(q'\in E_{J,j}\).
For every nonnegative inventory \(y\),
\[
   \delta y_j\le(1+B)\bigl(q\cdot y-F_J(y)\bigr).
\]
This argument applies even when \(q\) is a mixture of
different initial controllers.

Smooth the minimum of the vertex prices at temperature \(T\):
\(\phi_T(y)=-T\log\sum_{p\in\mathrm{vert}(K_J)}
\exp(-p\cdot y/T)\). Its gradient \(q\in K_J\) has
\(0\le q\cdot y-F_J(y)\le T\log|\mathrm{vert}(K_J)|\)
by the entropy identity. Its Hessian norm is \(O(1/T)\)
by bounded covariance. While every remaining stock exceeds
\(M>B+1\), all menu moves fit. P takes a maximizer of
\((w-q)\cdot c\); a nonzero maximizer may be used when
there are nonzero legal moves, since \(w-q\ge0\).
For any S strike (or a pass on the active face), Taylor's
inequality and the last display give
\[
     w\cdot c+\phi_T(y-c-e_i)
       \ge\phi_T(y)-O(T/M+1/T).
\]
When some stock is at most \(M\), P may ignore it and
continue on the smaller face: the extension bound loses
only \(O(M)\), and \(\phi_T\) differs from \(F\) by \(O(T)\).
A strike by S on an ignored type is just a pass here.
There are at most \(k\) such losses and \(O(n)\) meaningful
rounds. Choose \(T=n^{1/3}, M=n^{2/3}\), enlarged by a
fixed constant as needed. An initial S strike affects
the bounded-price potential by only \(O(1)\).

[Three-type examples](adaptive-three-prices.md) give strict
counterexamples to using only the older supportwise linear
prices; their exact rates can also be read off this program.
The [four-pool example](adaptive-four-pools.md) gives a
same-cost rank-two counterexample for an ordinary divisor
footprint. `check_face_prices.py` computes the two exact
three-type values. `check_fluid_count_dp.py` independently
compares both starters with the finite upper on 11,767
two-type input states, including zero-reward and empty menus.
