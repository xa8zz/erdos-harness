from run import *


if __name__=="__main__":
    p=P/"tail.in"
    prep_tail(1440,6,24000,240,120,11,50000,10,p)
    for mode,name in ((0,"tail-direct-11-1440-240-120-24000-10"),(2,"tail-extended")):
        with p.open() as data:
            res=run([P/"tail",str(mode)],stdin=data,capture_output=True,text=True,check=True)
        (P/(name+".out")).write_text(res.stdout)
        if mode:(P/(name+".log")).write_text(res.stderr)
