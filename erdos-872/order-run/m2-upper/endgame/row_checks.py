from itertools import product, combinations


def run():
    V=frozenset(product(range(2),range(3)))
    L=sorted(V)
    boxes=[frozenset(product(range(2),z)) for z in combinations(range(3),2)]
    tested=0;later_taken=0
    for cs in product(range(2),repeat=len(V)):
        color=dict(zip(L,cs))
        for mask in range(1<<len(boxes)):
            H=[B for j,B in enumerate(boxes) if mask>>j&1 and len({color[x] for x in B})==1]
            def rec(P,S,F):
                nonlocal tested,later_taken
                U=V-P-S
                if not U:
                    assert all(not B<=F for B in H)
                    for c in range(2):
                        C={x for x in V if color[x]==c}
                        assert len(P&C)>=4*(len(S&C)-len(F&C)-1)
                        for r in range(2):
                            R={x for x in C if x[0]==r}
                            assert len(P&R)>=2*(len(S&R)-len(F&R)-1)
                    tested+=1;later_taken+=bool(F&S);return
                for x in U:
                    S1=S|{x}; F1=F
                    A=U-{x}-F
                    c=color[x]; row=x[0]
                    bucket={t for t in A if color[t]==c}
                    rb={t for t in bucket if t[0]==row}
                    opts=[]
                    if x not in F:
                        opts=[B for B in H if B<=A and B&rb]
                        if not opts:F1=F|rb;A-=rb
                    if not opts:
                        bucket={t for t in A if color[t]==c}
                        opts=[B for B in H if B<=bucket]
                        if not opts:F1=F1|bucket;A-=bucket
                    if not opts:
                        opts=[B for B in H if B<=A]
                        if not opts:
                            F1=F1|A
                            if U-{x}:opts=[{v} for v in U-{x}]
                    if not opts:opts=[set()]
                    for B in opts:rec(P|B,S1,F1)
            rec(set(),set(),set())
    return tested,later_taken


if __name__=='__main__':
    a,b=run();assert b>0
    print(a,'exhaustive row/bucket response histories;',b,'with S taking a virtually retired cell')
