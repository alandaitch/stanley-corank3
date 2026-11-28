"""Reconstruye las cadenas de cada parámetro y compara los numeradores según sus incidencias."""
from collections import Counter
from bisect import bisect_left
from itertools import combinations
from math import comb
from random import Random


def run(W,gs,ext,R):
    k=W-R;Z=[sum(max(0,x-u) for x in gs)-max(0,R-u) for u in range(1,max(gs))];Z=[v for v in Z if v]
    assert len(Z)==len(set(Z)) and all(0<h<k for h in Z)
    F=[v for v in range(1,k) if v not in Z]+[k]*R
    E=[sum(max(0,L-i-1)*m for L,m in ext.items()) for i in range(1,max(ext)-1)]
    assert sum(F)==sum(comb(v,2)*m for v,m in ext.items())
    needs=E[:];Cs=[]
    while needs:
        while needs and not needs[-1]:needs.pop()
        if not needs:break
        p=len(needs)
        if len(F)<=p:return None
        f=F[-p-1];off=[min(k,f+p-j-1) for j in range(p)];q=0
        while q<p and off[q]<=needs[q]:q+=1
        lbl=off[:q]+needs[q:]
        if not all(l>v or l==v==k for l,v in zip(lbl,lbl[1:])):return None
        Cs.append(lbl)
        if q:del F[-q-1:]
        for j in range(q,p):
            for _ in range(1+(j==0)):
                a=bisect_left(F,lbl[j]);assert a<len(F);F.pop(a)
        needs=[needs[j]-off[j] for j in range(q)]
    assert all(sum(s[j] for s in Cs if j<len(s))==v for j,v in enumerate(E))
    for a in (1,3,11):
        m=W+a;num=Counter({0:1,k:-1});want=Counter({0:1});parts=Counter()
        for s in range(1,k+1):
            distinguished=a+sum(z>=s for z in Z)
            chain=[1+sum(v>=s for v in l) for l in Cs if l[0]>=s]
            freeunits=m-s-distinguished-sum(chain)
            assert freeunits>=0 and 1+len(chain)+freeunits>=2
            for c in [distinguished]+chain:
                if c>=2:num[m-c]+=1;num[m-c-1]-=1
        for x in gs:want[m-a-x]-=1
        for x,n in ext.items():want[m-x]-=n
        want[m-a]+=len(gs)-1
        assert all(num[j]==want[j] for j in range(m-2))
    return len(Cs)

def check(gs,ext,stats):
    gs=sorted(gs,reverse=True);W=sum(gs)
    standard=run(W,gs,ext,gs[0]);assert standard is not None
    for R in sorted(set(range(1,gs[1]+1))|{gs[0]}):
        v=run(W,gs,ext,R)
        if v is None:stats['fallos_en_tablero_alternativo']+=1;continue
        stats['tableros']+=1;stats['una_ronda_menos']+=v<standard
        stats['una_ronda_más']+=v>standard
    stats['geometrías']+=1

def main():
    r=Random(2977);stats=Counter()
    for q in (3,5,7,11,13,17):
        coords=[(i,j) for i in range(q+1) for j in range(q)]
        blocks=[{(i,(x+i*y)%q) for i in range(q)}|{(q,y)} for x in range(q) for y in range(q)]
        for _ in range(34):
            chosen=set(r.sample(coords,r.randint(4,len(coords))));gs=Counter(i for i,j in chosen)
            if len(gs)<2:continue
            ext=Counter(len(L&chosen) for L in blocks if len(L&chosen)>=2);check(list(gs.values()),ext,stats)
    for _ in range(180):
        n=r.randint(6,55);p=0;edges=set(combinations(range(n),2));Ls=[]
        for k in range(4*n):
            L=tuple(sorted(r.sample(range(n),r.randint(3,min(11,n-1)))));ee=set(combinations(L,2))
            if ee<=edges:edges-=ee;Ls.append(L)
        Ls.extend(edges);gs=[len(L)-1 for L in Ls if p in L];ext=Counter(len(L) for L in Ls if p not in L)
        check(gs,ext,stats)
    print(dict(stats))
if __name__=='__main__':main()
