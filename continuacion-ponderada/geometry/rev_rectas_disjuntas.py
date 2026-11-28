"""Control por incidencia de rectas disjuntas en cuerpos primos."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from rev_recta_cap import proj


def check(points, lines, family, p, stats):
    total = set.union(*family)
    k = len(family[0]); c = k - 2; d = k - 1
    assert all(l in family or len(l & total) <= 2 for l in lines)
    assert sum(map(len, family)) == len(total)
    rays = [len(l-total) for l in lines if p in l and l-total]
    rays.sort(); n = len(rays); m = rays.count(c); N = comb(n, 2)
    assert m == k*(len(family)-1) and rays.count(d)+m == n
    external = [len(l-total) for l in lines if p not in l and len(l-total)>=2]
    actual = [sum(max(0,t-j-1) for t in external) for j in range(d)]
    base = Counter()
    for j in range(d):
        # Cantidad a distancia j de la frontera superior o derecha.
        for x,y,qty in [(c,c,comb(m,2)),(d,c,m*(n-m)),(d,d,comb(n-m,2))]:
            base[j]+=qty*(max(0,x-j)*max(0,y-j)-max(0,x-j-1)*max(0,y-j-1))
    lam = Fraction(2*N-2*d*n+m*(c+3),2*k)
    mu = Fraction(-m,2)
    for j,answer in enumerate(actual):
        assert answer==base[j]+lam*(2*j+1-d)+(mu*(2*j+1-c) if j<c else 0)
    assert (2*lam).denominator==1
    if m:
        assert lam>=0
        small = comb(m,2); wide = N-small
        forNegative=-mu*(c-1)
        assert forNegative.denominator==1 and forNegative<=small
        correction=max(0,lam-wide)*k
        assert correction.denominator==1 and correction+forNegative<=small
    stats['centros']+=1;stats['tres_rectas']+=len(family)>=3
    stats['semientero']+=lam.denominator==2 or mu.denominator==2
    stats['rectas_exteriores']+=len(external);stats['sitios']+=sum(actual)


def main():
    stats=Counter()
    for q,dim in [(3,3),(5,3),(3,5)]:
        pts,lines=proj(q,dim)
        ids={p:i for i,p in enumerate(pts)}
        for shift in range(3):
            joint=[]
            for pair in range((dim+1)//2):
                coords={(2*pair+shift)%(dim+1),(2*pair+1+shift)%(dim+1)}
                l={ids[p] for p in pts if all(v==0 for i,v in enumerate(p) if i not in coords)}
                assert l in lines
                joint.append(l)
                for p in sorted(l)[:3]:check(pts,lines,joint,p,stats)
    print(dict(stats))
if __name__=='__main__':main()
