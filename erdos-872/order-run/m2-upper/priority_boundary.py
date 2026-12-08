"""Offline boundary permutation versus true endpoint play for least-live Shortener."""

from functools import cache


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask -= b


class Test:
    def __init__(self,n):
        self.n=n
        self.ds=[sum(1<<i for i in range(n-1) if (j+2)%(i+2)==0) for j in range(n-1)]
        self.us=[sum(1<<i for i in range(n-1) if (i+2)%(j+2)==0) for j in range(n-1)]
        self.full=(1<<(n-1))-1
        self.real=cache(self._real)

    def _real(self,D,U,P):
        L=self.full&~(D|U)
        if not L:
            return frozenset([D])
        if not P:
            i=next(bits(L))
            return self.real(D,U|self.us[i],True)
        return frozenset().union(*(self.real(D|self.ds[i],U,False)
                                 for i in bits(L) if (self.us[i]&L).bit_count()==1))

    def possible(self,D,P_first,release=True):
        U=self.full&~D
        if any(self.ds[i]&U for i in bits(D)):
            return False
        Z=[i for i in bits(D) if (self.us[i]&D).bit_count()==1]
        B=[i for i in bits(U) if (self.ds[i]&U).bit_count()==1]
        if len(Z)-len(B) not in ([0,1] if P_first else [-1,0]):
            return False
        past=[0]
        for b in B:
            past.append(past[-1]|self.us[b])
        @cache
        def rec(used,done):
            i=used.bit_count()
            ns=i+int(not P_first)
            if not P_first and not used and B and B[0]:
                return False
            if i==len(Z):
                return True
            for j,z in enumerate(Z):
                if used>>j&1:
                    continue
                if release and self.us[z]&U&~past[min(ns,len(B))]:
                    continue
                more=done|self.ds[z]
                if ns<len(B) and D&((1<<B[ns])-1)&~more:
                    continue
                if rec(used|1<<j,more):
                    return True
            return False
        return rec(0,0)


if __name__=="__main__":
    ideals=outcomes=release_matters=0
    for n in range(2,18):
        g=Test(n)
        for p in [True,False]:
            real=g.real(0,0,p)
            full=set()
            for d in range(g.full+1):
                if any(g.ds[i]&~d for i in bits(d)):
                    continue
                ideals+=1
                possible=g.possible(d,p)
                if possible:
                    full.add(d)
                elif g.possible(d,p,release=False):
                    release_matters+=1
            assert full==real,(n,p,sorted(full^real))
            outcomes+=len(full)
    print(f"{ideals} ideal/starter tests, {outcomes} exactly attainable, "
          f"{release_matters} false outcomes from dropping maximal-donor release")
