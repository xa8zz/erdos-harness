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
        struct Group{int j;I lo,hi,w;};
        std::map<std::tuple<int,I,I>,I> gathered;
        for(auto&x:cells){
            auto at=[&](I a,I b){
                if(!b)return;
                int lo=W(T)*a/Q,hi=up(W(T)*b,Q);
                cn[x.c*stride+hi]+=x.m;ms[x.c*stride+lo]+=W(x.m)*b;
            };
            at(x.al,x.ah);at(x.bl,x.bh);at(x.cl,x.ch);at(x.dl,x.dh);
            I lo=x.ul,hi=x.uh;
            if(x.dh){
                lo=(lo*UG/Q)*Q/UG;
                hi=up(W(up(W(hi)*UG,Q))*Q,UG);
            }
            assert(hi&&hi<=Q/2);
            gathered[{x.c,lo,hi}]+=x.m;
        }
        std::vector<Group>groups;
        groups.reserve(gathered.size());
        for(auto [key,w]:gathered){
            auto [j,lo,hi]=key;
            groups.push_back({j,lo,hi,w});
        }
        for(int j=0;j<nc;j++){
            W w=0,z=0;
            for(int i=T;i>=0;i--){W y=cn[j*stride+i];cn[j*stride+i]=w*Q;w+=y;}
            for(int i=0;i<=T;i++){z+=ms[j*stride+i];ms[j*stride+i]=z;}
        }
        for(int s=0;s<ns;s++)tag[T*ns+s]=Q;
        for(int end=T;end>1;){
            int beg=(end+1)/2;
#ifdef _OPENMP
#pragma omp parallel
#endif
            {
                std::vector<W>C(ages*nc),M(ages*nc);
                std::vector<I>cu(ages*nc),mu(ages*nc);
#ifdef _OPENMP
#pragma omp for schedule(static)
#endif
                for(int i=beg;i<end;i++){
                    for(int a=0;a<ages;a++)for(int j=0;j<nc;j++){
                        C[a*nc+j]=cn[j*stride+i];M[a*nc+j]=ms[j*stride+i];
                    }
                    for(auto [j,lo,hi,w]:groups){
                        I q=I(i)*Q;
                        int ci=std::min<I>(T,q/hi),mi=lo?std::min<I>(T,(q+lo-1)/lo):T;
                        assert(ci>=end&&mi>=end);
                        for(int a=0;a<ages;a++){
                            int t=to[a*nc+j];
                            C[a*nc+j]+=W(w)*cnt[ci*ns+t];
                            M[a*nc+j]+=W(w)*up(W(hi)*tag[mi*ns+t],Q);
                        }
                    }
                    for(int a=0;a<ages;a++)for(int j=0;j<nc;j++){
                        cu[a*nc+j]=up(C[a*nc+j],mass[j]);mu[a*nc+j]=up(M[a*nc+j],mass[j]);
                    }
                    for(int s=0;s<ns;s++){
                        W cx=0,mx=0;
                        for(int j=0;j<nc;j++){
                            I p=K[s*nc+j];cx+=W(p)*cu[row[s]*nc+j];mx+=W(p)*mu[row[s]*nc+j];
                        }
                        cnt[i*ns+s]=up(cx,sum[s]);tag[i*ns+s]=std::min(Q,up(mx,sum[s]));
                    }
                }
            }
            end=beg;
        }
    }
};
