"""Prueba por exponentes del marco para cinco rectas con una o dos concurrencias triples."""
from itertools import product,accumulate,combinations
from collections import Counter
from random import Random
from rev_tres_designadas import E,hsites
from cuatro_rectas import step

def run(mode,r,stats):
    # Índices de los ejes: s, q, p. Las listas A y B son las dos rectas residuales.
    s,q,p,u,t,d=range(6)
    if mode==1:
        v,w=6,7;count=8
    else:v=w=None;count=6
    wt=[r.randrange(5) if r.randrange(4)==0 else r.randint(1,4) for _ in range(count)];wt[u],wt[t]=max(wt[u],wt[t]),min(wt[u],wt[t])
    A=[u];B=[v] if v is not None else []
    for ray in (A,B):
        for _ in range(r.randint(2,3)):ray.append(len(wt));wt.append(r.randint(1,4))
    if w is not None:B.append(w)
    B.append(t);AB={d,*A};EB={d,*B};AB.add(p)
    if mode==2:EB.add(q)
    G=[u,v] if mode==1 else [u];S={s,p,t};U={s,q,*G};T={p,q}
    if w is not None:T.add(w)
    sides=[S,U,T];alllines=[AB,EB,S,U,T];X=sum(wt[x] for x in A);Y=sum(wt[x] for x in B);W=X+Y+wt[d]
    # Cada tabla contiene exactamente todos los grupos de la contracción sobre Q.
    gs0=[G]+[[i] for i in B if i not in (v,t)]+[[a] for a in A if a!=u]+[[d],[t]]
    if mode==1:gs1=[G]+[[a] for a in A if a!=u]+[[i] for i in B if i not in (v,w)]+[[d],[w]]
    else:gs1=[[a] for a in A]+[[d,*B]]
    gs2=[[d,*A]]+[[i] for i in B if i!=w]+([[w]] if w is not None else [])
    gs=[gs0,gs1,gs2];basis=[(1,2),(0,2),(0,1)];wall=[E(wt,g) for g in gs]
    for i,gr in enumerate(gs):
        expected=[set(L)-{0,1,2} for L in alllines if i in L and set(L)-{0,1,2}]
        got=set(map(frozenset,gr));qq={d,*A,*B};known=set.union(set(),*expected);expected += [{j} for j in qq-known]
        assert got==set(map(frozenset,expected))
    xp=accumulate(wt[i] for i in A);yp=list(accumulate(wt[i] for i in B))
    grid={z for x in xp for y in yp for z in product(range(x),range(y),range(W-x-y))}
    for i,(x,y) in enumerate(basis):assert all((z[x],z[y]) in wall[i] for z in grid)
    sections={():grid,(0,1,2):[()]}
    for i in range(3):sections[(i,)]=wall[i]
    for L in (S,U,T):
        ij=tuple(sorted(set(range(3))&L));outside=W-sum(wt[v] for v in L-set(range(3)));sections[ij]=[(i,) for i in range(outside)]
    I=set()
    for low,face in sections.items():
        high=[i for i in range(3) if i not in low]
        for u0 in face:
            for v0 in product(*(range(wt[i]) for i in low)):
                z=[0]*3
                for i,h in zip(high,u0):z[i]=h+wt[i]
                for i,h in zip(low,v0):z[i]=h
                I.add(tuple(z))
    hsites(I,wt,alllines);stats.update(monomios=len(I))
    # Normales: s normal a sp, q normal a sq, p normal a pq.
    # (Las orientaciones de step son las cíclicas.)
    orders=[]
    for i,L in enumerate(sides):
        opp=next(iter({0,1,2}-L));g=gs[i] if basis[i][0]==opp else gs[i][::-1];inside=L-{0,1,2}
        if inside:assert set(g[-1])==inside;g=g[:-1]
        blocks=[[opp]]+[[v] for part in g for v in part]+[sorted(L)]
        if opp!=(i+2)%3:blocks=blocks[::-1]
        orders.append(blocks)
    for i in range(3):
        x=(i+2)%3;y=(i+1)%3;F=E(wt,orders[i]);assert all((z[x],z[y]) in F for z in I)
    for i in [r.randrange(3) for _ in range(5)]:
        a=r.randint(1,4);k=len(wt);I=step(I,wt,i,orders[i],a)
        for j,g in enumerate(orders):
            if j==i:next(q for q in g if set(q)==sides[i]).append(k)
            elif i==(j+2)%3:g.insert(0,[k])
            else:g.append([k])
        sides[i].add(k);wt.append(a);hsites(I,wt,alllines);stats.update(monomios=len(I),incorporaciones=1)
def main():
    r=Random(66401);stats=Counter()
    for mode in (1,2):
        for _ in range(45):run(mode,r,stats)
    print(dict(stats))
if __name__=='__main__':main()
