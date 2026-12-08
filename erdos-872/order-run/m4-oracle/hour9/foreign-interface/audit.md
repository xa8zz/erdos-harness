# M3 `3c51c19`: PASS on the conditional interfaces

This includes the post-band energy estimate in `b6be094`. Neither
result closes the true comparison with the full ideal clone crossing.

**Energy and its scope.** In the \(4,15,37\) ternary template, replace
the integer multiplicity optimization by the fractional knapsack of
successive \(\log((n+1)/n)\) copy increments. They decrease for one
atom, so an ordered greedy solution is feasible; at most one partial
increment is lost on rounding. The reciprocal bound therefore lies
between its dual breakpoint maximum and twice that maximum. At the
dominant \(\lambda=\log(2)/37\), linear typical counts put the budget
strictly between one and two copies of the heavy atoms with the light
and middle counts fixed to 13 and 4. Rounding repairs use actual
admissible increments. `dual.py` independently uses rational powers
of enclosed roots: leading \(>45.49087749\), 340 competitors
\(<44.54679705\), worst of all 37 residues \(<1.019199728\).
Using \(t+3\) just permutes the residues and multiplies the leading
dual by \(e^{-3\lambda}\).

Forcing the large foreign atoms cancels their dual budget. In the
low-mean branch the tilted marked inclusion probabilities pay relative
entropy at most the linear interpolation with the all-marked event.
The log-surplus is linear; bounded foreign atom sizes and total
cost \(O(r)\), not a bound on foreign arity, control variance. The
all-marked edge case needs at least one foreign atom, supplied by a
forced one or by total optional odds \(\gg r\). In the high-mean branch
the unchanged law clears the time threshold. For intrinsic \(3<v<4\),
every atom before that exit exceeds \(v\), so one optional atom \(>3\)
pays even \(\log(1.0192)+\lambda\). If the optional remainder is tiny,
stripping each duplicated forced filler by doubling a cheapest
allocated marked axis causes no loss at sufficiently large \(|S|\).
For a macroscopically large smallest filler only bounded \(|S|\)
are omitted; each size-\(k\) offer is \(O((k/r)^k)\), so their
**aggregate** log charge is \(O_\Delta(1)\). For a smaller forced
filler the disjoint family dropping one such atom is itself future
and repays the exponential small-cardinality correction because
\(.01\lambda<.0007\). The \(v\uparrow4\) correction is on the
unperturbed lattice only. A fixed additive log error is not a
numerically small bound and is not yet a ratio of signed stakes.

**Raw fiber.** If \(D(t)=d(e^t-1)\) and \(W(t)=\omega(e^t-1)\)
with causal zero extension for \(W\), the existing renewal identity
gives \(-D'=D*dW\) away from the origin. The jump of \(W\) is
included in its variation measure. The Buchstab derivative formula
and factorial oscillation decay give \(\int e^s|dW(s)|<\infty\).
Since \(D(t)\ll e^{-t}\), the physical residual CDF
\(D(-\log u)\) has bounded density. For a fixed \(E\) of smallest
atom \(a\), integrate one distinguished extra large atom to set
the exit sum, or a fresh partial canonical head at remaining budget
\(\ge a\). The remaining ordered simplex sum is at most \(1/a\).
These two cases give \(O(a^{-2})\,dv\); a finite public stopping
prefix gives the stated coarser density. Tilt telescopes to
\(v^{-c}\). A raw law is being integrated, not an already realized
inventory of unbanned actual terminal tags.

**Fresh nominal gross.** The old signed block theorem gives a common
lower factor for every child tag satisfying its debt cap. Nominal
capacity uses upper bin ends and the child is chosen by its entire
bin profile; within-bin label swaps therefore preserve its program.
Once all children have gross \(K_Nx_H/(\log x_H)^c\), the strict
supercritical block sum gives more than the desired parent gross.
Thin every outgoing *positive credit and all its inherited ban prices*
by the same parent factor. The relative debt cap is unchanged; a
negative realization presents no problem since the actual payoff is
nonnegative. Frontier errors remain additive. The minimum-prime and
seed census carry over. This is a library for a fixed old **already
supercritical** block. Different bins can have different child
families and actual prohibitions. Extending it to a new profitable
gate, including common buffered high/low endpoints and uniform
signed service, is still a separate theorem.
