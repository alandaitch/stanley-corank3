"""Orientación equilibrada y control del ideal por columnas para pesos libres."""
from itertools import combinations
from collections import Counter,defaultdict
from random import Random
from rev_minimo_triple import audit

def balance(edges):
    dummy=-1;neighbors=defaultdict(list)
    def add(u,v):neighbors[u].append(v);neighbors[v].append(u)
    for x,y in edges:add(x,y)
    for x in list(neighbors):
        if len(neighbors[x])%2:add(dummy,x)
    arcs=[]
    for start in list(neighbors):
        stack=[start]
        while stack:
            u=stack[-1]
            if neighbors[u]:
                v=neighbors[u].pop();neighbors[v].remove(u);stack.append(v)
                if dummy not in (u,v):arcs.append((u,v))
            else:stack.pop()
    inc=Counter(v for u,v in arcs);out=Counter(u for u,v in arcs)
    assert all(abs(inc[u]-out[u])<=1 for u in set(inc)|set(out))
    return arcs

def test(w,h,tr):
    l=len(w)-h;L=list(range((h+1)//2));R=list(range(len(L),h));lo=set(range(h,h+l));slack=l-h
    H2={frozenset(set(t)-lo) for t in tr if len(set(t)-lo)==2};H1=Counter(next(iter(set(t)-lo)) for t in tr if len(set(t)-lo)==1)
    b=w[-1];extra=list(range(h+h,len(w)));order=[i for u in L for i in (u,h+u)]+extra+[i for u in reversed(R) for i in (h+u,u)];pos={v:i for i,v in enumerate(order)}
    cross=[(next(u for u in e if u in L),next(v for v in e if v in R)) for e in H2 if set(e)&set(L) and set(e)&set(R)]
    arcs=balance(cross)
    if l==h and h%2:
        deep=L[-1];incoming=sum(v==deep for _,v in arcs)
        if 2*incoming>sum(deep in e for e in cross):arcs=[(v,u) for u,v in arcs]
    outs=defaultdict(set)
    for src,dst in arcs:outs[dst].add(h+src)
    cells={}
    def select(x,y,m):
        i,j=sorted((pos[x],pos[y]));assert i+1<j and (i,j-1) not in cells;cells[i,j-1]=m
    for e in H2:select(*sorted(e),b)
    for u in range(h):
        pu=pos[h+u];direction=1 if u in L else -1;available=[x for x in sorted(lo) if direction*(pos[x]-pu)>0 and x not in outs[u]];assert len(available)>=H1[u]
        for target in available[:H1[u]]:select(u,target,b)
    slots=[(x,y) for j,x in enumerate(extra) if j%2==0 for y in extra[j+2:]]
    need=sum(set(t)<=lo for t in tr);assert need<=len(slots)
    for x,y in slots[:need]:select(x,y,b)
    return audit(w,tr,order,cells)
def main():
    r=Random(780021);stats=Counter()
    for _ in range(290):
        h=r.randint(1,12);l=r.choice((h,h,h+1,h+r.randrange(3,11)));b=r.randint(1,5);w=r.choices(range(b+1,b+15),k=h)+[b]*l;triples=[];used=set();cap=(l-h-1)**2//4
        cand=list(combinations(range(h+l),3));r.shuffle(cand)
        for t in cand:
            if t[-1]<h or (t[0]>=h and not cap):continue
            ps=set(combinations(t,2))
            if ps.isdisjoint(used) and r.randrange(4):
                triples.append(t);used|=ps;cap-=t[0]>=h
        if len(w)<3 or len(w)==3 and triples:continue
        val=test(w,h,triples);stats.update(espacios=1,triples=len(triples),monomios=val,triples_minimas=sum(t[0]>=h for t in triples),frontera_impar=int(l==h and l%2))
    print(dict(stats))
if __name__=='__main__':main()
