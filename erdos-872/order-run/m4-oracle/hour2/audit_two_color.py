"""Adversary price-probes both opener tags on the submitted 1050-bit fixture."""
import sys
sys.path.insert(0,sys.argv[1])
import check_overlap as ref
Base=ref.OverlapBoard


class Hostile(Base):
    def attack(self):
        self.stats["moves"]+=1;j=self.stats["moves"];t0,t1=self.tags
        if j>22:return super().attack()
        candidates=[]
        for base in self.rng.sample(self.catalog,min(280,len(self.catalog))):
            while base%t0==0:base//=t0
            while base%t1==0:base//=t1
            for a,b in [(0,0),(1,0),(0,1),(1,2),(2,1)]:
                y=base*t0**a*t1**b
                if not self.legal(y):continue
                self.stats["legal_tag_probes"]+=1
                dec=self.decode(y)
                if not dec:continue
                low=dec[min(dec)];other=tuple(sorted(q for i,v in dec.items() if i!=min(dec) for q in v))
                wt=max(sum(self.weights[t][-1] for t in self.ext[tuple(sorted(other+(p,)))]) for p in low)
                candidates.append(((a>b)-(a<b)==j%3-1,len(low)>=2,wt,y,a,b))
        if not candidates:return None
        *_,y,a,b=max(candidates)
        self.played.append(y);self.stats["actual_S"]+=1
        self.stats["left" if a>b else "right" if a<b else "balanced"]+=1
        return y


ref.OverlapBoard=Hostile
n,stats=ref.replays()
print("targets",n,"hostile tag replay",dict(sorted(stats.items())))
