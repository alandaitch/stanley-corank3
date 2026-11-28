"""Revisa las cotas de todos los pisos y construye la cadena que certifica cada umbral."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from varios_pesos_tablero import example,profile
from una_clase_doble import finish

def verify(lines,A,P,st):
    levels,capacity,_,_,c,k=profile(lines,A,P)
    ext=[len(L) for L in lines if L!=A and not L&P and len(L)>=3]
    totals=[sum(max(0,w-i-1) for w in ext) for i in range(1,max(ext,default=2)-1)]
    compressed=[]
    for offset in range(0,max(totals,default=0),k):
        compressed.append([min(k,v-offset) for v in totals if v>offset])
    sharp=[list(range(w-2,0,-1)) for w in ext if w>=4]
    n=ext.count(3);q,r=divmod(n,k)
    sharp.extend([[k] for _ in range(q)])
    if r:sharp.append([r])
    for collection in (sharp,compressed):
        assert all(a>b or a==b==k for l in collection for a,b in zip(l,l[1:]))
        for i,w in enumerate(totals):assert sum(ch[i] for ch in collection if i<len(ch))==w
    for s in range(1,k+1):
        active=[h[s-1] for h in levels.values() if h[s-1]]
        assert sum(active)<=k-s+(comb(len(active)-1,2) if len(active)>=3 else 0)
        def needed(chains):return sum(sum(v>=s for v in ch)+(ch[0]>=s) for ch in chains)
        if k>=3 and c>=comb(k-1,2)+1:
            assert needed(sharp)<=capacity[s-1];st['pisos_umbral_exacto']+=1
        if c>=comb(len(P)-1,2)+3*k//2-1:
            assert needed(compressed)<=capacity[s-1];st['pisos_compresion']+=1
        if k>=2:assert needed(compressed)<=3*k//2-1
    st['geometrias']+=1

def critical(k,delta,st):
    # En la parábola y=x² las sumas de dos potencias distintas de dos son distintas.
    pairs=list(combinations(range(k),2));m=len(pairs);c=comb(k-1,2)+1+delta
    assert len({(1<<i)+(1<<j) for i,j in pairs})==m
    t=m-1;A=frozenset(range(t+c));pts=list(range(t+c,t+c+k))
    triples=[(v,pts[i],pts[j]) for v,(i,j) in enumerate(pairs)]
    lines=finish(t+c+k,[tuple(A),*triples]);P=set(range(t))
    levels,capacity,_,_,_,_=profile(lines,A,P)
    assert capacity[0]==2+delta
    assert sum(len(L)==3 and L!=A and not L&P for L in lines)==1
    verify(lines,A,P,st);st['fronteras_racionales']+=1

if __name__=='__main__':
    r=Random(412508);st=Counter()
    for j in range(330):verify(*example(r,j%9==0),st)
    for k in range(3,12):
        for diff in (-1,0):critical(k,diff,st)
    print(dict(st))
