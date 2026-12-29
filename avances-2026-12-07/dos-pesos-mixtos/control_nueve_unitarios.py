"""Parte finita de Nueve unitarios. Solo aritmética entera."""
from math import comb
from collections import Counter
from functools import lru_cache

counts = Counter()


def ceildiv(n,d):
    return -((-n)//d)


def ends(u,a,z,top):
    v = u-a
    c = max(2,min(a,v+1))
    k = v+2*z
    b = (z if v==0 else k+comb(v,2)) if top else 0
    W = u+2*(b+z)-4
    f2 = 2*v*(b-1)+2*u*z-c*k
    R = v*(2*a+v-1)
    return (f2-2*(W+k-2), 2*f2+3*(v-k-R)+7-2*(W+k))


def bounds(u,d,a,b,c):
    # Recta con a unitarios y b dobles, hasta c unitarios en cualquier otra.
    v,z = u-a,d-b
    s = v+z
    k = v+2*z
    W = u+2*d-4
    K = min(W,k)
    return max(v*(b-1)+u*z-(max(c,2)*K)//2,
               a*s-comb(s,2)+v*(a+b-1),
               (a-2)*z+v*(a+b-2),
               ceildiv((a-1)*k,3)+v*(a+b-1),
               ceildiv(u*W-a*(W-K)-c*K,3))


@lru_cache(None)
def slope(c,B):
    if B==0:
        return 0
    return max([2*B]+[i*(B+2-i) for i in range(3,c+1)])


def finite(u,a,z,b):
    d = b+z
    W = u+2*d-4
    v = u-a
    k = v+2*z
    K = min(k,W)
    c = min(a,v+1)
    R = v*(2*a+v-1)
    f = bounds(u,d,a,b,c)
    g = max(0,f+v-K-R)
    if f>=W+K-2 and f+3*g+7>=2*(W+K):
        counts['criterio inicial'] += 1
        return
    counts['refinamientos'] += 1
    for B in range(W-K,W-5):
        T = W-B
        if B==0:
            # Todas las rectas tienen masa a lo sumo cuatro.
            counts['sin cortes'] += 1
            continue
        if B>W-K and B>c+2*(z+1)-4:
            continue
        pf = v*(b-1)+u*z-(slope(c,B)*K)//(2*B)
        values = []
        for h in range(a+1):
            if (B-h)%2:
                continue
            j = (B+4-h)//2
            if not 0<=j<=d or u+d-h-j<6:
                continue
            if B>W-K and (h>c or j>z+1):
                continue
            values.append(bounds(u,d,h,j,min(a,u-h+1)))
        if not values:
            continue
        F = max(f,pf,min(values))
        G = max(g,F+v-K-R)
        assert F>=W+T-2,(u,a,z,b,B,'colores',F,W+T-2)
        if W%2:
            odd = max(B*(B%2),(W-K)*((W-K)%2))
            extra = max(0,T+B%2-2*max(1,odd)-1)
        else:
            extra = G
        # Para W par solo se usa que 2L <= 2W + g, absorbiendo g.
        twice = min(2*(W+T),2*W+extra)
        budget = F+3*G+7
        patches = int(T>=11 or (B>=8 and T>=8))+int(T>=17)
        need = max(0,ceildiv(twice-budget,24))
        assert need<=patches,(u,a,z,b,B,'cuadrados',F,G,twice,need)
        counts['tandas '+str(need)] += 1


def run():
    for u in range(9,40):
        for a in range(2,u+1):
            v = u-a
            for top in (False,True):
                p = ends(u,a,112,top)
                q = ends(u,a,113,top)
                for i in range(2):
                    if i==0 and (u,a)==(9,5):
                        continue
                    assert q[i]>=p[i]>=0
                    counts['extremos afines'] += 1
            for z in range(max(0,6-v),112):
                k = v+2*z
                limit = z if v==0 else k+comb(v,2)
                for b in range(limit+1):
                    if z+b>=3:
                        finite(u,a,z,b)
    for name,total in sorted(counts.items()):
        print(name,total)


if __name__=='__main__':
    assert __debug__
    run()
