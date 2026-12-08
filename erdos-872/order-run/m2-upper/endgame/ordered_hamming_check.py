from functools import cache
from math import comb, prod
from fractions import Fraction


@cache
def balanced(total, n):
    a, b = divmod(total, n)
    return a ** (n-b) * (a+1) ** b


def capacity():
    light, middle, heavy = 22, 66, 154
    C = 13552
    options = []
    for h in range(heavy, (C-4*light-15*middle)//37+1):
        for m in range(middle, (C-4*light-37*h)//15+1):
            l = (C-15*m-37*h)//4
            p = balanced(l,light)*balanced(m,middle)*balanced(h,heavy)
            options.append((p,l,m,h))
    best = max(row[0] for row in options)
    maximizers = [row[1:] for row in options if row[0]==best]
    assert maximizers == [(289,264,228)]
    Q = comb(242,22)*comb(220,66)
    assert Q > 30*best
    print("exact integer capacity:", len(options), "candidates")
    print("B =", best)
    print("Q =", Q)
    print("Q > 30 B:", Q > 30*best)
    possible = [(242-m-h,m,h) for h in range(243) for m in [528-3*h]
                if 0<=m and 0<=242-m-h]
    assert len(possible)==34 and (22,66,154) in possible
    for l,m,h in possible:
        assert 4*l+15*m+37*h==6776
    print("same-cost compositions (marked and competing):", len(possible))
    # The physical colored prime selector coefficient varies by a factor
    # at most this, and the slot-size spread is no more than two.
    b=Fraction(1,10000)
    bound=2*Fraction(1,2)/(Fraction(1,2)-b)
    assert bound<3 and Q > bound*best
    print("strict upper stake-spread limit:", bound)
    print("strict burst coefficient (in units of w_min):",
          Fraction(Q-3*best,best+1))


def finite_surrogate(m, p_starts, allow_filler=True):
    # Only a finite game diagnostic; the physical proof uses the ternary
    # product family above, not these arbitrary three-colored incidences.
    colors = tuple(sum(1 << (c*m+i) for i in range(m)) for c in range(3))
    stars = tuple(sum(1 << (c*m+i) for c in range(3)) for i in range(m))

    @cache
    def V(live, blocked, p):
        if not live:
            return 0
        if p:
            moves = set()
            for c in colors:
                x=live&c
                a=[1<<i for i in range(3*m) if x>>i&1]
                for i,y in enumerate(a):
                    moves.add(y)
                    for z in a[i+1:]:
                        moves.add(y|z)
            for i,s in enumerate(stars):
                if not (blocked>>i&1) and live&s==s:
                    moves.add(s)
            return max(a.bit_count()+V(live^a,blocked,False) for a in moves)
        moves = [V(live^(1<<i),blocked,True)
                 for i in range(3*m) if live>>i&1]
        if allow_filler:
            moves += [V(live,blocked|(1<<i),True) for i,s in enumerate(stars)
                      if not (blocked>>i&1) and live&s==s]
        return min(moves)

    return V((1<<(3*m))-1,0,p_starts)

@cache
def persistent_blocker_value(a, blocked, p):
    if not sum(a):
        return 0
    moves=[]
    for i,x in enumerate(a):
        for n in range(1,min(2 if p else 1,x)+1):
            c=list(a)
            c[i]-=n
            moves.append((n if p else 0)+persistent_blocker_value(tuple(sorted(c)),blocked,not p))
    if p and prod(a)>blocked:
        moves.append(3+persistent_blocker_value(tuple(x-1 for x in a),blocked,False))
    if not p:
        # One arbitrary off-target move blocks a future triple. Pessimistically
        # retain that charge even if the triple later loses a constituent slot.
        moves.append(persistent_blocker_value(a,blocked+1,True))
    return (max if p else min)(moves)


if __name__ == "__main__":
    capacity()
    for m in range(1,5):
        value = [finite_surrogate(m,s) for s in (False,True)]
        print("disjoint-star surrogate n=",3*m,"S/P starters:",value,"baseline",2*m)
    value=[persistent_blocker_value((6,6,6),0,s) for s in (False,True)]
    assert value==[13,13]
    print("product surrogate n=18, persistent blockers, S/P starters:",value,"baseline 12")
