"""Busca un bosque de representantes por intercambio gráfico y coloreado."""
from collections import Counter,deque
from itertools import combinations
from random import Random
from perfil_simple import incidence,numerator


class UF:
    def __init__(self,n):self.p=list(range(n))
    def root(self,i):
        while self.p[i]!=i:
            self.p[i]=self.p[self.p[i]];i=self.p[i]
        return i
    def join(self,a,b):
        a,b=self.root(a),self.root(b)
        if a==b:return False
        self.p[b]=a;return True


def solve(ws,blocks,repair=False):
    inventory=Counter(ws);S=[Counter(ws[u] for u in B) for B in blocks]
    demand=Counter()
    for w,g in inventory.items():
        need=sum(s[w] for s in S)-g
        if need>0:demand[w]=need
    colors=list(demand);l=len(S)
    edges=[(i,j,w) for w in demand for i,j in combinations([k for k,s in enumerate(S) if s[w]],2)]
    def graphic(sub):
        d=UF(l);return all(d.join(edges[i][0],edges[i][1]) for i in sub)
    def partition(sub):
        count=Counter(edges[i][2] for i in sub)
        return all(q<=demand[x] for x,q in count.items())
    gap=0
    for mask in range(1,1<<len(colors)):
        cols={w for j,w in enumerate(colors) if mask>>j&1};d=UF(l)
        rank=sum(d.join(i,j) for i,j,w in edges if w in cols)
        gap=max(gap,sum(demand[w] for w in cols)-rank)
    forest=set();want=sum(demand.values());all_edges=set(range(len(edges)))
    while len(forest)<want:
        outside=all_edges-forest;queue=deque(a for a in outside if graphic(forest|{a}))
        pred={a:None for a in queue};last=None
        while queue:
            a=queue.popleft()
            if a not in forest and partition(forest|{a}):last=a;break
            if a in forest:
                reach=[b for b in outside-pred.keys() if graphic(forest-{a}|{b})]
            else:reach=[b for b in forest-pred.keys() if partition(forest-{b}|{a})]
            for b in reach:queue.append(b);pred[b]=a
        if last is None:break
        while last is not None:forest^={last};last=pred[last]
        assert graphic(forest) and partition(forest)
    assert gap==want-len(forest)
    if repair:
        return list((demand-Counter(edges[i][2] for i in forest)).elements())
    if gap:return None
    slots=[[(w,t) for w,k in s.items() for t in range(k)] for s in S]
    offset=[];tot=0
    for row in slots:offset.append(tot);tot+=len(row)
    f=UF(tot)
    for a in forest:
        u,v,x=edges[a]
        assert f.join(offset[u]+slots[u].index((x,0)),offset[v]+slots[v].index((x,0)))
    pool={w:[i for i,x in enumerate(ws) if x==w] for w in inventory}
    names={};new=[]
    for j,row in enumerate(slots):
        L=[]
        for k,(w,t) in enumerate(row):
            key=f.root(offset[j]+k)
            if key not in names:names[key]=pool[w].pop()
            L.append(names[key])
        new.append(tuple(sorted(L)))
    # Prueba independiente de que el grafo de incidencia es realmente acíclico.
    incforest=UF(l+len(ws))
    assert all(incforest.join(j,l+i) for j,L in enumerate(new) for i in L)
    assert numerator(ws,incidence(len(ws),blocks),0)==numerator(ws,incidence(len(ws),new),0)
    return len(forest)


def run():
    rng=Random(175316);n_ok=n_fail=n_added=gain=0
    for case in range(240):
        m=rng.randrange(6,14);ws=[rng.randrange(1,5) for i in range(m)];pairs=set();blocks=[]
        for z in range(3*m):
            B=tuple(sorted(rng.sample(range(m),rng.randint(3,min(m,5)))))
            old=set(combinations(B,2))
            if pairs&old:continue
            pairs|=old;blocks.append(B)
        if not blocks:continue
        result=solve(ws,blocks)
        if result is None:n_fail+=1
        else:n_ok+=1;gain+=result
        extra=solve(ws,blocks,repair=True);n_added+=len(extra)
        ws+=extra;result=solve(ws,blocks)
        assert result is not None
    print('Espacios ya cubiertos',n_ok,'obstruidos inicialmente',n_fail,
          'centros identificados ahorrados',gain,'mínimo total de clases añadidas',n_added)


if __name__=='__main__':run()
