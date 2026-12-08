#define main first_chart_cli
#include "independent.cpp"
#undef main

int main(int argc,char**argv){
    const i dw=q/(argc>1?std::atol(argv[1]):2000);
    const i dx=q/(argc>2?std::atol(argv[2]):1000);
    const i cut=q/1000;
    const i clearance=argc>3?std::atol(argv[3]):0;
    const i tmaxa=cube(pt(106*q/100)).a,tmaxb=cube(pt(114*q/100)).a;
    i lowratio=2*out;
    std::puts("state,ordinary_down_E14,macro_down_E14,phi_upper_E7,ratio_down_E14,ordinary_cells,macro_cells");
    for(int j=0;j<100;j++){
        box u{j*q/200,(j+1)*q/200};
        i A=0,M=0,na=0,nm=0;
        for(i z=q/2000;z+dw<=82*q/100;z+=dw){
            box p=cube({z,z+dw}),om=one-p,odds=p/om,t=odds;
            i denom=q-p.a;
            box ut=u*t;
            if(t.b<=tmaxa && ut.b+clearance<=199*q/1000){
                box v=half-quarter*K*p/(one-(one-u)*p);
                if(v.a>=cut){
                    box y=half-(half+quarter*K-half*u)*p;
                    i br=croot(v.a,q);
                    A+=i(w(3)*dw*v.a*br*phibox(y).a/(w(q)*denom));
                    na++;
                }
            }
            for(i x=q/5;x+dx<=q;x+=dx){
                box R=one/box{x,x+dx},base=one+half*R,T=base*odds,U=u*T;
                if(T.b>tmaxb || U.b+clearance>199*q/1000)continue;
                if(w(R.a-clearance)*200<w(201)*(q+2*U.b) || R.b+U.b+clearance>999*q/200)continue;
                box d=one+R+U,n=d-pt(q/100);
                i k=n.a/q;
                if(k<2 || n.b/q!=k || n.a-k*q<clearance || (k+1)*q-n.b<clearance)continue;
                box chi=pt(k*q)/pt((1+k)*q);
                box tax=(one+chi)*K/d + chi*J/(one+U);
                box v=chi*quarter-eighth*T*tax;
                if(v.a<cut)continue;
                box y=v*d*om/base;
                i br=croot(v.a,q);
                M+=i(w(3)*dw*dx*v.a*br*phibox(y).a/(w(q)*denom*(x+dx)));
                nm++;
            }
        }
        i f=phibox(u).b,ratio=i(w(A+M)*q/f);
        lowratio=std::min(lowratio,ratio);
        std::printf("%d,%ld,%ld,%ld,%ld,%ld,%ld\n",j,A,M,f,ratio,na,nm);
    }
    std::fprintf(stderr,"second chart uniform cube compact and reciprocal ratio; v>=1/1000; minimum %ld/%ld\n",lowratio,out);
    return !(lowratio>out);
}
