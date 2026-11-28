"""Control exacto de paletas rectangulares y empaquetados triangularmente anidados."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb,lcm
from random import Random
from tercer_rayo_cuatro import vertices,desplazar

def paleta(l):
    h=2*l*l+2
    def v(s):return Fraction(comb(l-s,2), h-s) if s<=l-2 else 0
    fre=[v(j)-2*v(j+1)+v(j+2) for j in range(1,l-1)]
    n=lcm(*(r.denominator for r in fre));parts={j+2:int(x*n) for j,x in enumerate(fre)}
    assert min(parts.values())>=0
    ancho=sum(w*m for w,m in parts.items())
    assert 2*ancho*h<=(2*comb(l,2)-1)*n
    for d in range(1,l-1):
        actual=sum(max(0,w-d)*m for w,m in parts.items())*(h-d)
        assert actual==comb(l-d,2)*n
    return h,n,parts

def familia(vals,d):
    if not vals:return []
    u=2*d+1;p=comb(u+2,2);C=d*(d+1)*(p-1)+3*d+3
    grupos=[(h+d,[(i,h+d,0,0)]) for i,h in enumerate(vals) if h>d]
    todas=[]
    for h in range(1,d+1):
        ids=[i for i,z in enumerate(vals) if z==h]
        while len(ids)>=p:
            pos=[((h+d+1)*x,(h+d+1)*y) for x in range(u+1) for y in range(u+1-x)]
            grupos.append((p*h+d,[(i,h+d,x,y) for i,(x,y) in zip(ids[-p:],pos)]))
            del ids[-p:]
        todas.extend((i,h) for i in ids)
    if todas:
        cur=0;figura=[]
        for i,h in todas:
            figura.append((i,h+d,cur,0));cur+=h+d+1
        s=sum(z for i,z in todas);grupos.append((s+(d+1)*d*(p-1)+2*d+1,figura))
    while len(grupos)>=3:
        gs=grupos[-3:];del grupos[-3:];rad=sum(m-d for m,fig in gs)+d
        grupos.append((rad,vertices(rad,gs)))
    return vertices(sum(vals)+C,grupos)

def main():
    rng=Random(66505);total=0;shapes=0
    for l in range(3,25):
        h,n,parts=paleta(l)
        # Propagar por vecinos en una muestra de cada tipo, incluidos los bordes.
        hist=Counter()
        for w,count in parts.items():
            if count==0:continue
            D={}
            for i in reversed(range(w)):
                for j in reversed(range(h)):
                    D[i,j]=0 if i==w-1 or j==h-1 else 1+min(D[i+1,j],D[i,j+1])
            for d,c in Counter(D.values()).items():hist[d]+=count*c
            total+=w*h
        assert all(hist[d]==n*(l-1-d) for d in range(1,l-1))
    for d in (1,2,3,4,5):
        for i in range(42):
            vals=[rng.randint(1,3*d+1) for j in range(rng.randint(5,180))]
            placed=familia(vals,d);p=comb(2*d+3,2);C=d*(d+1)*(p-1)+3*d+3
            assert len(placed)==len(vals)
            for j,m,x,y in placed: assert m==vals[j]+d and x+y+m<=sum(vals)+C
            for (_,m,x,y),(_,r,z,w) in combinations(placed,2):
                assert max(x,z)+max(y,w)>min(x+y+m,z+w+r)
            shapes+=len(placed)
    print('Longitudes',22,'celdas verificadas en las franjas',total)
    print('Familias de empaquetado',210,'triángulos',shapes)
if __name__=='__main__':main()
