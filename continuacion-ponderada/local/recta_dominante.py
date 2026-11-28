"""Sufijo excepcional y capacidades discretas para rectas secundarias arbitrarias."""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines
from rev_marcado4 import staircase

def control(K,k,rng):
    # La recta grande consiste en los primeros K puntos, todos de grupos distintos.
    groups=[[x] for x in range(K)]
    for u in range(K,K+k):
        i=rng.randrange(K+2)
        if i>=len(groups):groups.append([u])
        else:groups[i].append(u)
    L=set(range(K))
    blocks=[L]+[set(G)|{K+k} for G in groups]
    for _ in range(3*k):
        t=rng.randrange(2,k+1)
        b=set(rng.sample(range(K,K+k),t))
        if rng.randrange(2):b.add(rng.randrange(K))
        if all(len(b&A)<=1 for A in blocks):blocks.append(b)
    allL=lines(K+k+1,blocks)
    sizes=[len(B) for B in allL if K+k not in B and B!=L]
    J=max(sizes)-2
    D=[sum(max(0,l-1-j) for l in sizes) for j in range(1,J+1)]
    cap=K-1
    req=[(d+cap-1)//cap for d in D]
    if req:
        word=[]
        for h in range(1,req[0]+1):
            word.extend(range(1+sum(x>=h for x in req)))
    else:word=[]
    if K<k+2*J:return None
    assert len(word)<=k
    word+=[0]*(k-len(word))
    word+=list(range(K-1))
    E=staircase(list(map(len,groups)))
    counts=Counter(word[K+k-2-x-y] for x,y in E)
    for j in range(1,K-1):
        assert counts[j]>=max(0,K-1-j)+sum(max(0,l-1-j) for l in sizes)
    return J

if __name__=='__main__':
    rng=Random(521558); stats=Counter()
    for k in range(2,20):
        for _ in range(9):
            K=rng.randrange(max(5,k),3*k+4)
            J=control(K,k,rng)
            if J is not None:
                stats['incidencias']+=1;stats['mayor_recta_secundaria']=max(stats['mayor_recta_secundaria'],J+2)
    print(dict(stats))
