struct FreeProbe{
    const double*a;int n;double best;
    double cont(int j,double t){
        while(j<n&&a[j]*(n-j+1)>t)t-=a[j++];
        if(t<=0)return 0;
        double p=t/(n-j+1),z=p;for(;j<n;j++)z*=p/a[j];return z;
    }
    void walk(int j,double t,double p){
        if(j==n){best=std::max(best,t*p);return;}
        if(j+1==n){double m=std::max(1.,std::floor(t/(2*a[j])));for(double z:{m,m+1})best=std::max(best,p*z*(t-z*a[j]));return;}
        double rem=0;for(int k=j+1;k<n;k++)rem+=a[k];
        int lim=std::min(2000,int(std::min(10000.,(t-rem)/a[j]+1e-9)));
        for(int k=1;k<=lim;k++){
            double c=t-k*a[j],b=p*k*cont(j+1,c);if(b>best*(1+1e-9))walk(j+1,c,p*k);
            else if(k*a[j]>=t/(n-j+1))break;
        }
    }
    double calc(const double*x,int m,double z){
        a=x;n=m;if(!n)return 1;double b=cont(0,1);
        if(z/b<1e-6)return b;
        best=0;walk(0,1,1);return std::max(best,1e-12);
    }
};

double lookahead_loss(const std::vector<H>&cells,const std::array<int,9>&w,int k){
    std::array<double,32>a{},b{};int n=0;double z=1,l=0;FreeProbe cap;Pack pk;
    for(int j=0;j<k;j++){auto&h=cells[w[j]];for(int h0=0;h0<h.r;h0++)a[n++]=z*h.a[h0];z*=h.u;}
    int p=(1<<cells[w[0]].r)-1;
    for(int s=0;s<(1<<n);s++)if((s&p)!=p){
        int m=0;for(int j=0;j<n;j++)if((s>>j)&1)b[m++]=a[j];
        if(m)l+=std::log1p(pk.solve(b.data(),m).first);
        l+=std::log1p(z/cap.calc(b.data(),m,z));
    }
    return l;
}
