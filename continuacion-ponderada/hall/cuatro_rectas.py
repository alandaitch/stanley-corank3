"""Cuatro rectas ponderadas. Slabs iniciales, ampliaciones, sitios y control por incidencias."""
from itertools import combinations
from random import Random
from collections import Counter
from rev_tres_designadas import E,hsites
from dos_pesos_mixtos import lineas_completas

def seed(w,sides,line4):
    lines=lineas_completas(len(w),[L for L in sides+[line4] if len(L)>2]);I=set();future=[]
    for i in range(3):
        r=(i+2)%3;j=(i+1)%3;by_r=sides[r]-{i};by_j=sides[i]-{i}
        groups=[[r]+sorted(by_r-{r})]+[sorted(t-{i}) for t in lines if i in t and t-{i} not in (by_r,by_j)]+[sorted(by_j)]
        assert {tuple(sorted(g)) for g in groups}=={tuple(sorted(t-{i})) for t in lines if i in t}
        lower=E(w,groups)
        for X,Y in lower:
            for z in range(w[i]):
                v=[0]*3;v[i]=z;v[r]=X;v[j]=Y;I.add(tuple(v))
        future.append([[v] for g in groups[:-1] for v in g]+[sorted(sides[i])])
    hsites(I,w,sides+[line4]);return I,future

def step(I,w,axis,groups,a):
    r=(axis+2)%3;j=(axis+1)%3;wall=E(w,groups)
    assert all((v[r],v[j]) in wall for v in I)
    I={tuple(t+a*(k==axis) for k,t in enumerate(v)) for v in I}
    for X,Y in wall:
        for z in range(a):
            v=[0]*3;v[axis]=z;v[r]=X;v[j]=Y;I.add(tuple(v))
    return I

def run(r,s):
    common=r.choice([None,None,0,1,2]);w=[r.randint(0,4) for _ in range(3)];sides=[{i,(i+1)%3} for i in range(3)];line4=set() if common is None else {common}
    for i,L in enumerate(sides):
        if common in L or not r.randrange(3):continue
        point=len(w);w.append(r.randint(1,5));L.add(point);line4.add(point)
    for _ in range(r.randint(2,4)):line4.add(len(w));w.append(r.randint(1,4))
    I,order=seed(w,sides,line4);total=len(I)
    for t in range(r.randrange(2,8)):
        axis=r.randrange(3);a=r.randint(1,4);i=len(w)
        I=step(I,w,axis,order[axis],a)
        for j,g in enumerate(order):
            if j==axis:next(q for q in g if set(q)==sides[j]).append(i)
            elif axis==(j+2)%3:g.insert(0,[i])
            else:g.append([i])
        sides[axis].add(i);w.append(a);hsites(I,w,sides+[line4]);total+=len(I)
    # Los ejes se conservan también después de extender la última vez.
    for j in range(3):assert all((v[(j+2)%3],v[(j+1)%3]) in E(w,order[j]) for v in I)
    axis=r.randrange(3);single=[[u] for g in order[axis] for u in g]
    for _ in range(r.randrange(1,4)):
        a=r.randint(1,4);I=step(I,w,axis,single,a);single.append([len(w)]);w.append(a);hsites(I,w,sides+[line4]);total+=len(I)
    s.update(espacios=1,monomios=total,concurrencia_triple=int(common is not None))
def main():
    r=Random(44715);s=Counter()
    for _ in range(90):run(r,s)
    print(dict(s))
if __name__=='__main__':main()
