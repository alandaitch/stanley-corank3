from cinco_pg3 import solve,B,LS,comp,proj2,fits,edgeflags,eqpair,VV
from itertools import product,combinations
from collections import Counter
from json import dumps
from pathlib import Path

def valido(sol,a,c,b):
    p,r=sol['p'],sol['r'];e,f=sol['e'],sol['f'];M=set(range(13))-set(B)-{p,r};W=8*b+a+c
    qg=lambda ell:len(ell&M)*b+int(p in ell)*a+int(r in ell)*c
    g=len(next(l&M for l in LS if {p,r}<=l));last=3-e-f
    V=[tuple(a if i==e else c if i==f else b*(8-g) for i in range(3))]
    for axis,other,vw,ow,seq in ((e,f,a,c,sol['inner'][0]),(f,e,c,a,sol['inner'][1])):
        xy=[i for i in range(3) if i!=axis]
        for cut in comp(seq):
            u=[0,0,0];u[axis]=vw;u[xy[0]]=(8-cut)*b;u[xy[1]]=cut*b;u[other]+=ow;V.append(u)
    for v in sol['widths']:V.append([x*b+(a if j==e else c if j==f else 0) for j,x in enumerate(v)])
    ok={}
    for j,seq in enumerate(sol['outer']):
        ary=[k*b+i*a+h*c for k,i,h in seq];C=comp(ary)
        if any(not fits(proj2(v,j),C,W) for v in V):return False
        for k in range(3):
            if j==k:continue
            G=qg(next(l for l in LS if {B[j],B[k]}<=l));z=ary[edgeflags(j,k)]
            if z<G:return False
            ok[j,k]=z==G
    return all(ok[j,k] or ok[k,j] for j,k in combinations(range(3),2))

def samples():
    lines=[(i,j,k) for i,j in ((0,1),(1,0),(1,1),(1,-1)) for k in range(-8,9)]
    sign={}
    for x,y in product(range(19),repeat=2):
        for u,v in ((2,1),(1,2),(6,7),(7,6)):
            a,c=8*x+u,8*y+v
            key=tuple((a*i+c*j-8*k)>0 for i,j,k in lines)
            sign.setdefault(key,(a,c,8))
    return list(sign.values())

if __name__=='__main__':
    import sys
    sols=[];samples_=samples()
    inputs=[tuple(map(int,s.split(','))) for s in sys.argv[1:]] or [(2,5),(2,9),(2,3)]
    for p,r in inputs:
        local=[];bad=[]
        for a,c,b in samples_:
            if any(valido(s,a,c,b) for s in local):continue
            ss=solve(p,r,a,c,b)
            if ss:local.append(ss)
            else:bad.append((a,c,b))
        print(p,r,'regiones',len(samples_),'testigos',len(local),'sin cubrir',len(bad),bad[:8],flush=True)
        sols+=local
    Path(__file__).with_suffix('.json').write_text(dumps(sols,separators=(',',':'))+'\n')
