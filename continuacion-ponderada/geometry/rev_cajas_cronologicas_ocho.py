"""Composición efectiva de las celdas, los offsets y las dos rondas fijadas."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from pathlib import Path
import numpy as np
from rev_bloqueadores_y_proyecciones import plane
from rev_cronologia_cotas import trace
from rev_cronologia_acoplada import extended
from particion_por_testigos import model,Incidence
from cajas_con_cronologia import scenarios,project

class Singleton(Incidence):
    def upper(self,c):
        if (self.A@self.x>self.b).any() or (self.x>self.caps).any():
            assert not c.any()
            return -1
        return int(c@self.x)

def one(N,lines,marked,stat,known):
    D=sorted(marked);units=set(N)-set(D);V=len(units);mass=lambda L:len(L)+len(L&marked)
    large=sorted(lines,key=mass,reverse=True);A,B=large[:2];J=mass(B)-2;K=mass(A);k=V+6-K
    if J!=8:return
    pure=[l for l in lines if not l&marked];H=max(map(len,pure));e=len(pure);c=int(any(marked<=l for l in lines))
    flat=[A,B]
    if A&marked and B&marked:flat.append(next(l for l in pure if len(l)==H))
    groups=[(sum(1<<j for j,v in enumerate(D) if v in l),len(l&units)) for l in flat]
    sig=lambda x:sum(1<<i for i,l in enumerate(flat) if x in l)
    meets=[sig(x) for x in units if sig(x).bit_count()>1]
    s=model(J,V,K,e,H,c,groups,meets)
    assert s is not None
    cells=[({x for x in units if sig(x)==m} if w==1 else {D[sum(v_[1]==2 for v_ in s.cells[:i])]}) for i,(v,w,m) in enumerate(s.cells)]
    X=Counter(tuple(len(u&l) for u in cells) for l in lines if l not in flat)
    assert set(X)<=set(s.vectors)
    x=[X[t] for t in s.vectors]
    for i in s.large:x.append(sum(comb(sum(v in l for l in pure),2) for v in cells[i]))
    s.__class__=Singleton;s.x=np.array(x)
    assert s.upper(np.zeros(len(x),dtype=int))==0
    masses=Counter(mass(l) for l in lines if l!=A)
    true=[sum(max(0,u-i-1)*z for u,z in masses.items()) for i in range(1,J+1)]
    off=[sum(max(0,mass(l)-i-1) for l in flat[1:]) for i in range(1,J+1)]
    assert all(int(row@s.x)+w==y for row,w,y in zip(s.R,off,true))
    rows,of=trace(K,k,true);q=rows[0]
    assert q==sum(w>=k for w in true)
    need=max(0,e+c-comb(J,2)+comb(J-q,2))
    U=need+1+int(K-q-1>=2+sum(v>=k-J for v in true[q:]))
    when=(need==0 or (need<=k//2 and U<=len(rows)))
    if when and need:
        diff=[(a-b,a-b) for a,b in zip(true,true[1:])]
        assert extended(k,K,J,U,q,true,true,true[0]+sum(true),diff,0,rows[:2])
    kept=list(scenarios(s,J,k,K,e,c,groups))
    if when:assert kept
    for t in kept:
        b=project(t,J,groups)
        for i in range(J):
            m=i+3;lt=[(w,z) for w,z in masses.items() if 3<=w<=m]
            u=[masses[m],sum(z for w,z in lt),sum((w-2)*z for w,z in lt),sum((comb(w,2)-1)*z for w,z in lt),
               sum(z for w,z in masses.items() if w>=m),true[i]]
            assert b[12*i:12*(i+1)]==list(np.repeat(u,2));stat['formas verificadas']+=6
    if kept and (J,k,K,e,H) in known:
        catalog=known[J,k,K,e,H]
        assert any(cc==c and all(a<=v<=b for a,b,v in zip(bounds[::2],bounds[1::2],project(kept[0],J,groups)[::2])) for cc,bounds in catalog)
        stat['histogramas con caja publicada']+=1
    stat['geometrias']+=1;stat['historias positivas verificadas']+=when;stat['testigo puro reservado']+=len(groups)==3

def main():
    rng=Random(61732);n,base=plane(7);stats=Counter();d=Path(__file__).resolve().parents[1]/'raiz'
    tuples={tuple(map(int,l.split()[1:])) for l in (d/'acoplamiento_seguro_8.log').open() if l.startswith('r ')}
    bank={}
    for row in (d/'cajas_cronologicas_8.dat').open():
        if not row[0].isdigit():continue
        j,k,K,e,col,*bounds=map(int,row.split());bank.setdefault((j,k,K,e),[]).append((col,bounds))
    # H no se codifica en una caja. Los subconjuntos previos sí conocen H.
    known={key:bank[key[:4]] for key in tuples if key[:4] in bank}
    for _ in range(150):
        D=set(rng.sample(range(n),3));N=set(range(n))-set(rng.sample(sorted(set(range(n))-D),rng.randrange(4)))
        lines=[l&N for l in base if len(l&N)>=2]
        one(N,lines,D,stats,known)
    print(dict(stats))
if __name__=='__main__':main()
