"""Prueba la pared lateral de D antes de adjuntar una clase arbitraria."""
from itertools import accumulate,combinations
from collections import Counter
from random import Random
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from obstaculo_peso import witness
from pesos import lines

def verify(n,flats,groups,stats):
    sizes=tuple(sorted(map(len,flats),reverse=True))
    K=sizes[0];k=n-K
    ordered=sorted(map(len,groups),reverse=True)
    ordered=ordered[1:]+ordered[:1]
    R=[sum(max(t-1-i,0) for t in sizes[1:]) for i in range(sizes[1]-1)]
    start=1
    for g in ordered:
        if g>=3 and start<=k and (g-2>=len(R) or start>R[g-2]):return False
        start+=g
    chain,rows=witness(n,sizes)
    cuts=list(accumulate(ordered))[:-1]
    for s,row in enumerate(rows,1):
        first=row[0]
        x=n-s-first-1
        z=s-1
        assert any(z+1<=u<=n-x-1 for u in cuts),(n,s,rows,ordered)
    stats['paredes']+=1
    stats['con_tres_grupos_largos']+=sum(g>=3 for g in ordered)>=3
    stats['con_tres_grupos_de_cinco']+=sum(g>=5 for g in ordered)>=3
    return True

def main():
    st=Counter()
    rng=Random(1157)
    # La compleción por la clase p se justifica por disjunción de las rectas elegidas.
    for n in range(5,24):
        for _ in range(24):
            blocks=[]
            for _ in range(2*n):
                b=set(rng.sample(range(n),rng.randrange(3,max(4,n//2+1))))
                if all(len(b&a)<=1 for a in blocks):blocks.append(b)
            flats=lines(n,blocks)
            longest=sorted(flats,key=len,reverse=True)
            used=set();gs=[]
            for flat in longest:
                if used.isdisjoint(flat) and rng.randrange(3):
                    gs.append(flat);used.update(flat)
            gs += [{i} for i in range(n) if i not in used]
            if verify(n,flats,gs,st):st['espacios_aleatorios_aceptados']+=1
            else:st['espacios_fuera_del_criterio']+=1
    for q in [3,5,7,11,13]:
        pts=range(q*q)
        blocks=[[i for i in pts if (i%q-s*(i//q))%q==b] for s in range(q) for b in range(q)]
        vertical=[list(range(q*x,q*(x+1))) for x in range(q)]
        blocks+=vertical
        assert sum(comb(len(g),2) for g in blocks)==comb(q*q,2)
        assert verify(q*q,blocks,vertical,st)
        st['planos_afines']+=1
    print(dict(st))
if __name__=='__main__':main()
