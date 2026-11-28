"""Verificación de los testigos cúbicos sin dependencias externas."""
from itertools import combinations,permutations,accumulate,product
from pathlib import Path
from json import loads
from fractions import Fraction
from collections import Counter
from rev_pg_bandas import proj
from nbc import href

ls=proj();B=(0,1,4)
def listo(w):
    p=w['p'];A=set(range(13))-set(B)-{p};Q=sorted(A);P=A|{p}
    qu=[{Q.index(i) for i in l&A} for l in ls if len(l&A)>1]
    gamma=set().union(*(set(product(*(range(k) for k in r))) for r in w['anchos']))
    hh=Counter(map(sum,gamma));assert [hh[i] for i in range(7)]==href(qu,[1]*9)
    partes=[len(l&A) for l in ls if p in l and l&A]
    assert sorted(partes)==sorted(w['grupos'])
    cuts=list(accumulate(w['grupos']))[:-1];tau=w['vert']
    for r in w['anchos']:
        x,y=[x for j,x in enumerate(r) if j!=tau]
        assert any(y<=c<=9-x for c in cuts)
    for i in range(3):
        L=[(len(l&A),int(p in l)) for l in ls if B[i] in l and l&P]
        assert sorted(L)==sorted(map(tuple,w['paredes'][i]))
    return True

def valido(w,r):
    p=w['p'];A=set(range(13))-set(B)-{p};Q=sorted(A);a=r.numerator;b=r.denominator;tau=w['vert'];W=9*b+a
    cut=list(accumulate(w['grupos']))[:-1];G=[]
    for c in cut:
        v=[(9-c)*b,c*b];v.insert(tau,a);G.append(v)
    for rr in w['anchos']:G.append([k*b+a*int(j==tau) for j,k in enumerate(rr)])
    tips={}
    for i in range(3):
        axes=[j for j in range(3) if j!=i]
        seq=[x*b+y*a for x,y in w['paredes'][i]];C=list(accumulate(seq))[:-1]
        if any(not any(v[axes[1]]<=c<=W-v[axes[0]] for c in C) for v in G):return False
        for j in axes:
            L=next(l for l in ls if B[i] in l and B[j] in l)
            target=len(L&A)*b+int(p in L)*a
            edge=seq[-1] if j==axes[0] else seq[0]
            if edge<target:return False
            tips[i,j]=edge==target
    return all(tips[i,j] or tips[j,i] for i,j in combinations(range(3),2))

if __name__=='__main__':
    s=loads(Path(__file__).with_name('cuatro_pg3.json').read_text())
    # Quitamos repeticiones de la misma plantilla encontradas en cámaras contiguas.
    rec={repr({k:v for k,v in x.items() if k!='r'}):x for x in s};checks=0
    for x in rec.values():assert listo(x)
    for p in (2,8):
        for j in range(1,23):
            r=Fraction(j,2);assert any(valido(w,r) for w in rec.values() if w['p']==p)
            checks+=1
    print('plantillas distintas',len(rec),'verificaciones de cámara/frontera',checks)
