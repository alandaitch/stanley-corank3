"""Ensaya el pegado simultáneo de una base parcial ponderada."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb
from random import Random
from pathlib import Path
import sys

anterior=Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'
sys.path.insert(0,str(anterior))
from obstaculo_peso import witness
from pesos import lines


def cubo(m,B,weights,rectas,comun=1,paredes_triples=False):
    # Los puntos especiales son m,...,m+B-1. E_i utiliza las dos coordenadas restantes.
    Q=frozenset(range(m))
    inducidas=[L&Q for L in rectas if len(L&Q)>=2]
    _,rows=witness(m,tuple(sorted(map(len,inducidas),reverse=True)))
    core={(x,y,z) for z,row in enumerate(rows) for cut in list(accumulate(row))[:-1]
          for x in range(sum(row)-cut) for y in range(cut)}
    core={(comun*x+i,comun*y+j,comun*z+k) for x,y,z in core
          for i,j,k in product(range(comun),repeat=3)}
    faces={}
    caras_unitarias={}
    gs={}
    for i in range(B):
        grupos=[L&Q for L in rectas if m+i in L and L&Q]
        rest=[k for k in range(3) if k!=i]
        # El primer grupo acota la primera coordenada, el último acota la segunda.
        first=last=None
        for coord,other in [(0,rest[1]),(1,rest[0])]:
            if other>=B:continue
            g=next(L&Q for L in rectas if {m+i,m+other}<=L)
            gs[tuple(sorted((i,other)))]=len(g)
            if g:
                if coord==0:first=g
                else:last=g
        order=([first] if first else [])+[g for g in grupos if g not in (first,last)]+([last] if last else [])
        assert sum(map(len,order))==m
        caras_unitarias[i]={(x,y) for cut in list(accumulate(map(len,order)))[:-1]
                            for x in range(m-cut) for y in range(cut)}
        faces[i]={(x,y) for cut in list(accumulate(map(len,order)))[:-1]
                  for x in range(comun*(m-cut)) for y in range(comun*cut)}
    if paredes_triples:
        d=m-3
        top={(x,y,d-x-y) for x in range(d+1) for y in range(d+1-x)}
        oblig={q for q in top if any(q[i]==0 and tuple(q[k] for k in range(3) if k!=i) not in E
                                    for i,E in caras_unitarias.items())}
        t=sum(len(L)==3 for L in inducidas)
        assert len(oblig)<=t
        color=lambda v:(v[0]+2*v[1])%3
        cl=min(range(3),key=lambda c:sum(color(v)==c for v in top)+sum(color(v)==c for v in oblig))
        reserva={u for u in top-oblig if color(u)==cl}
        for u in sorted(oblig):
            if color(u)!=cl:continue
            for k in range(3):
                if not u[k]:continue
                v=[x-(i==k) for i,x in enumerate(u)]
                opciones=[tuple(x+(i==j) for i,x in enumerate(v)) for j in range(3)]
                reserva.add(next(z for z in opciones if z not in oblig))
        disponibles=sorted(top-oblig-reserva)
        assert len(disponibles)>=t-len(oblig)
        borrados=oblig|set(disponibles[:t-len(oblig)])
        base={(x,y,z) for x in range(d+1) for y in range(d+1-x)
              for z in range(d+1-x-y)}-borrados
        core={(comun*x+i,comun*y+j,comun*z+k) for x,y,z in base
              for i,j,k in product(range(comun),repeat=3)}
    ideal=set()
    for n in range(4):
        for S in combinations(range(B),n):
            free=[k for k in range(3) if k not in S]
            if n==0:relative=core
            elif n==1:relative=faces[S[0]]
            elif n==2:relative=((t,) for t in range(comun*(m-gs[S])))
            else:relative=[()]
            for u in relative:
                for vs in product(*(range(weights[i]) for i in S)):
                    v=dict(zip(S,vs))
                    v.update({i:z+(weights[i] if i<B else 0) for i,z in zip(free,u)})
                    ideal.add(tuple(v[k] for k in range(3)))
    return ideal


def target(w,ls):
    n=sum(w);d=n-3
    h=Counter({0:1})
    for L in ls:h[n-sum(w[q] for q in L)]-=1
    for i,wi in enumerate(w):h[n-wi]+=sum(i in L for L in ls)-1
    return [sum(v*comb(r-i+2,2) for i,v in h.items() if i<=r) for r in range(d+1)]

def run():
    rng=Random(712916);checks=Counter()
    for m in range(4,15):
        for b in (1,2,3):
            for rep in range(4):
                blocks=[]
                if m>=5:blocks.append(frozenset(range(min(5,m-1))))
                for r in range(100):
                    size=rng.randint(3,min(6,m+b-1))
                    L=frozenset(rng.sample(range(m+b),size))
                    ns=sum(i>=m for i in L)
                    if ns>=3 or ns and size-ns>2:continue
                    if len(L&frozenset(range(m)))==m:continue
                    if all(len(L&prev)<=1 for prev in blocks):blocks.append(L)
                flats=lines(m+b,blocks)
                weights=[rng.randint(2,9) for _ in range(b)]
                comun=2 if rep==3 else 1
                ideal=cubo(m,b,weights,flats,comun);d=comun*m+sum(weights)-3
                counts=Counter(map(sum,ideal))
                assert [counts[k] for k in range(d+1)]==target([comun]*m+weights,flats)
                for v in ideal:
                    assert sum(v)==d or any(tuple(a+(k==i) for k,a in enumerate(v)) in ideal for i in range(3))
                    assert all(tuple(a-(k==i) for k,a in enumerate(v)) in ideal for i in range(3) if v[i])
                checks['casos']+=1;checks['monomios']+=len(ideal)
                checks['nucleos_dilatados']+=comun>1
                checks['rectas_dos_especiales_y_dos_unitarios']+=sum(len(L)==4 and sum(k>=m for k in L)==2 for L in flats)
    print(dict(checks))

if __name__=='__main__':run()
