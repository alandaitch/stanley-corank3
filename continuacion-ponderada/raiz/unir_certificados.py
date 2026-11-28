"""Construye la unión por bloques de ideales puros ponderados, con tres órdenes distintos por bloque."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate,combinations,permutations
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'local'))
from tres_centros_universal import certificate
from tres_rectas_libres import verifica_vector

def make(rng,n):
    w=[rng.randint(1,4) for _ in range(n)];center=[rng.randint(1,6) for _ in range(3)]
    rows=[];seen=set()
    for c in range(3):
        vs=list(range(n));rng.shuffle(vs);row=[]
        for x,y in zip(vs[::2],vs[1::2]):
            e=tuple(sorted((x,y)))
            if e not in seen and rng.random()<.85:seen.add(e);row.append(e)
        rows.append(row)
    core,walls,(a,b,c),mode=certificate(w,rows,rng)
    dims=(center[c],center[b],center[a]);V=sum(w)
    ap=[tuple(x+y for x,y in zip(u,dims)) for u in core]
    for cuts,(i,x,y) in zip(walls,((2,0,1),(1,2,0),(0,2,1))):
        for z in sorted(set(cuts)-{0,V}):
            u=list(dims);u[x]+=z;u[y]+=V-z;ap.append(tuple(u))
        u=list(dims);u[i]+=V;ap.append(tuple(u))
    tr=[(j,3+v,3+t) for j,g in enumerate(rows) for v,t in g]
    return center+w,ap,tr

def free_order(w,boxes,xdim,ydim):
    V=sum(w);intervals={(p[xdim],V-p[ydim]) for p in boxes}
    @lru_cache(None)
    def cover(rest):
        if not rest:return ()
        old=V-sum(rest)
        for i,a in enumerate(rest):
            if i and rest[i-1]==a:continue
            if any(old<x and y<old+a for x,y in intervals):continue
            tail=cover(rest[:i]+rest[i+1:])
            if tail is not None:return (a,)+tail
        return None
    word=cover(tuple(sorted(w)));assert word is not None
    return word

def build(blocks):
    totals=[sum(w) for w,I,T in blocks];P=[0,*accumulate(totals)];V=P[-1]
    orders=[(free_order(w,I,0,1),free_order(w,I,2,1),free_order(w,I,0,2)) for w,I,tr in blocks]
    boxes=[];lines=[];weights=[]
    for i,(w,I,tr) in enumerate(blocks):
        lines.extend(tuple(v+len(weights) for v in t) for t in tr);weights.extend(w)
        boxes.extend((P[i]+x,y,V-P[i+1]+z) for x,y,z in I)
        for j in range(i+1,len(blocks)):
            for x in accumulate(orders[i][0]):
                for z in accumulate(orders[j][1]):
                    width=P[j+1]-P[i]-x-z
                    if width:boxes.append((P[i]+x,width,V-P[j+1]+z))
    # Comprueba las tres paredes libres que hereda el resultado sin búsqueda adicional.
    for k,(X,Y) in enumerate(((0,1),(2,1),(0,2))):
        word=[v for group in (orders[::-1] if k==1 else orders) for v in group[k]]
        cuts=tuple(accumulate(word))[:-1]
        assert all(any(x[X]<=d<=V-x[Y] for d in cuts) for x in boxes)
    return verifica_vector(boxes,weights,lines),len(boxes)
def main():
    rng=Random(981735);stats=Counter()
    for trial in range(84):
        blocks=[make(rng,rng.randrange(3,9)) for _ in range(rng.randint(2,5))]
        vol,boxes=build(blocks)
        stats.update(espacios=1,componentes=len(blocks),cajas=boxes,monomios=vol)
    print(dict(stats))
if __name__=='__main__':main()
