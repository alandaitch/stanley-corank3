"""Selecciona incidencias mediante flujo entero con capacidad uno por cabeza."""
from collections import Counter,defaultdict,deque
from itertools import combinations
from random import Random
from perfil_simple import incidence,numerator
from despegar_bosque import UF


def check(ws,blocks,rng):
    lines=len(blocks);m=len(ws)
    uses=[[j for j,row in enumerate(blocks) if p in row] for p in range(m)]
    deficits={q:max(0,sum(len(uses[i])-1 for i in range(m) if ws[i]==q)) for q in set(ws)}
    edges=[]
    for p,L in enumerate(uses):
        vals=L[:];rng.shuffle(vals)
        edges.extend((p,v,vals[rng.randrange(j)]) for j,v in enumerate(vals) if j)
    source=('s',);sink=('t',);adj=defaultdict(dict)
    def arc(a,b,c):
        adj[a][b]=c;adj[b][a]=0
    for q,d in deficits.items():arc(source,('c',q),d)
    for i,(p,u,v) in enumerate(edges):
        arc(('c',ws[p]),('e',i),1);arc(('e',i),('v',u),1);arc(('e',i),('v',v),1)
    for j in range(lines):arc(('v',j),sink,1)
    f=0
    while True:
        queue=deque([source]);pred={source:None}
        while queue and sink not in pred:
            v=queue.popleft()
            for b,c in adj[v].items():
                if c>0 and b not in pred:queue.append(b);pred[b]=v
        if sink not in pred:break
        v=sink
        while pred[v] is not None:
            a=pred[v];adj[a][v]-=1;adj[v][a]+=1;v=a
        f+=1
    if f!=sum(deficits.values()):return None
    groups=[UF(lines) for _ in ws]
    for i,(p,u,v) in enumerate(edges):
        if adj[('e',i)][('c',ws[p])]:assert groups[p].join(u,v)
    pools={q:[i for i,w in enumerate(ws) if w==q] for q in set(ws)};ids={};result=[]
    for j,L in enumerate(blocks):
        out=[]
        for p in L:
            key=(p,groups[p].root(j))
            if key not in ids:ids[key]=pools[ws[p]].pop()
            out.append(ids[key])
        result.append(tuple(sorted(out)))
    old=numerator(ws,incidence(m,blocks),0);new=numerator(ws,incidence(m,result),0)
    assert old==new
    graph=UF(m+lines);extra=[]
    for j,L in enumerate(result):
        for p in L:
            if not graph.join(j,p+lines):extra.append(j)
    assert len({graph.root(j) for j in extra})==len(extra)
    return len(extra)


if __name__=='__main__':
    rng=Random(268355);good=bad=cycles=0
    for j in range(130):
        l=rng.randrange(3,12);blocks=[(i,(i+1)%l,i+l) for i in range(l)]
        ws=list(range(1,2*l+1)) if not j%3 else [rng.randint(1,7) for p in range(l*2)]
        if j%2:
            n=len(ws);ws+=ws[:rng.randrange(2,6)]
            for _ in range(rng.randrange(3)):
                want=tuple(sorted(rng.sample(range(len(ws)),3)))
                if all(len(set(want)&set(L))<=1 for L in blocks):blocks.append(want)
        ans=check(ws,blocks,rng)
        if ans is None:bad+=1
        else:good+=1;cycles+=ans
    print('Geometrías',good+bad,'representantes completos',good,'componentes con polígono',cycles,'perfiles pendientes',bad)
