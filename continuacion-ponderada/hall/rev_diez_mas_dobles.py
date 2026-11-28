"""Enumeración por sustituciones de parejas etiquetadas y cierre plano de las cajas."""
import gzip
from collections import Counter,deque
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
from sys import argv
from panales_genericos import lineas


def clave(n,d,K,cuentas):
    ms=list(cuentas)
    while ms and not ms[-1]:ms.pop()
    return (len(ms),n+d-K,K,0,0,*ms)


def inventario(d):
    n=10;dob=set(range(d));pares=list(combinations(range(10),2))
    cuenta=lambda T:len(T)+len(set(T)&dob)
    res=set();nodos=0
    for P in [set([0,1,2,d]),set(range(4))]:
        K=cuenta(P);C=Counter(len(set(e)&dob) for e in pares if not set(e)<=P)
        ops=set()
        for l in (3,4):
            for E in combinations(range(10),l):
                if cuenta(E)>K or len(set(E)&P)>1:continue
                p=Counter(len(set(e)&dob) for e in combinations(E,2))
                ops.add((p[2],p[1],p[0],cuenta(E)))
        z0=(C[2],C[1],C[0],(0,)*(K-2));vis={z0};en=deque([z0])
        while en:
            dd,du,uu,z=en.popleft()
            zz=list(z);zz[0]+=du;zz[1]+=dd;res.add(clave(n,d,K,zz))
            for a,b,c,m in ops:
                if a>dd or b>du or c>uu:continue
                v=list(z);v[m-3]+=1
                info=(dd-a,du-b,uu-c,tuple(v))
                if info not in vis:en.append(info);vis.add(info)
        nodos+=len(vis)
    return res,nodos


def ideal(k,f):
    _,small,K,e,c,*resto=k;W=small+K;top=W-3
    H=[[-1]*(top+2) for i in range(top+2)]
    for t in f.split():
        i,j,z=map(int,t.split(','));assert i+j+z==top and min(i,j,z)>=0 and H[i][j]==-1;H[i][j]=z
    obs=Counter()
    for i in reversed(range(top+1)):
        for j in reversed(range(top+1-i)):
            z=H[i][j]=max(H[i][j],H[i+1][j],H[i][j+1])
            obs.update(range(i+j,i+j+z+1))
    for g in range(top+1):
        perdida=sum(v*comb(g-W+s+2,2) for s,v in [(K,1),*enumerate(resto,3)] if g>=W-s)
        assert obs[g]==comb(g+2,2)-perdida
    return sum(obs.values())


def muestras(d,rng):
    R=set(range(10));dob=set(range(d))
    for it in range(250):
        P={0,1,2,d} if it%2 else {0,1,2,3};ls=[P]
        for _ in range(65):
            e=set(rng.sample(range(10),rng.choice((3,4))))
            if len(e)+len(e&dob)>len(P)+len(P&dob):continue
            if all(len(e&l)<=1 for l in ls):ls.append(e)
        cub={p for e in ls for p in combinations(sorted(e),2)}
        ls += [set(e) for e in combinations(R,2) if e not in cub]
        K=len(P)+len(P&dob);ss=Counter(len(l)+len(l&dob) for l in ls[1:])
        yield clave(10,d,K,[ss[m] for m in range(3,K+1)])


def leer(p):
    if p.exists():return p.read_text().splitlines()
    with gzip.open(str(p)+'.gz','rt') as h:return h.read().splitlines()


def main():
    r=Path(__file__).resolve().parents[1]/'raiz';rng=Random(859537)
    for d in map(int,argv[1:] or range(5,10)):
        I,num=inventario(d);vs=set();mon=0
        filas=leer(r/f'diez_binario_{d}_cert.dat')
        if d in (8,9) and any(l.startswith('f ') for l in filas):
            extra='diez_ocho_extra.dat' if d==8 else 'diez_nueve_extra.dat'
            filas=[l for l in filas if not l.startswith('f ')]+leer(r/extra)
        for l in filas:
            p,pts=l.split('|');k=tuple(map(int,p.split()[1:]))
            assert k not in vs
            vs.add(k);mon+=ideal(k,pts)
        assert vs==I
        obs=list(muestras(d,rng));assert all(h in I for h in obs)
        print('dobles',d,'estados BFS',num,'perfiles e ideales',len(I),'monomios',mon,
              'espacios efectivos',len(obs),'perfiles observados',len(set(obs)),flush=True)


if __name__=='__main__':main()
