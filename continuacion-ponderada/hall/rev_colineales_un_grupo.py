"""Comprueba la inclusión de cada maximal al agregar las clases colineales."""
from pathlib import Path
import sys
from itertools import combinations,accumulate,permutations
from collections import Counter
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from obstaculo_peso import witness
from dos_pesos_mixtos import lineas_completas,hgeo
from rev_nucleo_comun import volumeboxes

def run(r,kind):
    n=r.randrange(7,20);m=r.randrange(3,9);k=r.randrange(0,5)
    if kind in (2,3):k=r.randrange(2)
    if kind==3:n=1
    E=list(range(n+k,n+k+m));L=set(range(n,n+k+m));F=set(range(n+k));U=set(range(n))
    b=r.choice((1,2,3));singleton=kind==1
    w=[b]*(n+k)+[r.randrange(1 if singleton else b,3*b+3) for p in E];longs=[];used=set()
    def add(S):
        es=set(combinations(sorted(S),2))
        if not used.isdisjoint(es):return False
        if len(S)>2:longs.append(tuple(S));used.update(es)
        return True
    assert add(L);rare=0
    if kind in (2,3):
        if len(F)>2:assert add(F)
        if not k and kind==2 and r.randrange(2):
            longs.remove(tuple(F));used-=set(combinations(sorted(F),2));assert add(F|{E[0]})
    else:
        for p in E:
            opts=list(combinations(U,r.randint(3,min(n,6))));r.shuffle(opts)
            for cand in opts:
                if add(set(cand)|{p}):break
            if not singleton:
                opts=list(combinations(U,2));r.shuffle(opts)
                for cand in opts:
                    if r.randrange(3)==0:add(set(cand)|{p})
        cs=list(combinations(F,3));r.shuffle(cs)
        for tri in cs:
            if r.randrange(8)==0:add(tri)
    lines=lineas_completas(n+k+m,longs)
    Q=[l&F for l in lines if len(l&F)>1]
    outside={p:sorted([len(l&U) for l in lines if p in l and l&U],reverse=True) for p in E}
    assert all(sorted(z)[-2:-1] in ([],[1],[2]) for z in outside.values())
    order=sorted(E,key=lambda p:-outside[p][0]);w[order[-1]]=r.randrange(1,3*b+2)
    mass=sum(w[p] for p in F)
    if len(F)<3 or any(F<=l for l in lines):boxes=[]
    else:
        sizes=tuple(sorted((len(l) for l in Q),reverse=True));_,rows=witness(len(F),sizes)
        seed=[]
        for z,word in enumerate(rows,1):
            T=sum(word);seed.extend((T-P,P,z) for P in list(accumulate(word))[:-1])
        first=outside[order[0]][0]
        for a in permutations(range(3)):
            boxes=[tuple(b*v[i] for i in a) for v in seed]
            if max(v[2] for v in boxes)<=mass-b*first and max(v[0] for v in boxes)<=mass-k*b:break
        else:raise AssertionError((n,m,k,sizes,first))
        assert volumeboxes(boxes,mass)==hgeo(Q,[b]*len(F))
    alive=F.copy();count=0
    for p in order:
        raw=outside[p];parts=[v*b for v in raw[1:]];r.shuffle(parts)
        on=sum(w[j] for j in alive&L);parts=([on] if on else [])+parts+[raw[0]*b]
        actual=sorted(sum(w[v] for v in l&alive) for l in lines if p in l and l&alive)
        assert sorted(parts)==actual
        cuts=list(accumulate(parts))[:-1]
        assert all(any(Z<=c<=mass-X for c in cuts) for X,_,Z in boxes)
        boxes=[(X,Y+w[p],Z) for X,Y,Z in boxes]+[(mass-c,w[p],c) for c in cuts]
        count+=bool(cuts);mass+=w[p];alive.add(p)
    assert len(boxes)>0;h=volumeboxes(boxes,mass);assert h==hgeo(lines,w)
    return dict(geometrias=1,incorporaciones=m,monomios=sum(h),sin_grupo_L=int(k==0),colineal=int(kind>=2),
                al_menos_dos_grandes=sum(v[0]>=3 for v in outside.values())>=2,
                menores_que_el_fondo=sum(w[p]<b for p in E))

def main():
    rr=Random(51824);st=Counter()
    for i in range(200):st.update(run(rr,i%4))
    print(dict(st))
if __name__=='__main__':main()
