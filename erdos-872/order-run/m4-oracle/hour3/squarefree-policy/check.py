import csv
import itertools
import math
import subprocess
import sys
from collections import Counter

from collect import FORMATS, HELD, KEY, P, S, TRAIN


BOUNDS = (0,1,10,25,50,75,90,99,100)


def trial_rank(x, B):
    rank = 0
    for d in range(2,math.isqrt(x)+1):
        if x % d == 0:
            if d<=B or (x//d)%d==0:
                return 0
            x //= d
            rank += 1
    if 1<x<=B:
        return 0
    return rank+(x>1)


def igr(num, den):
    return (2*num+den)//(2*den)


def ref(n, B, starter, p_policy, s_name):
    ranks = {x: trial_rank(x,B) for x in range(2,n+1)}
    full = {x for x in ranks if ranks[x]}
    down = {x: {d for d in full if d!=x and x%d==0} for x in full}
    up = {x: {y for y in full if y!=x and y%x==0} for x in full}
    coupon = {x: sum(igr(65536,(1<<ranks[y])-1) for y in up[x]) for x in full}
    live = full.copy()
    D, U = set(), set()
    p = starter=="P"
    turns = []
    snapshot = [0,0]
    phases = [[0]*8 for _ in BOUNDS[1:]]
    if ":" in s_name:
        s_mode, percent, late = s_name.split(":")
        percent = int(percent)
    else:
        s_mode=late=s_name
        percent=0
    while live:
        n_asn = len(full)-len(live)
        bin_i = sum(n_asn*100>=len(full)*lo for lo in BOUNDS[1:-1])
        a = phases[bin_i]
        if p:
            def p_key(x):
                gain = 1+len(live & down[x])
                if p_policy=="gain":
                    return gain,x
                def threat(d):
                    u=len(live&up[d])
                    if p_policy=="log":
                        return math.floor(16*math.log2(1+u)+.5)
                    if p_policy=="sqrt":
                        return math.floor(8*math.sqrt(u)+.5)
                    return u*u
                v = sum(threat(d)//2**(ranks[d]-1) for d in live&down[x])
                return 32*gain+v,x
            x = max((x for x in live if not (up[x]&live)),key=p_key)
            gone = (down[x]&live)|{x}
            D |= gone
            shift = 0
        else:
            if s_mode!=late and n_asn*100>=len(full)*percent:
                s_mode=late
                snapshot = [len(turns)+1,n_asn]
            def s_key(x):
                linked = up[x]&live
                if s_mode=="degree":
                    return len(linked),0,0,-x
                if s_mode=="coupon":
                    return bool(linked),bool(linked) and ranks[x]==1,coupon[x] if linked else 0,-x
                v = sum(igr(65536,1+len(down[y]&(full if s_mode=="fixed" else live)))
                        for y in linked|{x})
                if s_mode=="mixed" and ranks[x]==1:
                    v += min(coupon[x],16384*len(linked))
                return v,0,0,-x
            x = max((x for x in live if not (down[x]&live)),key=s_key)
            gone = (up[x]&live)|{x}
            U |= gone
            shift = 1
        live -= gone
        assert not D&U and len(D|U|live)==len(full)
        assert all(down[d]<=D for d in D) and all(up[u]<=U for u in U)
        a[shift] += 1
        a[2+shift] += len(gone)
        a[4+shift] += sum(ranks[y]==1 for y in gone)
        a[6+shift] += ranks[x]==1
        turns.append(["T",len(turns)+1,"P" if p else "S",x,*sorted(gone)])
        p = not p

    ident = [n,B,starter,p_policy,s_name]
    first = [next((t[3] for t in turns if t[2]==a),0) for a in "PS"]
    turns.append(["M",*ident,len(full),len(D),len(turns),*first,*snapshot])
    d_count,u_count = (Counter(ranks[x] for x in side) for side in (D,U))
    for r in sorted(d_count.keys()|u_count.keys()):
        turns.append(["R",*ident,r,d_count[r]+u_count[r],d_count[r],u_count[r]])
    turns.extend(["H",*ident,lo,hi,*a] for lo,hi,a in zip(BOUNDS,BOUNDS[1:],phases))
    return [list(map(str,row)) for row in turns]


def small(binary):
    trials=moves=0
    def one(n,B,who,p,s):
        nonlocal trials,moves
        args = [binary,str(n),str(B),who,p,s,"trace"]
        ans = subprocess.run(args,check=True,text=True,stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL).stdout
        got = list(csv.reader(ans.splitlines()))
        expected = ref(n,B,who,p,s)
        assert got==expected,(args,next(itertools.dropwhile(
            lambda v:v[0]==v[1],itertools.zip_longest(got,expected)),None))
        trials+=1
        moves+=sum(x[0]=="T" for x in got)
    for n,B in itertools.product((5,12,20,45,78,121,159,223,347),(1,2,3,5)):
        if B>=n:
            continue
        for who,p,s in itertools.product("PS",P,(*S,"fixed")):
            one(n,B,who,p,s)
    for n,B,who,threshold in itertools.product((78,223),(1,3),"PS",(1,25,75)):
        for a,b in (("weighted","coupon"),("coupon","weighted"),("mixed","degree"),("degree","mixed")):
            one(n,B,who,"block",f"{a}:{threshold}:{b}")
    print(f"{trials} independent full replays; {moves} selected endpoints, deleted sets and sizes agree")


def census(n,B):
    membership = bytearray(b"\x01")*(n+1)
    membership[:2] = b"\x00\x00"
    for d in range(2,math.isqrt(n)+1):
        start=d*d
        membership[start:n+1:start] = bytes(n//start)
    for p in range(2,B+1):
        membership[p:n+1:p] = bytes(n//p)
    primes = bytearray(b"\x01")*(n+1)
    primes[:2] = b"\x00\x00"
    for d in range(2,math.isqrt(n)+1):
        if primes[d]:
            primes[d*d:n+1:d] = bytes((n-d*d)//d+1)
    return membership.count(1),primes.count(1,B+1)


def csv_read(path):
    with open(path,newline="") as handle:
        return list(csv.DictReader(handle))


def index(records,cols):
    return {k:list(rows) for k,rows in itertools.groupby(records,lambda r:tuple(r[c] for c in cols))}


def big():
    ids = KEY.split(",")
    expected_cases = {"train":set(itertools.product(TRAIN,"PS",P,S)),
                      "held":set(itertools.product(HELD,"PS",P,S)),
                      "cutoff-step":set(itertools.product((1000,3000),"PS",P,S))}
    census_cache = {}
    games = 0
    for stem in ("train","held","cutoff-step","switch","cutoff","fixed"):
        read = {tag:csv_read(f"{stem}-{kind}.csv") for tag,(kind,_) in FORMATS.items()}
        keys = index(read["M"],ids)
        ranks = index(read["R"],ids)
        phases = index(read["H"],ids)
        assert set(keys)==set(ranks)==set(phases)
        if stem in expected_cases:
            assert {(int(n),who,p,s) for n,_,who,p,s in keys} == expected_cases[stem]
        else:
            specs = {tuple(r[c] for c in ids) for r in csv_read(stem+"-cases.csv")}
            specs = {(n,str(math.floor(math.log(math.log(int(n))))) if b=="default" else b,
                      who,p,s) for n,b,who,p,s in specs}
            assert set(keys) == specs and len(keys)=={"switch":60,"cutoff":8,"fixed":18}[stem]
        for game,(m,) in keys.items():
            n,b,who,p,s = game
            n,B=int(n),int(b)
            if stem in ("train","held","switch","fixed"):
                assert B==math.floor(math.log(math.log(n)))
            if stem=="cutoff-step":
                assert (n,B) in ((1000,2),(3000,1))
            if (n,B) not in census_cache:
                census_cache[n,B]=census(n,B)
            board,prime_count = census_cache[n,B]
            def total(rows,k):
                return sum(int(r[k]) for r in rows)
            rr,hh = ranks[game],phases[game]
            assert rr[0]["rank"]=="1" and int(rr[0]["board"])==prime_count
            assert total(rr,"board")==int(m["board"])==board
            assert all(int(r["P_points"])+int(r["S_points"])==int(r["board"]) for r in rr)
            assert total(rr,"P_points")==total(hh,"P_points")==int(m["v"])
            assert total(rr,"S_points")==total(hh,"S_points")==board-int(m["v"])
            assert total(hh,"P_primes")==int(rr[0]["P_points"])
            assert total(hh,"S_primes")==int(rr[0]["S_points"])
            assert total(hh,"P_plies")+total(hh,"S_plies")==int(m["plies"])
            assert [int(h["from_pct"]) for h in hh]==list(BOUNDS[:-1])
            assert trial_rank(int(m["first_P"]),B) and trial_rank(int(m["first_S"]),B)
            if ":" in s:
                switch = int(s.split(":")[1])
                assert int(m["switch_assigned"])*100>=switch*board
                assert int(m["switch_ply"])%2==(1 if who=="S" else 0)
            else:
                assert m["switch_assigned"]==m["switch_ply"]=="0"
        games+=len(keys)
    print(f"{games} complete large runs checked against {len(census_cache)} independent squarefree and prime censuses")


if __name__ == "__main__":
    big() if sys.argv[1]=="large" else small(sys.argv[1])
