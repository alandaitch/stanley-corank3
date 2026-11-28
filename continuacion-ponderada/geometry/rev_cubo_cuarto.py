"""Proyección literal de ocho ortantes y pegado de una cuarta clase."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate,combinations,product
from random import Random
from nbc import href

def staircase(row):
    total=sum(row)
    return {(i,j) for p in list(accumulate(row))[:-1] for i in range(p) for j in range(total-p)}

def try_case(m,b,rng,stats):
    B=(0,1,2);p=3;core=set(range(4,4+m));pts=set(range(4+m));lines=[]
    pool=list(combinations(sorted(pts),3));rng.shuffle(pool)
    for t in pool:
        u=set(t)
        if u==set(B) or u<=core:continue
        if all(len(v&u)<=1 for v in lines) and rng.random()<0.13:lines.append(u)
    for pair in combinations(sorted(pts),2):
        if not any(set(pair)<=l for l in lines):lines.append(set(pair))
    assert all(sum(set(pair)<=l for l in lines)==1 for pair in combinations(sorted(pts),2))
    w=[rng.randrange(1,8) for _ in range(4)]+[b]*m;W=b*m
    def shared(i,j):
        return core&next(l for l in lines if {i,j}<=l)
    def groups(i,S):
        return [l&S for l in lines if i in l and l&S]
    initial={v for v in product(range(b*(m-2)),repeat=3) if sum(t//b for t in v)<=m-3}
    G={tuple(v[i]+w[i] for i in B) for v in initial};middle=None
    for i in B:
        j,k=sorted(set(B)-{i})
        lo,hi=shared(i,j),shared(i,k)
        gr=[g for g in groups(i,core) if g!=lo and g!=hi];rng.shuffle(gr)
        v=[len(g)*b for g in gr]
        if i==0:middle=v
        row=([len(lo)*b] if lo else [])+v+([len(hi)*b] if hi else [])
        face=staircase(row)
        for (x,y),t in product(face,range(w[i])):
            a=[0]*3;a[i]=t;a[j]=x+w[j];a[k]=y+w[k];G.add(tuple(a))
    for i,j in combinations(B,2):
        k=next(iter(set(B)-{i,j}))
        for x,y,z in product(range(w[i]),range(w[j]),range(W-len(shared(i,j))*b)):
            a=[0]*3;a[i]=x;a[j]=y;a[k]=z+w[k];G.add(tuple(a))
    G.update(product(*(range(w[i]) for i in B)))
    a,c=len(shared(0,1)),len(shared(0,2))
    row=[w[1]+b*a,*middle,w[2]+b*c]
    shadow={(y,z) for x,y,z in G}
    assert shadow=={(y,z) for x,y,z in G if x==0}==staircase(row)
    stats['proyecciones']+=1;stats[f'g{a}{c}']+=1;stats['celdas_cubicas']+=len(G)
    # Busca una fila de p mediante todos los cortes internos de su orden.
    parts=sorted(sum(w[v] for v in group) for group in groups(p,pts-{p}))
    # Anchos para las dos coordenadas de la nueva pared.
    upper=list(accumulate(row))[:-1]
    @lru_cache(None)
    def choose(left):
        if not left:return ()
        at=sum(parts)-sum(left)
        for i,part in enumerate(left):
            nxt=at+part
            if any(at<u and nxt>u+w[0] for u in upper):continue
            res=choose(left[:i]+left[i+1:])
            if res is not None:return (part,)+res
        return None
    order=choose(tuple(parts))
    if order is None:return
    wall=staircase(order);assert shadow<=wall
    total={(x+w[p],y,z) for x,y,z in G}|{(x,y,z) for x in range(w[p]) for y,z in wall}
    levels=Counter(map(sum,total));assert [levels[i] for i in range(sum(w)-2)]==href(lines,w)
    for u in total:
        if sum(u)==sum(w)-3:continue
        assert any(tuple(x+(i==j) for j,x in enumerate(u)) in total for i in B)
    stats['pegados']+=1;stats['monomios_totales']+=len(total)

def main():
    rng=Random(821);st=Counter()
    for m in range(4,10):
        for b in (1,2,3):
            for i in range(14):try_case(m,b,rng,st)
    print(dict(st))
if __name__=='__main__':main()
