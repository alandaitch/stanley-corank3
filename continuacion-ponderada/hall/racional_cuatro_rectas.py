"""Dos incidencias racionales, generadas y controles de sus puntos por determinantes."""
from itertools import combinations
from random import Random
from math import gcd
from cuatro_rectas import seed,step,hsites
def cross(a,b):return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
def norm(v):
    d=gcd(*v);v=tuple(z//d for z in v);return v if next(z for z in v if z)>0 else tuple(-z for z in v)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def run(common):
    rng=Random(8231+common);eq=[(0,0,1),(1,0,0),(0,1,0),((1,1,1) if not common else (0,1,1))];pts=[norm(cross(eq[(i-1)%3],eq[i])) for i in range(3)];sides=[{i,(i+1)%3} for i in range(3)];f=set()
    for i in range(3):
        p=norm(cross(eq[i],eq[3]))
        if p not in pts:pts.append(p)
        j=pts.index(p);sides[i].add(j);f.add(j)
    def fresh(l):
        while True:
            u=tuple(rng.randrange(1,90) for _ in range(3))
            p=norm(cross(l,u)) if l is not None else norm(u)
            if p in pts or any(eq0!=l and not dot(eq0,p) for eq0 in eq):continue
            if any(not dot(line,p) for x,y in combinations(pts,2) if (line:=norm(cross(x,y)))!=l):continue
            pts.append(p);return len(pts)-1
    for _ in range(2):f.add(fresh(eq[3]))
    w=[rng.randint(1,5) for _ in pts];I,groups=seed(w,sides,f)
    for i in (0,2,1,0,2,1):
        v=fresh(eq[i]);a=rng.randint(1,5);I=step(I,w,i,groups[i],a)
        for j,L in enumerate(groups):
            if j==i:next(q for q in L if set(q)==sides[i]).append(v)
            elif i==(j+2)%3:L.insert(0,[v])
            else:L.append([v])
        sides[i].add(v);w.append(a)
    singles=[[x] for g in groups[0] for x in g]
    for _ in range(2):
        v=fresh(None);a=rng.randint(1,5);I=step(I,w,0,singles,a);w.append(a);singles.append([v])
    actual=set()
    for u,v in combinations(pts,2):
        normal=norm(cross(u,v))
        collinear=frozenset(i for i,point in enumerate(pts) if not dot(normal,point))
        if len(collinear)>2:actual.add(collinear)
    assert actual==set(map(frozenset,sides+[f]));hsites(I,w,list(actual));print('concurrencia triple',common,'puntos',pts,'pesos',w,'volumen',len(I))
if __name__=='__main__':
    for c in (0,1):run(c)
