"""Relaja cliques desde cuarenta y cinco pares y controla la capa superior por columnas."""
from collections import Counter,deque
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
from panales_genericos import lineas


def enumerar():
    tipos=[]
    for s in (3,4):
        for d in (0,1,2):
            u=s-d
            tipos.append(((comb(d,2),d*u,comb(u,2)),d+s))
    ini=(3,21,15,(0,)*4);cola=deque([ini]);vis={ini};res=set()
    while cola:
        z=cola.popleft();dd,du,uu,cs=z
        if cs[3]:res.add((cs[0]+du,cs[1]+dd,cs[2],cs[3]))
        for (a,b,c),m in tipos:
            if dd<a or du<b or uu<c:continue
            ds=list(cs);ds[m-3]+=1
            nz=(dd-a,du-b,uu-c,tuple(ds))
            if nz not in vis:vis.add(nz);cola.append(nz)
    return res,len(vis)


def histogramas_reales(rng):
    base=[frozenset((0,1,2,4)),frozenset((0,3,5,6))]
    P=list(range(10));D=set(P[:4]);todos=set(combinations(P,2))
    for _ in range(400):
        ls=base[:]
        for i in range(60):
            L=frozenset(rng.sample(P,rng.choice((3,4))))
            if all(len(l&L)<=1 for l in ls):ls.append(L)
        pares={p for L in ls for p in combinations(sorted(L),2)}
        ls += [frozenset(p) for p in todos-pares]
        masas=Counter(len(l)+len(D&l) for l in ls);assert masas[7]==1 and masas[6]>0
        yield tuple(masas[i] for i in range(3,7))
    for _ in range(80):
        # Dos rectas racionales comparten la clase doble cero.
        pts=[(0,0),(1,0),(2,0),(0,1),(3,0),(0,2),(0,3)]
        while len(pts)<10:
            x=(rng.randrange(1,15),rng.randrange(1,15))
            if x not in pts:pts.append(x)
        ls=lineas(pts);assert max(map(len,ls))<=4
        masas=Counter(len(l)+len(D&l) for l in ls)
        yield tuple(masas[j] for j in range(3,7))


def main():
    res,num=enumerar();check=set();vol=0
    f=Path(__file__).resolve().parents[1]/'raiz/diez_cuatro_todos_ideales.dat'
    for lin in f.read_text().splitlines():
        a,b=lin.split('|');j,k,K,e,c,*ms=map(int,a.split()[1:])
        assert (j,k,K)==(4,7,7) and len(ms)==4 and tuple(ms) not in check
        check.add(tuple(ms));top=[tuple(map(int,t.split(','))) for t in b.split()]
        assert all(sum(v)==11 and min(v)>=0 for v in top) and len(set(top))==len(top)
        obs=Counter()
        for x in range(12):
            for y in range(12-x):
                z=max((c for a,b,c in top if a>=x and b>=y),default=-1)
                obs.update(range(x+y,x+y+z+1))
        for d in range(12):
            h=comb(d+2,2)-sum(n*comb(d-14+s+2,2) for s,n in [(7,1),*enumerate(ms,3)] if d>=14-s)
            assert obs[d]==h
        vol+=sum(obs.values())
    assert check==res
    hits=list(histogramas_reales(Random(86113)));assert all(t in res for t in hits)
    print('estados de relajación',num,'histogramas e ideales',len(res),'monomios',vol,
          'espacios genuinos',len(hits),'racionales',80,'perfiles observados',len(set(hits)))


if __name__=='__main__':main()
