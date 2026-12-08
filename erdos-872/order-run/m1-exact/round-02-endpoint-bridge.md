# An exponent-equivalent divisor game with an exact downset/upset normal form

**True bilateral bridge, both starters.** Give unit weight to
\(T_n=(n/\log^2 n,n]\cap\mathbb Z\). Start with an empty downset
\(D\) and an empty upset \(U\) in \(X_n=\{2,\ldots,n\}\).
Prolonger takes a currently maximal live integer and puts it and all
its live divisors into \(D\). Shortener takes a currently minimal live
integer and puts it and all its live multiples into \(U\). Payoff is
\(|D\cap T_n|\). If \(E_i(n)\) is this alternating game's minimax value
for starter \(i\), then
\[
  L_i(n)\ \le\ (2+o(1))E_i(n),\qquad
  E_i(n)\ \le\ (\log n)^{o(1)}L_i(n).                  \tag{1}
\]
In particular the liminf and limsup logarithmic exponents for each
starter are **exactly** those of this monotone game, without assuming
a limit or equality between starters. This is a true game of the same
exponent, not a toy. It does not give the value of that exponent.

## A finite poset theorem

On any finite poset, first keep *all* the original comparable-deletion
moves. Colour each strict divisor of a played vertex down, and each
strict multiple up; assign equality to down on P's turns and up on S's.
Equivalently on a P move \(x\), set
\((D,U)\leftarrow(D\cup\downarrow x,U\cup\uparrow^{\,\circ}x)\);
on an S move \(y\), set
\((D,U)\leftarrow(D\cup\downarrow^{\,\circ}y,U\cup\uparrow y)\).
Here the arrows are poset ideals and strict arrows omit equality.
Disjointness is preserved since the move is live, \(D\) is a downset
and \(U\) is an upset. Legal moves are exactly the complement of
\(D\cup U\), exactly as in the original game. Use any nonnegative
vertex weights and the terminal payoff \(w(D)\).

For the same mover, \(D_1\supseteq D_0,\ U_1\subseteq U_0\) implies
\(V_1\ge V_0\) (complete score including the bank). Couple the real
state 1 to virtual state 0. On P's turn simulate his chosen virtual
move if available in the real state. If unavailable it is already in
\(D_1\), since it is not in \(U_0\). Its whole ideal is therefore
already in \(D_1\). P can take any maximal live real vertex instead:
its strict upper elements are already in \(U_1\) (none can lie in
\(D_1\)). On S's turn simulate her chosen real move in state 0 if
available. Otherwise it lies in \(U_0\), so its whole upset is there;
take any minimal live virtual vertex, whose strict lower elements are
already in \(D_0\). Equal moves and the two substitutes preserve both
inclusions. This proves the claim by induction on the total number of
unassigned vertices. If state 0 ends first, \(D_1\) already contains
its score; if state 1 ends first, the eventual \(D_0\) is contained
in the complement of \(U_0\), hence in the terminal \(D_1\).

Now extend any P choice \(x\) to any currently maximal \(z\ge x\):
the post-move downset grows and the post-move upset shrinks. Dually,
replace any S choice \(y\) by any current minimum \(a\le y\).
Thus restricting both to these endpoints preserves the exact minimax.
On the restricted moves the opposing colour never grows, so the
rules reduce precisely to P claiming a downset and S claiming an
upset. Equivalently allow P to claim just \(\downarrow x\), or S just
\(\uparrow y\), for arbitrary live \(x,y\): the extra options are
dominated by endpoints in this one-sided-claim formulation too
(the same inclusion coupling applies).

**Nonnegative initiative.** P can always make a maximal move while
leaving \(U\) unchanged and enlarging \(D\). Comparing the resulting
S-to-move state with the prior S-to-move state proves \(V_P\ge V_S\)
at every position. For disjoint unions, payoffs and legal moves are
disjunctive sums, so this weighted game really satisfies the
nonnegative-incentive hypothesis of [Milnor/Hanner](https://projecteuclid.org/journals/pacific-journal-of-mathematics/volume-9/issue-1/Mean-play-of-sums-of-positional-games/pjm/1103039454.pdf).
This does not assert independent components before shared divisors
are resolved. The unrestricted *length* game itself need not prefer
endpoints or have nonnegative initiative.

## Why the change of payoff costs no log power

Set \(K=(\log n)^2\). On **any terminal play** of the original unrestricted
game let \(A\) be the set of moves, \(\ell=|A|\) and \(v=|D\cap T_n|\).
Every P move in \(T_n\) belongs to \(D\) by equality. There are at most
\(n/K\) lower moves and turn alternation gives
\(\ell\le2v+2n/K+1\). Every prime in \((n/2,n]\) is an isolated,
mandatory play, so \(\ell\gg n/\log n\). Uniformly this yields
\(\ell\le(2+o(1))v\).

Conversely each vertex of \(D\cap T_n\) divides a member \(x\in A\)
with cofactor at most \(K\). Write \(d_K(x)=\#\{d\mid x:d\le K\}\).
For each **fixed** integral \(r\ge1\),
\[
 \frac1n\sum_{x\le n} d_K(x)^r
 \le \prod_{p\le K}\left(1+\sum_{j\ge1}
                  \frac{(j+1)^r-j^r}{p^j}\right)
 \ll_r (\log(2K))^{2^r-1}.                               \tag{2}
\]
Indeed \(d_K(x)\le\prod_{p\le K}(1+v_p(x))\); expand the \(r\)-th
power of the latter by the displayed nonnegative prime-power
increments, and bound divisibility frequency by \(1/d\). Each local
factor is \(1+(2^r-1)/p+O_r(p^{-2})\), so Mertens gives the last
estimate. Hölder now gives
\[
 \frac v\ell\le\frac{1}{\ell}\sum_{x\in A} d_K(x)
  \ll_r (n/\ell)^{1/r}(\log(2K))^{(2^r-1)/r}
  \le (\log n)^{1/r+o_r(1)} .
\]
Choose \(r\) fixed after the desired accuracy and **before** \(n\to\infty\).
This proves \(v/\ell\le(\log n)^{o(1)}\), uniformly over both players'
policies. The two games before the endpoint restriction have the same
histories. Monotonicity of minimax under pathwise payoff comparisons
gives (1), and the poset theorem provides the endpoint restriction.

**Scope.** (1) does not promise a constant-factor comparison, nor does
it show that endpoint choices are optimal for *length*. A useful
corollary is that the endpoint game can be used for **both** upper
and lower exponent witnesses. In particular an exact upper policy can
interdict future carriers through current minimal composite divisors;
an exact lower policy never needs a non-maximal move for this payoff.
For an arbitrary specified tag \(t\), the same score with unit weight
on \(t\) counts it when a strict multiple is played by either actor or
P plays \(t\) itself; tags need not be maximal.

`endpoint_bridge.py` independently compares unrestricted and endpoint
backward induction for both movers, various nonnegative weights, all
reachable live subpositions of small actual boards, and random posets.
It also replays complete A3 histories and checks both elementary
pathwise inequalities. The analytic transfer in (2) is not a fitted
slope or a Lean claim.
