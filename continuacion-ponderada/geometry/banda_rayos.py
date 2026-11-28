"""Construye las filas completas del núcleo, comprueba paredes y contrasta numeradores."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from random import Random

def residual_rows(K,k,lines,first_chain_last=False):
    J=max(lines)-2
    active=[sum(max(0,b-j-1) for b in lines) for j in range(1,J+1)]
    bank=[k]*K+list(range(k-1,0,-1));chains=[]
    while active and active[0]:
        depth=len(active);end=bank[depth];off=[min(k,end+depth-j) for j in range(depth+1)]
        q=next((p for p in range(depth) if active[p]<off[p+1]),depth)
        pattern=off[1:q+1]+[a for a in active[q:] if a];chains.append(pattern)
        assert all(a>b or a==b==k for a,b in zip(pattern,pattern[1:]))
        if q:del bank[:q+1]
        for i in range(q,depth):
            v=active[i]
            if not v:continue
            for _ in range(1+(i==0)):
                bank.remove(min(x for x in bank if x>=v))
        active=[a-b for a,b in zip(active[:q],off[1:])]
    sizes=[[1+sum(v>=h for v in chain) for chain in chains] for h in range(1,k+1)]
    units=K+k-1-sum(sizes[0]);assert units>=0
    row=[(t,s) for t,s in enumerate(sizes[0])]+[(None,1)]*units;out=[]
    if first_chain_last and chains:
        row.append(row.pop(0))
    for h in range(k):
        out.append([u for t,u in row]);assert sum(out[-1])==K+k-1-h
        if h+1==k:break
        drops=[j for j,(t,u) in enumerate(row) if t is not None and sizes[h+1][t]<u]
        if not drops:
            row.pop(next(i for i,(t,u) in enumerate(row) if t is None or u==1))
            continue
        nr=[]
        for i,(t,u) in enumerate(row):
            if i in drops:
                nr.append((t,u-1))
                if i!=drops[-1]:nr.append((None,1))
            else:nr.append((t,u))
        row=nr
    return out

def stacked(groups,ext,stats):
    gs=list(map(len,groups));W=sum(gs);G=gs[-1];k=W-G;S=max(gs[:-1])-1;ell=list(map(len,ext));J=max(ell)-2
    assert G-S>=J+2 and J<k
    balance=len(ext)+sum(comb(g,2) for g in gs[:-1])-k*S
    assert balance>=k//2+comb(J,2)+J-1
    core=residual_rows(G-S,k,ell)
    bands=[]
    for g in gs[:-1]:
        for h in range(g-1,-1,-1):bands.append(([h] if h else [])+[1]*(S-h))
    rows=[a+b for a,b in zip(bands,core)]
    P=list(accumulate(gs))[:-1];last=None;num=Counter();sizes=ell+[v for v in gs if v>=2]
    for i,row in enumerate(rows):
        z=i;w=sum(row);assert w==W-i-1
        cuts=list(accumulate(row))[:-1]
        if last:assert all(c in last or c+1 in last for c in cuts)
        last=set(cuts)
        assert any(i+1<=p<=i+1+row[0] for p in P)
        # Numerador tridimensional del piso, como diferencia de prismas de espesor uno.
        old=0
        for c in cuts:
            for a,b,h in product((0,1),repeat=3):num[z+old+a*(c-old)+b*(w-c)+h]+=(-1)**(a+b+h)
            old=c
    aim=Counter({0:1})
    for l in sizes:aim[W-l]-=1
    aim[W-1]+=sum(sizes)-W;aim[W]=-sum(aim.values())
    assert all(num[i]==aim[i] for i in set(num)|set(aim))
    stats.update(casos=1,pisos=k,incidencias=sum(sizes),bloques_sierra=sum(v>=2 for row in bands for v in row))

def run():
    rng=Random(985);stats=Counter()
    for q,n in ((7,5),(11,6),(11,7),(13,8),(17,8)):
        rays=[list(range(q*i,q*(i+1))) for i in range(n)];W=q*n
        base=[[q*i+(a+b*i)%q for i in range(n)] for a,b in product(range(q),repeat=2)]
        for growth in (q+3,2*q,3*q):
            old=rays[-1];extra=list(range(W,W+growth));G=old+extra
            groups=rays[:-1]+[G];ext=base+[[j,y] for j in extra for others in groups[:-1] for y in others]
            seen=set()
            for l in groups+ext:
                for x,y in combinations(l,2):
                    edge=tuple(sorted((x,y)));assert edge not in seen;seen.add(edge)
            assert len(seen)==comb(W+growth,2)
            stacked(groups,ext,stats)
    print(dict(stats))
if __name__=='__main__':run()
