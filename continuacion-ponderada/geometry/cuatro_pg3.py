"""Busca plantillas cúbicas para cuatro clases libres y nueve clases de peso común."""
from itertools import combinations,permutations,product,accumulate
from functools import cache
from fractions import Fraction
from pathlib import Path
import json
import z3
from nbc import href
from rev_pg_bandas import proj

LS=proj();B=(0,1,4)
V=list((x+1,y+1,7-x-y) for x in range(7) for y in range(7-x)) # anchos, suma 9
def pack(pro):
    return list(dict.fromkeys(tuple(z) for z in pro))

def opt(gr):
    return pack(permutations(gr))

def entra(p,cut,w):return any(p[1]<=c<=w-p[0] for c in cut)

def insertar(u,j,a):
    x=list(u);x.insert(j,a);return tuple(x)

@cache
def nucleo(mask,h):
    allowed=[j for j in range(len(V)) if mask>>j&1]
    if len(allowed)<h[-1]:return False
    S=z3.Solver()
    a=[z3.Bool('p%d'%j) for j in allowed]
    for d,count in enumerate(h):
        groups=[]
        for x in range(d+1):
            for y in range(d-x+1):
                v=(x,y,d-x-y)
                idx=[a[t] for t,k in enumerate(allowed) if all(r<s for r,s in zip(v,V[k]))]
                if idx:groups.append(z3.Or(*idx))
        if len(groups)<count:return False
        S.add(z3.PbEq([(c,1) for c in groups],count))
    if S.check()!=z3.sat:return False
    m=S.model()
    return tuple(V[k] for t,k in enumerate(allowed) if z3.is_true(m[a[t]]))

def solve(p,r):
    M=set(range(13))-set(B)-{p};qset=M|{p};w=r.numerator;b=r.denominator;W=9*b+w
    lab=sorted(M)
    ls=[{lab.index(v) for v in l&M} for l in LS if len(l&M)>=2]
    h=tuple(href(ls,[1]*9))
    gp=opt([len(l&M) for l in LS if p in l and l&M])
    outer=[]
    for i,pt in enumerate(B):
        groups=[l&qset for l in LS if pt in l and l&qset]
        weight=lambda g:len(g&M)*b+int(p in g)*w
        axes=[k for k in range(3) if k!=i]
        F=next(l&qset for l in LS if pt in l and B[axes[1]] in l)
        T=next(l&qset for l in LS if pt in l and B[axes[0]] in l)
        opts={tuple((len(g&M),int(p in g)) for g in perm) for perm in permutations(groups) if weight(perm[0])>=weight(F) and weight(perm[-1])>=weight(T)}
        opts=sorted(opts)
        out=[]
        for ordr in opts:
            mats=[a*b+c*w for a,c in ordr]
            out.append((ordr,tuple(accumulate(mats))[:-1],mats[0]==weight(F),mats[-1]==weight(T)))
        outer.append(out)
    for vert in range(3):
        for gseq in gp:
            cut=tuple(accumulate(gseq))[:-1]
            lo=[insertar((b*(9-c),b*c),vert,w) for c in cut]
            gm=sum(1<<j for j,v in enumerate(V) if entra(tuple(x for k,x in enumerate(v) if k!=vert),cut,9))
            cap=[]
            for v in V:cap.append(tuple(b*z+(w if k==vert else 0) for k,z in enumerate(v)))
            Elist=[]
            for eje,opts in enumerate(outer):
                par=[k for k in range(3) if k!=eje]
                keep=[]
                for c,cuts,prim,ult in opts:
                    if all(entra((v[par[0]],v[par[1]]),cuts,W) for v in lo):
                        m=sum(1<<j for j,v in enumerate(cap) if entra((v[par[0]],v[par[1]]),cuts,W))
                        keep.append((c,m,prim,ult))
                Elist.append(keep)
            for es in product(*Elist):
                if not all(es[i][2+(j==next(k for k in range(3) if k!=i))] or es[j][2+(i==next(k for k in range(3) if k!=j))] for i,j in combinations(range(3),2)):continue
                mask=gm
                for _,m,_,_ in es:mask&=m
                sol=nucleo(mask,h)
                if sol:return {'p':p,'r':str(r),'vert':vert,'grupos':gseq,'paredes':[e[0] for e in es],'anchos':sol}
    return None

if __name__=='__main__':
    result=[]
    for p in (2,8):
        for i in range(11):
            r=Fraction(2*i+1,2)
            sol=solve(p,r)
            print('p',p,'r',r,'sí' if sol else 'no',flush=True)
            if sol:result.append(sol)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
