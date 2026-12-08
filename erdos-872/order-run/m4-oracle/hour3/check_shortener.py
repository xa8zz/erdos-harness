from functools import cache
from math import isqrt
from pathlib import Path
import csv


def game(n,b):
    sf=[x for x in range(2,n+1)if all(x%(p*p) for p in range(2,isqrt(x)+1)) and all(x%p for p in range(2,b+1))]
    atoms={x for x in sf if all(x%i for i in range(2,isqrt(x)+1))}
    ds={x:frozenset(y for y in sf if x%y==0)for x in sf}
    us={x:frozenset(y for y in sf if y%x==0)for x in sf}
    universe=frozenset(sf)
    def options(U,s,mode):
        if not s:return {x for x in U if not (us[x]&U)-{x}}
        low={x for x in U if not (ds[x]&U)-{x}}
        singles={x for x in low if us[x]&U=={x}}
        v=low-singles
        if mode==1 and v&atoms:v&=atoms
        if mode==2 and v:v={min(v)}
        if mode in (3,4,5)and v:
            scores={x:len(us[x]&(universe if mode==4 else U)) for x in v}
            vals=sorted(set(scores.values()),reverse=True)[:2 if mode==5 else 1]
            v={x for x in v if scores[x]in vals}
        return v|singles
    @cache
    def solve(U,s,mode):
        if not U:return 0
        opts=options(U,s,mode)
        if s:return min(solve(U-us[x],False,mode)for x in opts)
        return max(len(ds[x]&U)+solve(U-ds[x],True,mode)for x in opts)
    return universe,options,solve,ds,us


def main():
    board,opt,val,d,u=game(78,0)
    path=[78,5,77,17,38,23,42]
    for i,x in enumerate(path):
        assert x in opt(board,i%2,0)
        board=board-(u if i%2 else d)[x]
    uncon={x:val(board-u[x],False,0)for x in opt(board,True,0)}
    prime={x for x in opt(board,True,1)}
    assert min(uncon.values())==9 and min(uncon[x]for x in prime)==10
    assert {x for x,v in uncon.items()if v==9}=={22,33}
    print("physical S options; (move,value,permitted)",sorted((x,v,x in prime)for x,v in uncon.items()))
    p=Path(__file__).with_name("shortener-grid.csv")
    if not p.exists():return
    small=0
    with p.open()as f:
        for row in csv.DictReader(f):
            n,b=int(row["n"]),int(row["B"])
            if n> (32 if b==0 else 51) or (n+b)%3:continue
            m=int(row["policy"]);U,_,V,*_=game(n,b)
            assert [V(U,False,m),V(U,True,m)]==[int(row["P"]),int(row["S"])]
            small+=2
    print("raw small-board starter checks",small)


if __name__=="__main__":main()
