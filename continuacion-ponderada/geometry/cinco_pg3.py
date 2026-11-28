"""Ensayo del ensamblado de dos cubos para cinco pesos libres sobre PG(2,3)."""
from itertools import product,permutations,combinations,accumulate
from functools import cache
from collections import Counter
from nbc import href
from rev_pg_bandas import proj
import z3
LS=proj();B=(0,1,4);VV=[(i+1,j+1,6-i-j) for i in range(6) for j in range(6-i)]
@cache
def nc(mask,H):
    allowed=[(a,v) for a,v in enumerate(VV) if mask>>a&1]
    if len(allowed)<H[-1]:return ()
    bs=[z3.Bool('q%d'%a) for a,v in allowed];solver=z3.Solver()
    for d,ht in enumerate(H):
        out=[]
        for i in range(d+1):
            for j in range(d-i+1):
                xyz=(i,j,d-i-j)
                dom=[c for (_,v),c in zip(allowed,bs) if all(t<z for t,z in zip(xyz,v))]
                if dom:out.append(z3.Or(*dom))
        if len(out)<ht:return ()
        solver.add(z3.PbEq([(b,1) for b in out],ht))
    if solver.check()!=z3.sat:return ()
    mod=solver.model();return tuple(v for (_,v),b in zip(allowed,bs) if z3.is_true(mod[b]))
def fits(x,C,W):return any(x[1]<=c<=W-x[0] for c in C)
def comp(r):return tuple(accumulate(r))[:-1]
def proj2(v,e):return tuple(x for j,x in enumerate(v) if j!=e)
def edgeflags(e,j):return 0 if j==max(k for k in range(3) if k!=e) else -1
def eqpair(outer):
    return all(outer[i][2][edgeflags(i,j)] or outer[j][2][edgeflags(j,i)] for i,j in combinations(range(3),2))
def solve(p,r,a,c,b):
    P=(p,r);M=set(range(13))-set(B)-set(P);Q=M|set(P);Mord=sorted(M);W=8*b+a+c
    mass=lambda u:u[0]*b+u[1]*a+u[2]*c
    typ=lambda g:(len(g&M),int(p in g),int(r in g))
    im={p:a,r:c}
    rel=[{Mord.index(x) for x in l&M} for l in LS if len(l&M)>=2]
    H=tuple(href(rel,[1]*8));gpr=len(next(l&M for l in LS if {p,r}<=l))
    inner=[]
    for k in P:
        ints=[len(l&M) for l in LS if k in l and l&M]
        inner.append(set(permutations(ints)))
    outer=[]
    for i in range(3):
        U=B[i];sq=[typ(l&Q) for l in LS if U in l and l&Q]
        F,T=[mass(typ(next(l&Q for l in LS if U in l and B[j] in l))) for j in sorted(set(range(3))-{i},reverse=True)]
        opts=[]
        for ord in set(permutations(sq)):
            vs=list(map(mass,ord));e1,e2=vs[0],vs[-1]
            if e1>=F and e2>=T:opts.append((ord,comp(vs),(e1==F,e2==T)))
        outer.append(opts)
    for e,f in permutations(range(3),2):
        last=3-e-f
        ng=tuple((a if i==e else c if i==f else b*(8-gpr)) for i in range(3))
        cap=[tuple(b*xi+(a if i==e else c if i==f else 0) for i,xi in enumerate(v)) for v in VV]
        oo=[]
        for i,opt in enumerate(outer):
            oc=[]
            for seq,C,x in opt:
                if fits(proj2(ng,i),C,W):
                    m=sum(1<<j for j,v in enumerate(cap) if fits(proj2(v,i),C,W))
                    if m.bit_count()>=H[-1]:oc.append((seq,C,x,m))
            oo.append(oc)
        if not all(oo):continue
        ins=[]
        for k,axis,other in ((p,e,f),(r,f,e)):
            X=[]
            for seq in inner[P.index(k)]:
                g=seq[edgeflags(axis,other)]
                if g<gpr:continue
                C=comp(seq);mask=sum(1<<j for j,v in enumerate(VV) if fits(proj2(v,axis),C,8))
                lows=[]
                rem=[j for j in range(3) if j!=axis]
                for cut in C:
                    v=[0,0,0];v[axis]=im[k];v[rem[0]]=(8-cut)*b;v[rem[1]]=cut*b;v[other]+=im[P[1-P.index(k)]]
                    lows.append(tuple(v))
                X.append((seq,g==gpr,mask,lows))
            ins.append(X)
        for pa,pb in product(*ins):
            if not(pa[1] or pb[1]):continue
            m=pa[2]&pb[2]
            if m.bit_count()<H[-1]:continue
            lows=pa[3]+pb[3]
            OO=[[x for x in os if all(fits(proj2(v,j),x[1],W) for v in lows)] for j,os in enumerate(oo)]
            for z in product(*OO):
                if not eqpair(z):continue
                sel=m&z[0][3]&z[1][3]&z[2][3]
                cs=nc(sel,H)
                if cs:return {'p':p,'r':r,'t':(a,c,b),'e':e,'f':f,'inner':(pa[0],pb[0]),'outer':[o[0] for o in z],'widths':cs}
    return None
if __name__=='__main__':
    import sys
    if len(sys.argv)>1:
        p,r,a,c,b=map(int,sys.argv[1:]);print(solve(p,r,a,c,b))
    else:
        for p,r in combinations((2,3,5,6,7,8,9,10,11,12),2):
            z=solve(p,r,4,7,2);print(p,r,'sí' if z else 'no',flush=True)
