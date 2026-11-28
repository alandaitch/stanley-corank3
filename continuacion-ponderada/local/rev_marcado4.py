"""Control independiente del marcado por tres residuos. Python estándar."""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import independent_h, lines, test_ideal

def staircase(parts):
    total=sum(parts)
    points=set()
    cut=0
    for size in parts[:-1]:
        cut+=size
        points.update((x,y) for x in range(total-cut) for y in range(cut-size,cut))
    return points

def compositions(n,minimum=1):
    if n==0:
        yield []
    for first in range(minimum,n+1):
        for tail in compositions(n-first,first):
            yield [first]+tail

def test_capacities():
    cases=0
    for n in range(3,33):
        for parts in compositions(n):
            if len(parts)<2:
                continue
            # Construcción directa de las capas de distancia a la diagonal superior.
            fid=[0]*(n-1)
            cut=0
            for g in parts[:-1]:
                cut+=g
                for y in range(cut-g,cut):
                    for x in range(n-cut):
                        fid[n-2-x-y]+=1
            m=len(fid)
            e=sum(fid)
            c1=sum(fid[1:m:3])
            c2=sum(fid[2:m:3])
            assert e-3*c1==(n%3==2)-sum(g%3==2 for g in parts)
            assert e<=6*c2+3
            cases+=1
    return cases

def trial(rng,parts):
    W=sum(parts)
    p=W
    groups=[]
    v=0
    for g in parts:
        groups.append(set(range(v,v+g)))
        v+=g
    extras=[]
    for _ in range(W*8):
        k=rng.choice((3,3,4,4,4))
        if len(groups)<k:
            continue
        L={rng.choice(sorted(G)) for G in rng.sample(groups,k)}
        if all(len(L&A)<=1 for A in extras):
            extras.append(L)
    all_lines=lines(W+1,[G|{p} for G in groups]+extras)
    if any(len(L)==W for L in all_lines if p not in L) or len(groups)==1:
        return 0,0
    ext=[L for L in all_lines if p not in L]
    hist=Counter()
    for L in ext:
        for j in range(len(L)-1):
            hist[j]+=len(L)-1-j
    rng.shuffle(parts)
    E=staircase(parts)
    D=W-2
    colors=[[v for v in E if (D-sum(v))%3==j] for j in range(3)]
    U=set(rng.sample(colors[2],hist[2]))
    required={t for x,y in U for t in ((x+1,y),(x,y+1)) if t in E}
    extra=set(rng.sample(sorted(set(colors[1])-required),hist[1]-len(required)))
    marks=E-(U|required|extra)
    # Distancias por recorrido directo sobre todas las marcas dominantes.
    dist={v:min(sum(t)-sum(v) for t in marks if all(a<=b for a,b in zip(v,t))) for v in E}
    assert Counter(dist.values())==+hist
    a=rng.randrange(1,5)
    full={(x,y,z) for (x,y),j in dist.items() for z in range(a+D-x-y-j)}
    if W<=9:
        h=independent_h([1]*W+[a],all_lines)
        test_ideal(full,h)
    else:
        assert all(sum(v)==a+D-1 or any(tuple(s+(i==k) for i,s in enumerate(v)) in full
                        for k in range(3)) for v in full)
    return len(full),hist[2]

def main():
    rng=Random(115021)
    count=monos=ex=0
    for W in range(4,21):
        for _ in range(12):
            n=rng.randrange(2,W+1)
            cuts=[0]+sorted(rng.sample(range(1,W),n-1))+[W]
            parts=[b-a for a,b in zip(cuts,cuts[1:])]
            nmonos,q=trial(rng,parts)
            if nmonos:
                count+=1
                monos+=nmonos
                ex+=q
    print('incidencias:',count,'monomios:',monos,'rectas exteriores de cuatro:',ex)
    print('particiones de tamaños hasta 32:',test_capacities())

if __name__=='__main__':
    main()
