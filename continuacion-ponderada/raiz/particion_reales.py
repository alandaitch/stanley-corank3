"""Contrasta cada restricción de la relajación con un inventario extraído de puntos reales."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random
import numpy as np
from grados_reales import finish,affine
from particion_por_testigos import model

def verify(lines,D,stats):
    sets=set().union(*lines);V=len(sets)-3
    pure=[L for L in lines if not set(D)&L];e=len(pure)
    if not e:return
    ordered=sorted(lines,key=lambda L:len(L)+len(set(D)&L),reverse=True)
    A,B=ordered[:2];K=len(A)+len(A&set(D));J=len(B)+len(B&set(D))-2
    marked=[A,B];H=max(map(len,pure))
    if A&set(D) and B&set(D):marked.append(max(pure,key=len))
    groups=tuple((sum(1<<i for i,d in enumerate(D) if d in G),len(G-set(D))) for G in marked)
    where={x:sum(1<<i for i,L in enumerate(marked) if x in L) for x in sets}
    inter=tuple(where[x] for x in sorted(sets-set(D)) if where[x].bit_count()>1)
    col=any(set(D)<=L for L in lines)
    s=model(J,V,K,e,H,col,groups,inter)
    assert s is not None
    index={}
    for i,(v,m,mask) in enumerate(s.cells):
        if m==2:index[D[i-(len(s.cells)-3)]]=i
        else:
            for x in sets-set(D):
                if where[x]==mask:index[x]=i
    lookup={v:i for i,v in enumerate(s.vectors)}
    counts=[0]*len(s.caps)
    for L in lines:
        if L in marked:continue
        vector=[0]*len(s.cells)
        for x in L:vector[index[x]]+=1
        counts[lookup[tuple(vector)]]+=1
    for i,cell in enumerate(s.large,len(s.vectors)):
        counts[i]=sum(sum(x in L for L in pure)*(sum(x in L for L in pure)-1)//2 for x in sets-set(D) if index[x]==cell)
    xx=np.array(counts)
    assert np.all(s.A@xx<=s.b) and np.all(xx<=s.caps)
    stats['espacios']+=1;stats['restricciones']+=len(s.b);stats['rectas']+=len(lines)

def main():
    rng=Random(142282);stats=Counter()
    for it in range(300):
        if it%3==0:
            q=rng.choice([3,5,7]);pts=set(rng.sample(range(q*q),rng.randint(5,q*q)))
            ls=[frozenset(set(g)&pts) for g in affine(q) if len(set(g)&pts)>=2]
        else:
            n=rng.randint(5,28);used=set();long=[]
            for _ in range(4*n):
                g=sorted(rng.sample(range(n),rng.randint(3,min(9,n-1))));edges=set(combinations(g,2))
                if not edges&used:used|=edges;long.append(g)
            ls=list(map(frozenset,finish(n,long)))
        if len(ls)<2:continue
        D=rng.sample(sorted(set().union(*ls)),3);verify(ls,D,stats)
    print(stats)
if __name__=='__main__':main()
