#pragma once

static std::pair<int,int> burn(const Solver& g,U board,int n) {
    std::array<int,SIZE> up{};
    for(U a=board;a;a&=a-1){
        int j=first(a);
        for(U z=board&g.nb[j];z;z&=z-1){
            int i=first(z);
            if(g.value[i]>g.value[j])++up[j];
        }
    }
    int best=-1,score=-1;
    for(U a=board;a;a&=a-1){
        int i=first(a),x=g.value[i];
        if(2*x<=n)continue;
        int s=0;
        for(U z=board&g.nb[i];z;z&=z-1){
            int j=first(z);
            if(g.value[j]<x)s+=up[j]*up[j];
        }
        if(s>score || (s==score && (best<0 || x>g.value[best]))){best=i;score=s;}
    }
    if(score<=0){
        int bestdegree=SIZE,big=-1;
        for(U a=board;a;a&=a-1){
            int i=first(a),deg=count(board&g.nb[i])-1;
            if(big<0 || g.value[i]>g.value[big])big=i;
            if(deg && (deg<bestdegree || (deg==bestdegree && g.value[i]>g.value[best]))){
                bestdegree=deg;best=i;
            }
        }
        if(bestdegree==SIZE)best=big;
    }
    return {best,std::max(0,score)};
}
