"""Revisión del tercer rayo. Las incidencias provienen de rectas afines sobre F_23."""
from collections import Counter
from itertools import combinations,accumulate
from math import comb
from random import Random

def rejilla(v):
    ids=[(3*i,3*(k-i)) for k in range(4) for i in range(k+1)]
    return [(i,2,x,y) for i,(x,y) in zip(v,ids)]

def grado(x):
    return max((i+j+m for _,m,i,j in x),default=-1)

def vertices(f,N):
    x=[g for g in f if g];ds=list(map(grado,x));assert all(a+b<N for a,b in combinations(ds,2))
    lugares=[(0,0),(N-ds[1],0) if len(x)>1 else (0,0),(0,N-ds[2]) if len(x)>2 else (0,0)]
    return [(k,m,i+offx,j+offy) for g,(offx,offy) in zip(x,lugares) for k,m,i,j in g]

def empaque(vals):
    z=[k for k,t in enumerate(vals) if t==1]
    grandes=[(t,[(k,t+1,0,0)]) for k,t in enumerate(vals) if t>=2]
    while len(z)>=10:
        grandes.append((10,rejilla(z[:10])));z=z[10:]
    while len(grandes)>2:
        grandes.sort(key=lambda x:x[0]);grupo=grandes[:3];grandes=grandes[3:]
        t=sum(x[0] for x in grupo);grandes.append((t,vertices([g for _,g in grupo],t+1)))
    N=4+sum(vals)
    for cut in range(len(z)+1):
        gs=[g for _,g in grandes]+[rejilla(z[:cut]),rejilla(z[cut:])]
        gs=[g for g in gs if g]
        if len(gs)<=3 and all(grado(g)<=N for g in gs) and all(grado(a)+grado(b)<N for a,b in combinations(gs,2)):
            return vertices(gs,N)
    raise AssertionError(vals)

def ensayar(sem,st):
    rng=Random(sem);n=rng.randint(8,15)
    r=rng.choice([4,7,9,12,15]);B=rng.randint(4,r);gs=[r,B]+[4]*(n-2)+[rng.randint(1,3) for _ in range(rng.randrange(4))]
    s=len(gs);W=sum(gs);H=rng.randint(8,min(s,14));q=23;coord=[]
    for x,g in enumerate(gs):coord+= [(x,y) for y in ([0]+rng.sample(list(range(1,q)),g-1))]
    L=[tuple((j,0) for j in range(H))]
    candidates=[]
    for a in range(q):
        for b in range(q):
            if (a,b)==(0,0):continue
            line=tuple(p for p in coord if (a*p[0]+b-p[1])%q==0)
            if len(line)>=3:candidates.append(line)
    rng.shuffle(candidates)
    for ell in [4]*rng.randint(n,2*n+2)+[3]*rng.randint(1,16):
        for j,h in enumerate(candidates):
            if len(h)>=ell:
                L.append(tuple(rng.sample(h,ell)));candidates.pop(j);break
    pares=set()
    for l in L:
        e={frozenset(t) for t in combinations(l,2)};assert len(e)==comb(len(l),2) and not e&pares
        assert len({x for x,y in l})==len(l);pares.update(e)
    E2=comb(W,2)-sum(comb(g,2) for g in gs)-len(pares);E3=sum(len(l)==3 for l in L)
    Q=max(r,H);R=sum(max(0,g-3) for g in gs)+sum(max(0,len(l)-3) for l in L)-Q+3
    if not any(R<1+B+4*j<=W-Q for j in range(n-2)):return
    long=[len(l) for l in L if len(l)>=4]
    if sum(v-2 for v in long)<=W-r-1:return
    assert E2+E3>=s-1
    val=[v-3 for v in long]
    if H>=r:
        val.remove(H-3);D=[(i,d,x+H-1,y) for i,d,x,y in empaque(val)]+[(-1,H-2,0,0)]
    else:D=empaque(val)
    points=set();forbid=set()
    for i,d,x,y in D:
        sites={(x+a,y+b) for a in range(d+1) for b in range(d-a+1)}
        assert max(a+b for a,b in sites)<=W-r-1 and not sites&points
        points|=sites;forbid.update((a,b) for a,b in sites if a+b<x+y+d)
    gs=[gs[1],*gs[2:],gs[0]]
    cuts=list(accumulate(gs))[:-1];board=set()
    for c in cuts:board.update((x,y) for x in range(c) for y in range(W-c))
    assert points<=board;avail=[(x,y) for x,y in board-points if (x+1,y) in board or (x,y+1) in board]
    candidates=max(([p for p in avail if sum(p)%2==j] for j in (0,1)),key=len)
    assert len(candidates)>=E3;forbid.update(candidates[:E3]);dist={}
    for x,y in sorted(board,key=sum,reverse=True):
        dist[x,y]=1+min(dist[t] for t in ((x+1,y),(x,y+1)) if t in board) if (x,y) in forbid else 0
    esperado=Counter({0:E2})
    for l in L:
        for j in range(len(l)-1):esperado[j]+=len(l)-1-j
    assert Counter(dist.values())==esperado
    st.update(verificados=1,casillas=len(board),exteriores_largas=len(long),principal_exterior=H>=r,principal_rayo=r>H)

def main():
    st=Counter()
    for i in range(1200):ensayar(23525+i,st)
    for k in range(350):
        rng=Random(k);x=rng.choices([1,1,1,1,2,3,5,9],k=rng.randrange(80));v=empaque(x)
        assert all(max(a,c)+max(b,d)>min(a+b+m,c+d+h) for (_,m,a,b),(_,h,c,d) in combinations(v,2))
        assert all(m==x[i]+1 and a+b+m<=4+sum(x) for i,m,a,b in v)
    print('Geometrías ensayadas 1200; familias libres 350.',dict(st))
if __name__=='__main__':main()
