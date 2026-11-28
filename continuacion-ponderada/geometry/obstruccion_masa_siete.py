"""Dos clases dobles y dos rejillas racionales sin alineaciones adicionales."""
from collections import Counter
from itertools import accumulate, combinations,product
from math import gcd
from random import Random

def line(a,b):
    x,y,z=a;u,v,w=b
    coeff=(y*w-z*v,z*u-x*w,x*v-y*u)
    divisor=gcd(*coeff)
    if next(i for i in coeff if i)<0:divisor=-divisor
    return tuple(i//divisor for i in coeff)

def main():
    rng=Random(39867)
    xs=rng.sample(range(5,5000000),10)
    ys=rng.sample(range(2,5000000),8)
    pts=[(x,y,1) for x,y in product(xs[:5],ys[:4])]
    pts.extend((x,y,1) for x,y in product(xs[5:],ys[4:]))
    pts += [(1,0,0),(0,1,0)]
    lines={}
    for i,j in combinations(range(42),2):
        c=line(pts[i],pts[j])
        lines.setdefault(c,set()).update((i,j))
    print('Coordenadas x',xs,'coordenadas y',ys)
    print('Cantidad de rectas por cardinalidad',sorted(Counter(map(len,lines.values())).items()))
    assert sum(1 for c in lines.values() if len(c)>=3)==18
    def parts(q,alive):
        return sorted(sum(1+(i>=40) for i in L&alive if i!=q) for L in lines.values() if q in L and len(L&alive)>1)
    for p,q in ((40,41),(41,40)):
        start=parts(p,set(range(40))|{p})
        finish=parts(q,set(range(42)))
        assert len(set(start))==1 and finish[0]==2 and len(set(finish[1:]))==1
        old=list(accumulate(start))[:-1];fail=[]
        for i in range(len(finish)):
            temp=finish[1:i+1]+[2]+finish[i+1:]
            cs=list(accumulate(temp))[:-1]
            fail.append(next(c for c in old if not any(c<=v<=c+2 for v in cs)))
        print('Orden',p,q,'sitio perdido según posición del dos',fail)

if __name__=='__main__':main()
