"""Expande órdenes factorizados y reconstruye toda la geometría con colas unitarias."""
from pathlib import Path
from collections import Counter
from itertools import combinations,accumulate
from math import factorial
from random import Random
import gzip,sys
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes

def permutacion(index,base):
    base=sorted(base);res=[]
    while base:
        i,index=divmod(index,factorial(len(base)-1));res.append(base.pop(i))
    return res

def leer(ls,n):
    c,ix=divmod(n,factorial(9));orden=permutacion(ix,range(9));rows=[];S=0
    for q in orden:
        groups=[v&S for v in ls if v&(1<<q) and v&S]
        libres=S^sum(groups);groups.extend(1<<i for i in range(9) if libres>>i&1)
        c,ix=divmod(c,factorial(len(groups)));rows.append((q,permutacion(ix,groups)));S|=1<<q
    assert c==0;return rows

def caso(st,ln,n,r,background_line=0):
    h,codes=ln.split(':');ls=list(map(int,h.split()));codes=list(map(int,codes.split()))
    F=set(range(9,9+n));A=set(range(9));U=F|A;taken=set();L=[]
    def add(t):
        t=frozenset(t);ps=set(combinations(sorted(t),2))
        if taken&ps:return False
        taken.update(ps);L.append(t);return True
    for l in ls:assert add(i for i in A if l>>i&1)
    if background_line:assert 4<=background_line<n and add(sorted(F)[:background_line])
    poss=list(combinations(sorted(U),3));r.shuffle(poss)
    for t in poss:
        if F&set(t) and (not background_line or not set(t)<=F) and r.randrange(3)==0:add(t)
    L+=[frozenset(p) for p in combinations(sorted(U),2) if p not in taken]
    w=dict(enumerate(sorted(r.randrange(2,17) for i in A)))|{f:1 for f in F}
    G=[(x+1,y+1,n-2-x-y) for x in range(n-2) for y in range(n-2-x)]
    odd=[v for v in G if v[2]%2];r.shuffle(odd)
    missing=set(odd[:sum(t<=F and len(t)==3 for t in L)]);G=[v for v in G if v not in missing]
    if background_line:
        G=[]
        for total in range(background_line,n):
            G=[(x,y,z+1) for x,y,z in G]+[(c,total-c,1) for c in range(1,total)]
    for key in codes:
        S=set(F);mass=n;P=G[:];works=True
        for q,grouporder in leer(ls,key):
            slices=[t&S for t in L if q in t and t&S]
            d={sum(1<<i for i in t&A):sum(w[i] for i in t) for t in slices if t&A}
            tails=[len(t) for t in slices if t<=F];r.shuffle(tails)
            parts=[d[z] for z in grouporder]+tails
            assert sum(parts)==mass and len(parts)==len(slices)
            C=list(accumulate(parts))[:-1]
            if any(not any(x<=v<=mass-y for v in C) for x,y,z in P):
                works=False;break
            P=[(x,y,z+w[q]) for x,y,z in P]+[(v,mass-v,w[q]) for v in C];S.add(q);mass+=w[q]
        if works:break
    assert works
    h=volumeboxes(P,mass);assert h==ranked(L,w,U)
    st.update(espacios=1,monomios=sum(h),fondo_con_recta_larga=int(bool(background_line)),mixtas=sum(len(t&A)==2 and bool(t&F) for t in L))

def main():
    r=Random(128972);st=Counter()
    for arg in sys.argv[1:]:
        with gzip.open(arg,'rt') as f:rows=f.readlines()
        for i in range(55):caso(st,r.choice(rows),(0,1,2,5,9,14)[i%6],r)
    print(dict(st))
if __name__=='__main__':main()
