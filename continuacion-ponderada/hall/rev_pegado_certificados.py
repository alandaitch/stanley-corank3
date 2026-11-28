"""Dos bloques con articulación y cadenas disjuntas. Contraste por columnas y polinomios."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from dos_pesos_mixtos import hgeo,lineas_completas

def block(ids,w,r):
    V=sum(w[i] for i in ids);P=[0,*accumulate(w[i] for i in ids)]
    if len({w[i] for i in ids})==1:
        seen=set();lines=[];triples=list(combinations(ids,3));r.shuffle(triples)
        for t in triples:
            used=set(combinations(sorted(t),2))
            if not used&seen and r.randrange(3):lines.append(t);seen|=used
        D=len(ids)-3;c=w[ids[0]];top=[(x,y,D-x-y) for x in range(D+1) for y in range(D-x+1)]
        legal=[u for u in top if (u[0]+2*u[1])%3];removed=set(r.sample(legal,len(lines)))
        return [tuple((z+1)*c for z in t) for t in top if t not in removed],lines
    selected=[];taken=set()
    for s in r.sample(range(len(ids)-2),len(ids)-2):
        pairs=set(combinations(sorted(ids[s:s+3]),2))
        if not pairs&taken and r.randrange(4):selected.append(s);taken|=pairs
    skip={(i+1,i+2) for i in selected}
    apex=[(P[i],P[j]-P[i],V-P[j]) for i,j in combinations(range(1,len(ids)),2) if (i,j) not in skip]
    return apex,[tuple(ids[i:i+3]) for i in selected]
def height(boxes):
    grid={}
    for X,Y,Z in boxes:
        for x in range(X):
            for z in range(Z):
                grid[x,z]=max(grid.get((x,z),0),Y)
    return grid
def vector(grid,n):
    coeff=Counter()
    for (x,z),y in grid.items():coeff[x+z]+=1;coeff[x+y+z]-=1
    return list(accumulate(coeff[i] for i in range(n-2)))
def articul(r):
    c=r.randint(1,9);na=r.randrange(4,8);nb=r.randrange(4,8);n=na+nb-1
    w=[r.randint(1,6) for _ in range(n)];w[0]=c
    if r.randrange(3)==0:w=[c]*n
    a=[*range(1,na),0];b=[0,*range(na,n)];A=sum(w[i] for i in a);B=sum(w[i] for i in b);W=A+B-c
    Ia,La=block(a,w,r);Ib,Lb=block(b,w,r);ha=height(Ia);hb=height(Ib)
    xp=list(accumulate(w[i] for i in a[:-1]));zp=list(accumulate(w[i] for i in b[:0:-1]))
    boxes=[(x,y,z+B-c) for x,y,z in Ia]+[(x+A-c,y,z) for x,y,z in Ib]
    boxes += [(x,W-x-z,z) for x in xp for z in zp]
    grid=height(boxes)
    for x in range(W):
        for z in range(W):
            if x<A-c and z<B-c:
                nx=next(i for i in xp if i>x);nz=next(i for i in zp if i>z)
                expected=A-nx+B-nz-c
            elif x<A-c:expected=ha.get((x,z-B+c),0)
            elif z<B-c:expected=hb.get((x-A+c,z),0)
            else:expected=0
            assert grid.get((x,z),0)==expected
    h=vector(grid,W);assert h==hgeo(lineas_completas(n,La+Lb),w)
    assert all(x+y+z==W for x,y,z in boxes)
    return sum(h),bool(any(0 in v for v in La) and any(0 in v for v in Lb))
def disjoint(r):
    m=r.randint(2,5);w=[];ids=[];loc=[];lines=[]
    for _ in range(m):
        k=r.randint(4,7);a=list(range(len(w),len(w)+k));w += [r.randint(1,4) for _ in a]
        I,L=block(a,w,r);loc.append(I);ids.append(a);lines+=L
    W=sum(w);P=[0,*accumulate(sum(w[j] for j in b) for b in ids)]
    boxes=[(P[i]+x,y,W-P[i+1]+z) for i,I in enumerate(loc) for x,y,z in I]
    for i,j in combinations(range(m),2):
        for x in accumulate(w[t] for t in ids[i]):
            for z in accumulate(w[t] for t in reversed(ids[j])):
                Y=P[j+1]-P[i]-x-z
                if Y:boxes.append((P[i]+x,Y,W-P[j+1]+z))
    assert all(sum(p)==W for p in boxes)
    h=vector(height(boxes),W);assert h==hgeo(lineas_completas(len(w),lines),w)
    return sum(h)
def main():
    r=Random(267684);stats=Counter()
    for i in range(125):
        h,common=articul(r);stats.update(articulaciones=1,monomios=h,dos_rectas_por_e=int(common))
    for i in range(80):stats.update(uniones_disjuntas=1,monomios=disjoint(r))
    print(dict(stats))
if __name__=='__main__':main()
