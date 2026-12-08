struct DegreeCaps{
    std::vector<std::vector<I>>moments;
    DegreeCaps(int m,int ns,int nc,const std::vector<Cell>&cells,const std::vector<I>&mass,
               const std::vector<I>&K,const std::vector<I>&sum,const std::vector<int>&row,const std::vector<int>&to):
        moments(m+1,std::vector<I>(ns,Q)){
        for(int k=2;k<=m;k++){
            std::vector<W>raw(nc*(k+1));std::vector<I>coef(raw.size());
            for(const auto&x:cells){
                int r=x.dh?4:x.ch?3:x.bh?2:1;std::array<I,4>a{x.ah,x.bh,x.ch,x.dh};
                I u[7]={Q};for(int t=1;t<=k;t++)u[t]=up(W(u[t-1])*x.uh,Q);
                for(int mask=0;mask<(1<<r);mask++){
                    int p=__builtin_popcount(unsigned(mask));I prod[5]={Q};int q=0;
                    for(int j=r-1;j>=0;j--)if((mask>>j)&1){prod[q+1]=up(W(prod[q])*a[j],Q);q++;}
                    for(int t=0;t<=k;t++)if(k<m?p==k-t:p>=k-t)
                        raw[x.c*(k+1)+t]+=W(x.m)*up(W(prod[k-t])*u[t],Q);
                }
            }
            for(int j=0;j<nc;j++)for(int t=0;t<=k;t++)coef[j*(k+1)+t]=up(raw[j*(k+1)+t],mass[j]);
            std::vector<I>next(ns);auto&cur=moments[k];std::fill(cur.begin(),cur.end(),16*Q);
            for(int it=0;it<65;it++){
                for(int s=0;s<ns;s++){
                    W v=0;
                    for(int j=0;j<nc;j++){
                        int n=to[row[s]*nc+j];W z=0;
                        for(int t=0;t<=k;t++)z+=W(coef[j*(k+1)+t])*moments[t][n];
                        v+=W(K[s*nc+j])*up(z,Q);
                    }
                    next[s]=up(v,sum[s]);assert(next[s]<=cur[s]);
                }
                cur.swap(next);
            }
        }
    }
    I cap(int k,int n,I v,I b)const{
        I z=moments[k][n];for(int i=0;i<k;i++)z=up(W(k)*z*v,Q);
        return up(z,std::max(I(1),b));
    }
};
