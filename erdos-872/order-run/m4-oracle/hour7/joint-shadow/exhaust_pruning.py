from fractions import Fraction as F
from itertools import combinations, product


ALL = (1 << 5) - 1
universes = [
    (0b00011, 0b00101, 0b10101, 0b11010),
    (0b00110, 0b01100, 0b01100, 0b11001),
    (0b00001, 0b00010, 0b10110, 0b01011),
]
rates = [F(1,9), F(1,13), F(1,17)]
prices = [(1, 1, 1), (3, 1, 8), (8, 1, 3), (1, 8, 3)]


def val(H, P, S):
    return sum((F(1,1 << (e & ~P).bit_count()) for e in H if not e & S), F())


def bits(m):
    return [1 << i for i in range(5) if m >> i & 1]


checked = deleted_top = exceptions = nontrivial = 0
for coloring in product(range(3), repeat=5):
    P, S = (sum(1 << i for i, x in enumerate(coloring) if x == t) for t in (1, 2))
    free = bits(ALL & ~(P | S))
    if len(free) < 2:
        continue
    p0 = [val(H,P,S) for H in universes]
    gain = {v: [val(H,P|v,S)-a for H,a in zip(universes,p0)] for v in free}
    for w in prices:
        score = {v: sum(a*l*b for a,l,b in zip(w,rates,g)) for v,g in gain.items()}
        u = max(free, key=score.get)
        for exc in [0]+[v for v in free if v != u]:
            for v in free:
                if v in (u,exc):
                    continue
                z = [l*(b-a) for l,b,a in zip(rates,gain[v],gain[u])]
                assert all(abs(a)<=F(1,2) for a in z)
                pair_changed=[]
                for t,H in enumerate(universes):
                    co = sum(bool(e & u and e & v) for e in H)
                    du,dv,dx = (sum(bool(e & b) for e in H) for b in (u,v,exc))
                    dpost=p0[t]-val(H,P|u,S|v|exc)
                    lam=rates[t]
                    assert dpost <= gain[v][t]-gain[u][t]+co+dx
                    log_relative=lam*dpost-lam*(co+dx)-2*lam**2*(du**2+dv**2)
                    assert log_relative<=z[t]-z[t]**2
                    pair_changed.append(bool(gain[u][t] or gain[v][t]))
                for surviving in range(8):
                    oneplus=sum(w[t]*(1+z[t]) for t in range(3) if surviving>>t&1)
                    assert oneplus<=sum(w)
                    checked+=1
                    deleted_top+=not bool(surviving>>w.index(max(w))&1)
                    exceptions+=bool(exc)
                    nontrivial+=any(pair_changed)
print(checked, "paired prunings;", deleted_top, "drop a highest-priced test;",
      exceptions, "interposed exceptional kills;", nontrivial, "nontrivial")
