# What a local book pays on one shared physical frontier

The exact finite menu from `round-14-stock-dual.md` is not a
license to run multiple S strikes at once. Two useable one-sided
interfaces are the following.

**Reoptimization with arrivals.** Maintain the single vector
of still-live registered items, conservatively prepaying all
weight \(w_i\) on first vaccination. For reached stock \(x\)
take a minimizing exhaustion book on its active coordinates
and the corresponding live type \(i\). Then every permitted
P pickup obeys, without any future hypothesis,
\[
      w\cdot c+u(x-e_i-c)\le u(x).
\]
This follows from that book's one-step cover and the fact that
the whole \(u\) at the next state is at most that linear book.
Use the appropriate face when types have vanished; the finite
dual identifies exactly the same \(u\) there. Nonnegative
extra S collateral costs nothing. One may reoptimize on the
*next* round without waiting for the chosen type to exhaust.
Newly registered \(z\ge0\) costs \(u(x+z)-u(x)\), at most
\(p\cdot z\) for any active *full* supporting price \(p\) at
the prearrival state. A phase-specific face gradient not extended
to cover the new coordinates does not give this inequality.
For a forced foreign action killing actual vector \(s\), charge
the positive part of
\(w\cdot c+u(x-s-c)-u(x)\), never a fictitious second strike.
These inequalities telescope over arbitrary adversarial admissions.
They do not assert a useful small upper on the sum of the actual
admission or forced-turn debits.

**A uniform outside-coupon test.** Suppose a local stock \(A\)
is frozen, on the same true frontier as arbitrary outside stock
\(B\) with the right to an outside-only continuation upper
\(q\cdot x_B\). During each local response, require that the
outside release associated to the actual joint pickup,
\((w_B-q)\cdot c_B\), is at most \(\epsilon\), or its
positive excess above the chosen local book's instantaneous
slack is at most \(\epsilon\). These tests include outside-only
P moves while S strikes a local item. Then hit the active local
types, never claiming simultaneous outside S credit. Every round
obeys the local one-step upper plus the one outside debit;
there are at most \(\sum x_A\) such rounds. On local exhaustion
switch to the guaranteed outside-only continuation. The whole
upper is
\[
        u_A(x_A)+q\cdot x_B+\epsilon\sum_i x_{A,i}.           \tag{1}
\]
The outside amount can be arbitrarily large; what matters here
is its *joint release per local turn*, not its standalone size.
For fixed \(q\) one may instead add every outside pickup's
literal release to every corresponding local LP cover row;
this prices opportunities conditionally, without any universal
\(\epsilon\) or an unverified local/exterior independence.

For the common prime menu's first stage,
\(t=(4,45/16,3),\ w-t=(2,19/16,2)\). Local pickup
\(2e_1\) or \(e_1+e_3\) leaves **no** slack; either
\(e_1+e_2\) or \(e_2+e_3\) leaves \(13/16\), \(2e_2\)
leaves \(13/8\), and the empty pickup leaves \(4\).
Subsequent actual low books have their own cover rows. Thus
against a named frozen portfolio charging \(85n/2+q\cdot x_B\)
on \((4n,4n,5n)\), (1) is strictly better if the excess test
on *all* local phases gives \(\epsilon<1/52\).
The test is a sufficient condition, not a proof that the weighted
global divisor portfolio passes it or that unmarked simultaneous
upper-shell receipts are free.

**A literal obstruction to free exterior rows.** On the physical
two-anchor board, the matching P starts its chosen copy with
\(3n/2+O(1)\) rich \((1,0,1)\) pickups. Each such carrier
newly P-downs the six different exterior targets
\[
                    D_j t p_1p_3,\qquad t\mid M_j .
\]
They are all \(\asymp N\), hence in \(T_N\), and none is a
marked single-private-prime target in either copy. Such a
target could not have been down earlier while a current
private prime divisor was live. Nor could it have been up:
the actual rich carrier is still attainable. Distinct pairs
give disjoint sets of six. Thus P can earn the matched marked
score and at least \(9n-O(1)\) *actual additional unit tags*
on these moves, against every S reply in the chosen copy.
For an outside book with \(1-q_B\ge\eta\) on those targets,
the tight mixed-pickup rows alone have total fresh exterior
release at least \(9\eta n-O(1)\). If \(\eta>1/36\) this
exceeds the whole \(n/4\) frozen local saving before any
independently proved exterior collateral credit. This
falsifies an uncoupled transfer of the local saving; it is
not a no-improvement theorem for a genuine shared-state S policy.
