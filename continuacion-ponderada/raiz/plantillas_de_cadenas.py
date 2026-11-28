"""Contrasta Hall para cadenas con soportes y filas prefijados mediante enumeración directa."""
from itertools import product
from random import Random
from collections import Counter

def capacity(rows,J):
    ds=[0]*J;upper=[0]*J
    for line in rows:
        cap=min(line[0],line[1]);length=len(line)-1
        if cap<length:return None
        for i,x in enumerate(line[1:]):
            cap=min(cap-1,x) if i else min(cap,x)
            if cap<length-i:return None
            ds[i]+=1;upper[i]+=cap
    return ds,upper

def witness(rows,R):
    J=len(R);box=capacity(rows,J)
    if box is None:return
    lows,ups=box
    D=[a-b for a,b in zip(R,R[1:]+(0,))]
    if any(x<y for x,y in zip(D,lows)) or any(x>y for x,y in zip(R,ups)):return
    need=[x-y for x,y in zip(D,lows)]
    remaining=[list(range(len(l)-1,0,-1)) for l in rows]
    # Cada casilla de duración j puede recibir una unidad que vive i<=j.
    bins=[]
    for a,line in enumerate(rows):
        C=[min(line[:2])]
        for x in line[2:]:C.append(min(x,C[-1]-1))
        heights=[x-v for x,v in zip(C,remaining[a])]
        for j,(x,y) in enumerate(zip(heights,heights[1:]+[0]),1):
            bins.extend((j,a) for _ in range(x-y))
    bins.sort()
    for i in reversed(range(J)):
        for _ in range(need[i]):
            duration,a=bins.pop()
            assert duration>=i+1
            for j in range(i+1):remaining[a][j]+=1
    return remaining

def values(row):
    def enum(cut,proposed):
        if len(proposed)==len(row)-1:yield tuple(proposed);return
        pos=len(proposed)+1
        for a in range(1,min(cut,row[pos])+1):
            yield from enum(a-1,proposed+[a])
    return enum(row[0],[])

def test():
    rng=Random(30167);st=Counter()
    for _ in range(750):
        rows=[tuple(rng.randint(1,7) for _ in range(rng.randint(2,5))) for k in range(rng.randint(1,3))]
        J=max(map(len,rows))-1
        actual=set(tuple(sum(a[i] for a in p if i<len(a)) for i in range(J)) for p in product(*(values(row) for row in rows)))
        for R in actual:
            sol=witness(rows,R);assert sol is not None
            assert all(sum(a[i] for a in sol if i<len(a))==R[i] for i in range(J))
            st['objetivos_factibles']+=1
        for k in range(30):
            R=tuple(sorted((rng.randrange(21) for _ in range(J)),reverse=True))
            sol=witness(rows,R);assert (sol is not None)==(R in actual)
            st['contrastes_aleatorios']+=1
        st['plantillas']+=1
    print(dict(st))
if __name__=='__main__':test()
