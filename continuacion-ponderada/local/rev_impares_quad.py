"""Auditoría real desde empaquetados bipartitos y enumeración directa de las cajas."""
from rev_dos_bloques import *
from random import Random
from math import comb
from collections import Counter
from itertools import combinations,accumulate,product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'geometry'/'venv'/'lib'/'python3.12'/'site-packages'))
import z3
rng=Random(831169)
def geo(h,l):
    H=set(range(h));U=set(range(h,h+l));pidx={p:i for i,p in enumerate(combinations(range(h+l),2))}
    B=[frozenset(k+s) for k in combinations(H,2) for s in combinations(U,2)]
    need=(h//2)*(l//2)+1
    z=[z3.Bool('r%d'%i) for i in range(len(B))]
    solver=z3.Solver();solver.set(timeout=6000)
    for p in pidx:
        v=frozenset(p)
        solver.add(z3.AtMost(*[z[i] for i,f in enumerate(B) if v<=f],1))
    solver.add(z[0],z3.PbGe([(v,1) for v in z],need))
    if solver.check()!=z3.sat:return None
    model=solver.model()
    long={f for i,f in enumerate(B) if z3.is_true(model.eval(z[i]))}
    assert len(long)>=need
    for sizes in [(3,0),(4,0),(0,3),(0,4),(1,2),(2,1)]:
        k,t=sizes
        pool=list(combinations(sorted(H),k));r=list(combinations(sorted(U),t))
        candidates=[frozenset(x+y) for x in pool for y in r if len(x+y)>=3]
        rng.shuffle(candidates)
        for F in candidates:
            if all(len(F&G)<=1 for G in long):long.add(F)
    return lines(h+l,long)

def check(h,l,L,A,b,stats):
    H=set(range(h));U=set(range(h,h+l));g=h//2;q=l//2
    cnt=Counter((len(f&H),len(f&U)) for f in L if len(f)>2)
    e=cnt[2,2]-g*q;t1,t2=cnt[1,2],cnt[2,1]
    assert e>0 and t1<=q-2*e and t2<=g-2*e
    missing={};guard={2*j for j in range(e+1,g+1)}
    for i in range(1,2*g+1):
        if i not in guard:missing[i,h]=A;missing[i,h+1]=A+b
        else:missing[i,h+1]=b
    for i in range(1,2*g+1,2):
        for j in range(h+2,h+l-1,2):
            missing[i,j]=A;missing[i,j+1]=A+b;missing[i+1,j+1]=b
        if i//2<t2:missing[i,h+l-1]=A
    for k in range(t1+2*e):missing[h,h+1+2*k]=b
    top={(x,y,h-3-x-y) for x in range(h-2) for y in range(h-2-x)}
    cand=[(x,y,h-4-x-y) for x in range(h-3) for y in range(h-3-x) if not x%2 and (h-4-x-y)%2]
    holes=set()
    for u in rng.sample(cand,cnt[4,0]):
        holes.update(tuple(w+int(i==j) for i,w in enumerate(u)) for j in range(3))
    holes.update(rng.sample([u for u in top-holes if u[2]%2],cnt[3,0]))
    htab={(x+1,x+y+2) for x,y,z in top-holes};utab=allowed(U,L)
    keep={(i,j) for i in range(1,h+l) for j in range(i+1,h+l)
          if ((i,j) in htab and j<h) or ((i-h,j-h) in utab and i>h) or (i<=h<=j and (i,j) not in missing)}
    w=[A]*h+[b]*l;P=[0,*accumulate(w)];n=h+l
    for i in range(1,h+1):
        for j in range(max(h,i+1),n):
            right=max((P[v]-P[u] for u,v in keep if i<=u<v<=j),default=0)
            assert P[j]-P[i]-right==missing.get((i,j),0)
    poly=Counter({0:1});W=sum(w)
    for F in L:poly[W-sum(w[j] for j in F)]-=1
    for i,a in enumerate(w):poly[W-a]+=sum(i in F for F in L)-1
    hf=tuple(sum(z*comb(j-i+2,2) for i,z in poly.items() if i<=j) for j in range(W-2))
    I=set()
    for i,j in keep:I.update(product(range(P[i]),range(P[j]-P[i]),range(W-P[j])))
    test_ideal(I,hf);stats['espacios']+=1;stats['monomios']+=len(I);stats['excesos']+=e
if __name__=='__main__':
    stats=Counter()
    for h,l in [(5,5),(5,7),(7,5),(7,7),(5,9),(9,5)]:
        graph=geo(h,l)
        if graph is not None:
            for A,b in [(3,2),(5,1)]:check(h,l,graph,A,b,stats)
            print(h,l,'confirmado',flush=True)
    print(dict(stats))
