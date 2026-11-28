"""Verifica todas las cajas de dos centros sobre una unión de caminos alternantes."""
from itertools import accumulate,combinations
from random import Random

def run(R,m):
    match=[]
    for j in range(2):
        v=list(range(m));R.shuffle(v)
        edges=set()
        for i in range(0,m-1,2):
            e=tuple(sorted(v[i:i+2]))
            if R.randrange(5) and (not j or e not in match[0]):edges.add(e)
        match.append(edges)
    adj={i:{} for i in range(m)};w=R.choices(range(1,11),k=m)
    for c in range(2):
        for x,y in match[c]:adj[x][c]=y;adj[y][c]=x
    seen=set();cycles=[]
    for v in range(m):
        if v in seen:continue
        comp={v};todo=[v]
        while todo:
            x=todo.pop()
            for y in adj[x].values():
                if y not in comp:todo.append(y);comp.add(y)
        seen|=comp
        missing=[(x,c) for x in comp for c in (0,1) if c not in adj[x]]
        if missing:
            (u,a),(v,b)=missing
            if a==b:
                adj[u][a]=v;adj[v][a]=u
            else:
                dummy=len(w);w.append(0);adj[u][a]=dummy;adj[v][b]=dummy;adj[dummy]={a:u,b:v}
                comp.add(dummy)
        end=max(comp,key=lambda x:w[x]);seq=[];x=adj[end][0];color=1
        while len(seq)<len(comp):
            seq.append(x);x=adj[x][color];color=1-color
        assert seq[-1]==end and len(set(seq))==len(comp)
        cycles.append(seq)
    cycles.sort(key=lambda c:w[c[-1]])
    seq=sum(cycles,[]);m=len(seq);P=[0]+list(accumulate(w[x] for x in seq));W=P[-1]
    orders=[[],[]]
    for c in cycles:
        after=c[-1:]+c[:-1]
        for j,d in enumerate((after,c)):
            for x,y in zip(d[::2],d[1::2]):
                if tuple(sorted((x,y))) in match[j]:orders[j].append(w[x]+w[y])
                else:orders[j].extend((w[x],w[y]))
    cuts=[set(accumulate(c))- {0,W} for c in orders];boxes=0
    for i,j in combinations(range(1,m),2):
        X,Y,Z=P[i],P[j]-P[i],W-P[j]
        if min(X,Y,Z)<=0:continue
        assert any(X<=c<=W-Y for c in cuts[0])
        assert any(X<=c<=W-Z for c in cuts[1]);boxes+=1
    return boxes
if __name__=='__main__':
    R=Random(117);counts=[run(R,n) for n in range(3,32) for _ in range(20)]
    print('espacios',len(counts),'cajas positivas verificadas',sum(counts))
