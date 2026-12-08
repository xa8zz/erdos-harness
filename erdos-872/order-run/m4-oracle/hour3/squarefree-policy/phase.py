import itertools

from collect import HELD, TRAIN, write
from matrix import default_B, read


def table(stems,kind,phase_P):
    return {
        (int(r["n"]),int(r["B"]),r["starter"],r["s_policy"],r.get("from_pct",r.get("rank",""))):r
        for stem in stems for r in read(f"{stem}-{kind}.csv") if r["p_policy"]==phase_P[r["starter"]]
    }


def fixed_comparison(phase_P,adaptive):
    raw = ("train","held","fixed","cutoff-step","cutoff")
    m = table(raw,"matches",phase_P)
    c = table(raw,"phases",phase_P)
    r = table(raw,"ranks",phase_P)
    choices = itertools.product(TRAIN+HELD,"PS")
    summaries,profiles,ranks = [],[],[]
    for n,who in choices:
        B=default_B(n)
        def item(index,s,q=""):
            return index[n,B,who,s,q]
        coupon,fixed,adaptive_v=(int(item(m,s)["v"]) for s in ("coupon","fixed",adaptive[who]))
        credit = [coupon,fixed,adaptive_v,coupon-adaptive_v,fixed-adaptive_v]
        board=int(item(m,"coupon")["board"])
        summaries.append((n,B,who,phase_P[who],adaptive[who],board,*credit))
        for lo in map(str,(0,1,10,25,50,75,90,99)):
            static,live = (item(c,s,lo) for s in ("coupon",adaptive[who]))
            profiles.append((n,B,who,phase_P[who],adaptive[who],lo,static["to_pct"],
                             *(int(sheet[k]) for k in ("P_points","P_primes","S_plies","S_prime_moves")
                               for sheet in (static,live)),
                             int(static["P_points"])-int(live["P_points"])))
        for q in sorted(int(t[-1]) for t in r if t[:4]==(n,B,who,"coupon")):
            a,b,d=(item(r,s,str(q)) for s in ("coupon","fixed",adaptive[who]))
            ranks.append((n,B,who,phase_P[who],adaptive[who],q,a["board"],a["P_points"],
                          b["P_points"],d["P_points"],int(a["P_points"])-int(d["P_points"])))
    common = "n,B,starter,phase_P,adaptive_S"
    write("fixed-price-comparison.csv",common+",board,coupon_v,fixed_price_v,adaptive_v,"
          "coupon_minus_adaptive,fixed_minus_adaptive",summaries)
    write("phase-profile.csv",common+",from_pct,to_pct,coupon_P_points,adaptive_P_points,"
          "coupon_P_primes,adaptive_P_primes,coupon_S_plies,adaptive_S_plies,coupon_S_prime_moves,"
          "adaptive_S_prime_moves,coupon_minus_adaptive_P_points",profiles)
    write("rank-savings.csv",common+",rank,board,coupon_P_points,fixed_P_points,adaptive_P_points,"
          "coupon_minus_adaptive_P_points",ranks)
    return m


def switch_and_cutoff(m,phase_P,adaptive):
    rows=[]
    for r in read("switch-matches.csv"):
        n,B,who=int(r["n"]),int(r["B"]),r["starter"]
        coupon,v = int(m[n,B,who,"coupon",""]["v"]),int(r["v"])
        fixed_end = int(m[n,B,who,adaptive[who],""]["v"])
        early,threshold,late=r["s_policy"].split(":")
        assert n in HELD and {early,late}=={"coupon",adaptive[who]}
        rows.append((n,B,who,phase_P[who],early,threshold,late,r["switch_ply"],
                     f'{100*int(r["switch_assigned"])/int(r["board"]):.7f}',v,coupon-v,
                     f"{(coupon-v)/(coupon-fixed_end):.9f}"))
    write("switch-savings.csv","n,B,starter,phase_P,early_S,threshold_pct,late_S,switch_ply,"
          "actual_pct,v,coupon_minus_switch_v,fraction_of_adaptive_saving",rows)
    rows=[]
    parts=((1000,1),(1000,2),(3000,1),(3000,2),(1000000,1),(1000000,2),(1000000,3))
    for (n,B),who in itertools.product(parts,"PS"):
        coupon = m[n,B,who,"coupon",""]
        live=m[n,B,who,adaptive[who],""]
        rows.append((n,B,who,phase_P[who],adaptive[who],coupon["board"],coupon["v"],
                     live["v"],live["first_S"],f'{int(live["v"])/int(live["board"]):.9f}'))
    write("cutoff-comparison.csv","n,B,starter,phase_P,adaptive_S,board,coupon_v,adaptive_v,"
          "adaptive_first_S,adaptive_v_over_board",rows)


if __name__ == "__main__":
    rows = [r for r in read("training-rules.csv") if r["treatment"]=="primary"]
    phase_P={r["starter"]:r["phase_P"] for r in rows}
    adaptive={r["starter"]:r["phase_adaptive_S"] for r in rows}
    matches=fixed_comparison(phase_P,adaptive)
    switch_and_cutoff(matches,phase_P,adaptive)
