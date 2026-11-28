"""Familia con grupos de tamaño cuatro fuera de las dos condiciones de pared."""
from itertools import combinations
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines

def space(q):
    assert q>=5 and all(q%p for p in range(2,int(q**.5)+1))
    # Índice 4x+y. Las verticales tienen cuatro puntos.
    groups=[{4*x+y for y in range(4)} for x in range(q)]
    main={4*x for x in range(q)}
    triples=[]
    for slope in range(1,q):
        for c in range(q):
            triples.append({4*x+y for x in range(q) for y in [1,2,3] if (y-slope*x-c)%q==0})
    blocks=[*groups,main,*triples]
    L=lines(4*q,blocks)
    assert len(triples)==q*(q-1) and all(len(row)==3 for row in triples)
    assert sum(comb(len(row),2) for row in L)==comb(4*q,2)
    R2=sum(max(0,len(row)-3) for row in L if row!=main)
    nonp=sum(max(0,len(row)-2) for row in L if set(row) not in groups)
    assert R2==q and nonp==q*q-2
    final=lines(4*q+1,[g|{4*q} for g in groups]+[main,*triples])
    assert sum(comb(len(row),2) for row in final)==comb(4*q+1,2)
    start=1+4*((q+3)//4)
    assert R2<start<=3*q and start<=1+4*(q-2)
    return q,4*q,R2,nonp
for q in (5,7,11,13,17):
    print(space(q))
