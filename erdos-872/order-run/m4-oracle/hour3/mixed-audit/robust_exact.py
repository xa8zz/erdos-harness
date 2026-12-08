from functools import lru_cache
from worker_probe import bits, lattice, structure


def solve(n):
    ds,us=lattice(n)
    full=(1<<(n+1))-2
    ordinary=full^2
    def nexts(l):
        return (l&~(ds[x]|us[x]) for x in bits(l))
    @lru_cache(None)
    def ordinary_min(l):
        return 1+min(map(ordinary_max,nexts(l))) if l else 0
    @lru_cache(None)
    def ordinary_max(l):
        return 1+max(map(ordinary_min,nexts(l))) if l else 0
    @lru_cache(None)
    def survivors(l):
        if not l:return (0,)
        hi=l.bit_length()-1
        bit=1<<hi
        prev=survivors(l^bit)
        needed=ds[hi]&l^bit
        return prev+tuple(k|bit for k in prev if k&needed==needed)
    @lru_cache(None)
    def sm(l):
        if not l:return 0
        return max(1+min(map(pm,nexts(k))) for k in survivors(l) if k)
    @lru_cache(None)
    def pm(l):
        if not l:return 0
        return max(max(sm(k),1+max(map(sm,nexts(k)))) for k in survivors(l) if k)
    @lru_cache(None)
    def op(l,b):
        if not l or not b:return sm(l)
        return max(max(sm(k),1+max(op(j,b-1) for j in nexts(k))) for k in survivors(l) if k)
    maxi,mini=ordinary_max(ordinary),ordinary_min(ordinary)
    v2,v1=op(full,2),op(full,1)
    assert maxi<=v1<=v2 and mini<=v2
    after_two=ordinary&~(ds[2]|us[2])
    if after_two:
        assert 2+max(sm(j) for j in nexts(after_two))<=v2
    return n,maxi,mini,v1,v2,len(survivors(full))


if __name__=='__main__':
    print('N ordinary-P ordinary-S V1 V2 #downsets')
    for n in range(2,16):print(*solve(n),flush=True)
    m=0
    for n in range(2,200):
        ds,us=lattice(n)
        roots,owner=structure(n)
        for r in roots:
            for y in range(1,n+1):
                if y%r:
                    assert not ds[y]&us[r]
                    blocked=us[r]&us[y]
                    assert all(not us[k]&us[r]&~blocked for k in bits(blocked))
                    m+=1
    print('outside move/cone upset projections',m)
