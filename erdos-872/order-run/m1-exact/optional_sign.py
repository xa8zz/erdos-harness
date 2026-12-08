"""Tilt M3's exact optional-block minorant by an additional rational gain."""

from pathlib import Path
from subprocess import check_call, check_output
from sys import argv
from tempfile import TemporaryDirectory


def replace(src, old, new):
    assert src.count(old)==1, old
    return src.replace(old,new)


def main(j, den, shifted=False):
    assert 0<j<den and den<=10**8
    key = "470630c:erdos-872/order-run/m3-lower/check_two_block.cpp"
    src = check_output(["git","show",key],text=True)
    if shifted:
        src = replace(src,"Kr = 1350000","Kr = 1210000")
        src = replace(src,"(S+2*UT)","(S+UT)")
        src = replace(src,"if(v<=0) continue;\n            I d=", """
            I unsafe_s = U(r)*S < U(dh(S+R+UT,2008000)+(UT+1)/2+1000)*S;
            I unsafe_r = S < dh(S+UT,1200000)+(UT+1)/2+1000;
            v -= up(U(T)*(unsafe_s*c+unsafe_r*cr),48*S);
            if(v<=0) continue;
            I d=""")
    src = replace(src, "I ordinary(I l,I h) {", f"""
I extra(I total,I w,I v,I d){{
    U a=U(d)*S*S*S,b=U(v)*w*w*w;
    I q=0;
    while(b<a) {{b*=2;++q;}}
    I n=10LL*{den}-7LL*{j}*q;
    return n<=0 ? 0 : down(U(total)*n,10LL*{den});
}}
I ordinary(I l,I h) {{""")
    for x,d in [
        ("down(U(3)*DW*v*rho*fmin(y,Y),Scale)", "S+T"),
        ("down(U(3)*DW*DR*v*rho*fmin(y,Y),U(Scale)*R)", "D"),
    ]:
        src = replace(src,"ans+="+x+";","ans+=extra("+x+",w,v,"+d+");")
    with TemporaryDirectory() as td:
        cpp,exe = Path(td)/"tilt.cpp",Path(td)/"tilt"
        cpp.write_text(src)
        check_call(["g++","-O3","-Wall","-Wextra","-Werror","-std=c++20",str(cpp),"-o",str(exe)])
        return check_output([str(exe)],text=True).strip()


if __name__ == "__main__":
    j,d = (map(int,argv[1:3]) if len(argv)>1 else (1,1000))
    shifted = argv[3:]==["shifted"]
    print("gain",f"1/3+{j}/{d}:",main(j,d,shifted))
