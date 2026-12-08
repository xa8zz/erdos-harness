#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using I = int64_t;
using W = __int128;
constexpr I Q = 10000000000LL;
I dn(W a, W b) { assert(a >= 0 && b > 0); return I(a / b); }
I up(W a, W b) { return dn(a + b - 1, b); }
I um(I a, I b) { return up(W(a) * b, Q); }
I lm(I a, I b) { return dn(W(a) * b, Q); }
I cval[14];

struct Cell { I l, h, mass; };
struct Knapsack { W n; I left; };
std::array<Knapsack, 8> choices(const I* atoms, int n, int tail, I budget, int& size) {
    I base[4], extra[4], remain = budget;
    int i = 0;
    for (; i < n && atoms[i] * (n - i + tail) > remain; ++i) {
        base[i] = extra[i] = 1;
        remain -= atoms[i];
    }
    for (int j = i; j < n; ++j) {
        I k = std::clamp<I>(remain / ((n - i + tail) * atoms[j]), 1, 10000000);
        base[j] = k;
        extra[j] = k + 1;
    }
    std::array<Knapsack, 8> result;
    size = 0;
    result[size++] = {1, budget};
    for (int j = 0; j < n; ++j) result[0].left -= atoms[j];
    for (int mask = 0; mask < (1 << n); ++mask) {
        W prod = 1; I rem = budget;
        for (int j = 0; j < n; ++j) {
            I k = (mask >> j) & 1 ? extra[j] : base[j];
            prod *= k;
            rem -= k * atoms[j];
        }
        if (rem < 0) continue;
        if (prod == 1 || (prod == result[size-1].n && rem == result[size-1].left)) continue;
        if (size < 8) result[size++] = {prod, rem};
    }
    return result;
}

W known(const I* x, int n) {
    if (n == 1) return Q / x[0];
    if (n == 2 && x[0] > Q/100) {
        W best = 0;
        for (I j = 1; j*x[0]+x[1] <= Q; ++j)
            best = std::max(best, W(j)*((Q-j*x[0])/x[1]));
        return best;
    }
    int take;
    auto cand = choices(x,n,0,Q,take);
    W best = 0;
    for (int j=0;j<take;++j) if(cand[j].left>=0) best=std::max(best,cand[j].n);
    return best;
}

I upperloss(const I* x, int n, I tail, I margin) {
    if(tail>margin) return 500*Q;
    I ratio = up(W(Q)*tail,margin);
    I loss=0, power=Q;
    for(int k=1;k<=13;++k) {
        power=um(power,ratio);
        I best=um(cval[k],power);
        if(k<=3 && n) {
            int count; auto cand=choices(x,n,k,Q-tail,count);
            for(int j=0;j<count;++j) {
                if(cand[j].left<tail || cand[j].left<=0)continue;
                I rr=up(W(Q)*tail,cand[j].left), pp=rr;
                for(int l=1;l<k;++l)pp=um(pp,rr);
                best=std::min(best,up(W(cval[k])*pp,W(Q)*cand[j].n));
            }
        }
        loss+=best;
    }
    return loss;
}

I bound(I u, I a, I b, I vlow, I vhi, I alow, I ahi, bool dc) {
    I h[4]; int n=0;
    bool dimer=a>0;
    if(dimer){h[n++]=a;h[n++]=b;}
    if(dc){h[n++]=um(u,ahi);h[n++]=um(u,Q-vlow-alow);}
    else h[n++]=um(u,Q-vlow);
    I tail=um(u,vhi), result=Q, loss=0;
    for(int mask=0;mask<(1<<n);++mask) {
        if(dimer && (mask&3)==3)continue;
        I x[3], margin=Q-tail;int used=0;
        for(int j=0;j<n;++j)if((mask>>j)&1){x[used++]=h[j];margin-=h[j];}
        if(margin<=0)return 0;
        std::sort(x,x+used,std::greater<I>());
        if(used) {
            W bmax=known(x,used);
            if(!bmax)return 0;
            result=dn(W(result)*bmax,bmax+1);
        }
        loss+=upperloss(x,used,tail,margin);
        if(loss>=500*Q)return 0;
    }
    I e=Q-up(loss,1<<14);
    for(int i=0;i<14;++i)e=lm(e,e);
    return lm(result,e);
}

int main(int argc, char** argv) {
    if(argc==2 && std::string(argv[1])=="--probe") {
        for(int k=1;k<=13;++k)std::cin>>cval[k];
        I u,a,b,vl,vh,al,ah;
        bool dc;
        while(std::cin>>u>>a>>b>>vl>>vh>>al>>ah>>dc)
            std::cout<<bound(u,a,b,vl,vh,al,ah,dc)<<'\n';
        return 0;
    }
    int g,m,p,q;std::cin>>g>>m>>p>>q;
    for(int k=1;k<=13;++k)std::cin>>cval[k];
    int w=g*m, n=2*g;
    std::vector<Cell> cells[2];
    for(int d=0;d<2;++d)for(int j=0;j<w;++j) {
        Cell x;std::cin>>x.l>>x.h>>x.mass;cells[d].push_back(x);
    }
    std::vector<std::vector<I>> mat(n,std::vector<I>(n));
    for(int row=0;row<n;++row)for(int col=0;col<n;++col) {
        bool pr=row>=g, pc=col>=g;
        I vl=cells[pc][(col%g)*m].l, vh=cells[pc][(col%g+1)*m-1].h;
        I cl=dn(Q-vh,2),ch=std::min(Q/2,Q-2*vl);
        for(int j=0;j<m;++j) {
            auto u=cells[pr][(row%g)*m+j];
            I lo=up(Q-u.l,2), hi=std::min(Q/2,Q-2*u.h);
            if(pr && hi<=lo)continue;
            for(int k=0;k<(pr?p:1);++k) {
                I al=pr?lo+dn(W(hi-lo)*k,p):0;
                I ah=pr?lo+dn(W(hi-lo)*(k+1),p):0;
                I bh=pr?Q-u.l-al:0;
                I mass=pr?dn(W(u.mass)*(ah-al)*Q,W(ah)*bh):dn(W(u.mass)*Q,Q-u.l);
                if(!mass)continue;
                I minv=Q;
                for(int l=0;l<(pc?q:1);++l) {
                    I a=pc?cl+dn(W(ch-cl)*l,q):0;
                    I b=pc?cl+up(W(ch-cl)*(l+1),q):0;
                    minv=std::min(minv,bound(u.h,ah,bh,vl,vh,a,b,pc));
                }
                mat[row][col]+=lm(mass,minv);
            }
        }
    }
    for(auto& row:mat){for(auto x:row)std::cout<<x<<' ';std::cout<<'\n';}
}
