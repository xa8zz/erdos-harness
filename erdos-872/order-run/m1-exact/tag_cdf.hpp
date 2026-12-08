#include <map>
#include <tuple>

struct Intensity {
    int T,ns;
    std::vector<I>cnt,tag;
    Intensity(int t,int n,const std::vector<Cell>&cells,int nc,int ages,const std::vector<I>&mass,
              const std::vector<I>&K,const std::vector<I>&sum,const std::vector<int>&row,const std::vector<int>&to):
        T(t),ns(n),cnt((T+1)*ns),tag((T+1)*ns){
        int stride=T+1;
        std::vector<W>cn(nc*stride),ms(nc*stride);
        constexpr int UG=2048;
        std::map<std::tuple<int,int,int>,I> groups;
        for(auto&x:cells){
            auto at=[&](I a,I b){if(!b)return;int lo=W(T)*a/Q,hi=up(W(T)*b,Q);
                cn[x.c*stride+hi]+=x.m;ms[x.c*stride+lo]+=W(x.m)*b;};
            at(x.al,x.ah);at(x.bl,x.bh);at(x.cl,x.ch);at(x.dl,x.dh);
            groups[{x.c,int(W(UG)*x.ul/Q),int(up(W(UG)*x.uh,Q))}]+=x.m;
        }
        for(int j=0;j<nc;j++){
            W w=0,z=0;
            for(int i=T;i>=0;i--){W y=cn[j*stride+i];cn[j*stride+i]=w*Q;w+=y;}
            for(int i=0;i<=T;i++){z+=ms[j*stride+i];ms[j*stride+i]=z;}
        }
        for(int n1=0;n1<ns;n1++)tag[T*ns+n1]=Q;
        std::vector<W> C(ages*nc),M(ages*nc);
        std::vector<I> cu(ages*nc),mu(ages*nc);
        for(int i=T-1;i>=1;i--){
            for(int a=0;a<ages;a++)for(int j=0;j<nc;j++){
                C[a*nc+j]=cn[j*stride+i];M[a*nc+j]=ms[j*stride+i];
            }
            for(auto const& [key,w]:groups){
                auto [j,lo,hi]=key;
                int ci=std::min(T,i*UG/hi),mi=lo?std::min(T,(i*UG+lo-1)/lo):T;
                assert(ci>i&&mi>i);
                for(int a=0;a<ages;a++){
                    int n1=to[a*nc+j];
                    C[a*nc+j]+=W(w)*cnt[ci*ns+n1];
                    M[a*nc+j]+=W(w)*up(W(hi)*tag[mi*ns+n1],UG);
                }
            }
            for(int a=0;a<ages;a++)for(int j=0;j<nc;j++){
                cu[a*nc+j]=up(C[a*nc+j],mass[j]);mu[a*nc+j]=up(M[a*nc+j],mass[j]);
            }
            for(int s=0;s<ns;s++){
                W cx=0,mx=0;for(int j=0;j<nc;j++){I p=K[s*nc+j];cx+=W(p)*cu[row[s]*nc+j];mx+=W(p)*mu[row[s]*nc+j];}
                cnt[i*ns+s]=up(cx,sum[s]);tag[i*ns+s]=std::min(Q,up(mx,sum[s]));
            }
        }
    }
};
