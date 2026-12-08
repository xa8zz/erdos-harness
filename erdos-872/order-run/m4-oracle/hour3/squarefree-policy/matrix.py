import argparse
import csv
import itertools
import math
from fractions import Fraction

from collect import HELD, KEY, P, S, TRAIN, write


def read(path):
    with open(path, newline="") as handle:
        return list(csv.DictReader(handle))


def dot(x, y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def transpose(mat):
    return list(zip(*mat,strict=True))


def solve_linear(system):
    mat = [list(map(Fraction,row)) for row in system]
    d = len(mat)
    for i in range(d):
        at = next((j for j in range(i,d) if mat[j][i]),None)
        if at is None:
            return None
        mat[i],mat[at] = mat[at],mat[i]
        factor = mat[i][i]
        mat[i] = [x/factor for x in mat[i]]
        for j in range(d):
            if i != j and mat[j][i]:
                factor = mat[j][i]
                mat[j] = [x-factor*y for x,y in zip(mat[j],mat[i],strict=True)]
    return tuple(row[-1] for row in mat)


def maximin(mat):
    d = len(mat)
    cols = transpose(mat)
    inequalities = [[int(i==j) for j in range(d)] + [0,0] for i in range(d)]
    inequalities += [list(col)+[-1,0] for col in cols]
    norm = [1]*d+[0,1]
    best = None
    for choices in itertools.combinations(inequalities,d):
        solution = solve_linear([norm,*choices])
        if solution is None:
            continue
        *weights,value = solution
        if min(weights)<0 or any(dot(weights,col)<value for col in cols):
            continue
        best = max(best,(value,tuple(weights))) if best else (value,tuple(weights))
    assert best
    return best


def saddle(mat):
    value,p = maximin(mat)
    other,s = maximin([[-x for x in col] for col in transpose(mat)])
    assert value == -other
    assert min(dot(p,col) for col in transpose(mat)) == value
    assert max(dot(s,row) for row in mat) == value
    return value,p,s


def board_key(row):
    return int(row["n"]),int(row["B"]),row["starter"]


def matrices(matches):
    result = {}
    boards = {}
    for r in matches:
        k = board_key(r)
        result.setdefault(k,{})
        boards.setdefault(k,int(r["board"]))
        assert boards[k] == int(r["board"])
        ps = r["p_policy"],r["s_policy"]
        assert ps not in result[k]
        result[k][ps] = int(r["v"])
    for k,cells in result.items():
        assert set(cells)==set(itertools.product(P,S))
    return {k: [[m[p,s] for s in S] for p in P] for k,m in result.items()},boards


def default_B(n):
    return math.floor(math.log(math.log(n)))


def average(mat, keys):
    return [[sum(Fraction(mat[n,b,who][i][j],n) for n,b,who in keys)/len(keys)
             for j in range(len(S))] for i in range(len(P))]


def dominant(names,weights):
    return names[max(range(len(names)), key=weights.__getitem__)]


def train(args):
    primary,_ = matrices(read(f"{args.train}-matches.csv"))
    assert set(primary) == {(n,default_B(n),who) for n in TRAIN for who in "PS"}
    steps,_ = matrices(read(f"{args.step}-matches.csv"))
    assert set(steps) == {(1000,2,who) for who in "PS"} | {(3000,1,who) for who in "PS"}
    merged = primary | steps
    setup = []
    switches = []
    cutoffs = []
    fixed = []
    for who in "PS":
        treatments = {
            "primary": [(n,default_B(n),who) for n in TRAIN],
            "drop-1000": [(n,default_B(n),who) for n in TRAIN[1:]],
            "fixed-B2": [(n,2,who) for n in TRAIN],
        }
        for mode,keys in treatments.items():
            A = average(merged,keys)
            val,p,s = saddle(A)
            ip = P.index(dominant(P,p))
            ia = min((j for j in range(len(S)) if S[j]!="coupon"), key=lambda j:A[ip][j])
            for actor, choices, weights in (("P",P,p),("S",S,s)):
                setup.extend((mode,who,actor,name,str(weight),str(val),P[ip],S[ia])
                             for name,weight in zip(choices,weights,strict=True))
            if mode == "primary":
                schedules = [f"{a}:{t}:{b}" for t in (1,10,25,50,75)
                             for a,b in ((S[ia],"coupon"),("coupon",S[ia]))]
                switches.extend((n,"default",who,P[ip],s) for n,s in itertools.product(HELD,schedules))
                cutoffs.extend((1000000,B,who,P[ip],s) for B,s in itertools.product((1,3),("coupon",S[ia])))
                fixed.extend((n,"default",who,P[ip],"fixed") for n in TRAIN+HELD)
    write("training-rules.csv","treatment,starter,side,policy,weight,train_v_over_n,phase_P,phase_adaptive_S",setup)
    write("switch-cases.csv",KEY,switches)
    write("cutoff-cases.csv",KEY,cutoffs)
    write("fixed-cases.csv",KEY,fixed)


def frozen_rules(args):
    rules = read(args.rules)
    selected = {}
    for key,group in itertools.groupby(rules,lambda r:(r["treatment"],r["starter"])):
        rows = list(group)
        by_side = {side:{r["policy"]:Fraction(r["weight"]) for r in rows if r["side"]==side}
                   for side in "PS"}
        selected[key] = ([by_side["P"][p] for p in P],[by_side["S"][s] for s in S],
                         rows[0]["phase_P"],rows[0]["phase_adaptive_S"])
    return selected


def fmt(value):
    return f"{float(value):.10f}"


def fit(rows, measure, reference=.625):
    x = [math.log(math.log(n)) for n,val,size in rows]
    y = [math.log(val/(n if measure=="n" else size)) for n,val,size in rows]
    xbar,ybar = sum(x)/len(x),sum(y)/len(y)
    slope = sum((a-xbar)*(b-ybar) for a,b in zip(x,y,strict=True))/sum((a-xbar)**2 for a in x)
    a0 = sum(b+reference*a for a,b in zip(x,y,strict=True))/len(x)
    residual = [b+reference*a-a0 for a,b in zip(x,y,strict=True)]
    rms = math.sqrt(sum(r*r for r in residual)/len(residual))
    return -slope,math.exp(a0),rms


def evaluate(args):
    train_matches = read(f"{args.train}-matches.csv")
    held_matches = read(f"{args.held}-matches.csv")
    step_matches = read(f"{args.step}-matches.csv")
    grid,boards = matrices(train_matches+held_matches+step_matches)
    assert set(grid) == {(n,default_B(n),who) for n in TRAIN+HELD for who in "PS"} | {
        (1000,2,who) for who in "PS"} | {(3000,1,who) for who in "PS"}
    frozen = frozen_rules(args)
    summary, equilibria, panels, points = [],[],[],{}
    for key,A in sorted(grid.items()):
        n,B,who = key
        m = boards[key]
        split = ("train" if n in TRAIN else "held") if B==default_B(n) else "step"
        val,p,s = saddle(A)
        lower = max(min(row) for row in A)
        upper = min(max(col) for col in transpose(A))
        coupon = max(Ai[S.index("coupon")] for Ai in A)
        assert lower <= val <= upper
        equilibria.extend((n,B,who,split,side,pol,str(weight))
                          for side,names,weights in (("P",P,p),("S",S,s))
                          for pol,weight in zip(names,weights,strict=True) if weight)
        for treatment in ("primary","drop-1000","fixed-B2"):
            pp,ss,phase_P,phase_S = frozen[treatment,who]
            expected = dot([dot(pp,col) for col in transpose(A)],ss)
            p_security = min(dot(pp,col) for col in transpose(A))
            s_exposure = max(dot(ss,row) for row in A)
            assert p_security <= val <= s_exposure
            fixed_row = A[P.index(phase_P)]
            fixed_coupon = fixed_row[S.index("coupon")]
            fixed_adapt = fixed_row[S.index(phase_S)]
            panels.append((n,B,who,split,treatment,fmt(expected),fmt(p_security),fmt(s_exposure),
                           fmt(s_exposure-p_security),phase_P,phase_S,fixed_coupon,fixed_adapt,
                           fixed_coupon-fixed_adapt))
            if treatment == "primary":
                normalized = float(val)*(math.log(n)**.625)/n
                summary.append((n,B,who,split,m,lower,upper,str(val),fmt(val),
                                fmt(normalized),fmt(Fraction(val,m)),coupon,fmt(coupon-val),
                                fmt(expected),fmt(float(expected)*math.log(n)**.625/n)))
                if split!="step":
                    curves = {"restricted-saddle":val,"trained-pair":expected,
                              "static-coupon-P-best":coupon,"fixed-P-coupon":fixed_coupon,
                              "fixed-P-adaptive":fixed_adapt}
                    points[who,n] = (m,curves)
    write("matrix-summary.csv","n,B,starter,split,board,pure_lower,pure_upper,mixed_v_exact,mixed_v,"
          "mixed_v_log625_over_n,mixed_v_over_board,coupon_only_p_best,adaptation_saving,"
          "trained_pair_v,trained_pair_v_log625_over_n",summary)
    write("scale-equilibria.csv","n,B,starter,split,side,policy,weight",equilibria)
    write("frozen-responses.csv","n,B,starter,split,treatment,frozen_pair_v,frozen_P_worst_reply,"
          "frozen_S_worst_reply,restricted_exploitability,phase_P,phase_adaptive_S,"
          "phase_P_vs_coupon,phase_P_vs_adaptive,phase_P_adaptation_saving",panels)

    intervals = {"all":TRAIN+HELD,"same-B2":TRAIN[1:]+HELD,"train":TRAIN,
                 "train-B2":TRAIN[1:],"held":HELD}
    slopes,residuals,local = [],[],[]
    for who in "PS":
        _, all_series = points[who,TRAIN[0]]
        for kind in all_series:
            for name,ns in intervals.items():
                rows = [(n,float(points[who,n][1][kind]),points[who,n][0]) for n in ns]
                for denominator in ("n","board"):
                    alpha,scale,rms = fit(rows,denominator)
                    slopes.append((who,kind,name,denominator,len(rows),fmt(alpha),fmt(scale),fmt(rms)))
                    if name in ("same-B2","held"):
                        for n,v,m in rows:
                            ratio = v*math.log(n)**.625/(n if denominator=="n" else m)
                            residuals.append((n,who,kind,name,denominator,fmt(ratio),
                                              fmt(math.log(ratio/scale))))
                if name=="all":
                    for (a,v1,m1),(b,v2,m2) in itertools.pairwise(rows):
                        d = math.log(math.log(b)/math.log(a))
                        local.append((a,b,who,kind,int(default_B(a)!=default_B(b)),
                                      fmt(math.log((b/v2)/(a/v1))/d),
                                      fmt(math.log((m2/v2)/(m1/v1))/d)))
    write("slope-fits.csv","starter,series,interval,denominator,scales,fitted_alpha,"
          "reference_625_prefactor,reference_625_log_RMS",slopes)
    write("reference-residuals.csv","n,starter,series,interval,denominator,"
          "v_log625_over_denominator,fitted_log_residual",residuals)
    write("local-slopes.csv","left_n,right_n,starter,series,crosses_B_step,local_alpha_n,local_alpha_board",local)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    actions = parser.add_subparsers(required=True)
    calibrate = actions.add_parser("train")
    calibrate.set_defaults(fn=train)
    compare = actions.add_parser("evaluate")
    compare.set_defaults(fn=evaluate)
    for step in (calibrate,compare):
        step.add_argument("--train",default="train")
        step.add_argument("--step",default="cutoff-step")
    compare.add_argument("--rules",default="training-rules.csv")
    compare.add_argument("--held",default="held")
    args = parser.parse_args()
    args.fn(args)
