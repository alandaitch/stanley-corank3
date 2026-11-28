"""Certifica las plantillas para cuatro puntos libres y sus paredes en todo el semieje."""
from itertools import product,combinations,accumulate
from collections import Counter
from pathlib import Path
import json,z3


def incidencia():
    P=sorted(x for x in product(range(3),repeat=3) if any(x) and next(v for v in x if v)==1)
    R=set()
    for i,j in combinations(range(13),2):
        u,v=P[i],P[j];c=[(u[t-2]*v[t-1]-u[t-1]*v[t-2])%3 for t in range(3)]
        R.add(frozenset(k for k,w in enumerate(P) if sum(a*b for a,b in zip(c,w))%3==0))
    return R


def href(L,M):
    d=len(M)-3
    f=Counter()
    for k in range(d+1):
        for removed in combinations(M,k):
            if not any(M-set(removed)<=l for l in L):f[k]+=1
    from math import comb
    return [sum((-1)**(j-i)*comb(d-i,j-i)*f[i] for i in range(j+1)) for j in range(d+1)]


def entra(u,gr):
    n=sum(gr);return z3.Or(*[z3.And(u[0]<=n-c,u[1]<=c) for c in list(accumulate(gr))[:-1]])


def main():
    L=incidencia();B=(0,1,4);r=z3.Real('r')
    src=Path(__file__).resolve().parent.parent/'geometry'/'cuatro_pg3.json'
    data=json.loads(src.read_text())
    for p in (2,8):
        M=set(range(13))-set(B)-{p};Q=M|{p}
        g0=sorted(len(l&M) for l in L if p in l and l&M)
        h0=href(L,M);good=[];seen=set();counts=0
        for model in data:
            if model['p']!=p:continue
            key=repr((model['grupos'],model['paredes'],model['anchos'],model['vert']))
            if key in seen:continue
            seen.add(key);v=model['vert'];zs=model['anchos'];gp=model['grupos']
            assert sorted(gp)==g0 and all(sum(u)==9 and min(u)>0 for u in zs)
            I=set().union(*(set(product(*(range(j) for j in u))) for u in zs))
            hv=Counter(map(sum,I));assert [hv[i] for i in range(7)]==h0
            conditions=[]
            for u in zs:assert z3.is_true(z3.simplify(entra([u[j] for j in range(3) if j!=v],gp)))
            corners=[]
            for c in list(accumulate(gp))[:-1]:
                co=[9-c,c];co.insert(v,r);corners.append(co)
            for u in zs:corners.append([u[j]+(r if j==v else 0) for j in range(3)])
            leg={}
            for i,k in enumerate(B):
                axes=[x for x in range(3) if x!=i]
                original=sorted((len(l&M),int(p in l)) for l in L if k in l and l&Q)
                descriptor=model['paredes'][i];assert sorted(map(tuple,descriptor))==original
                gr=[n+t*r for n,t in descriptor]
                for u in corners:conditions.append(entra([u[j] for j in axes],gr))
                for j in axes:
                    rem=3-i-j
                    leg[i,j]=gr[0] if rem==axes[0] else gr[-1]
            for i,j in combinations(range(3),2):
                line=next(l for l in L if B[i] in l and B[j] in l)
                g=len(line&M)+(r if p in line else 0)
                conditions.extend((leg[i,j]>=g,leg[j,i]>=g,z3.Or(leg[i,j]==g,leg[j,i]==g)))
            good.append(z3.And(*conditions))
        s=z3.SolverFor('QF_LRA');s.add(r>0,z3.Not(z3.Or(*good)))
        assert s.check()==z3.unsat
        print('p',p,'certificados distintos',len(good),'h interno',h0,'cociente positivo sin cubrir',s.check())


if __name__=='__main__':main()
