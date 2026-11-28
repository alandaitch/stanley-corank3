"""Geometrías racionales. Conteo exacto de todas las rectas en grillas afines."""
from collections import Counter
from math import comb,gcd,isqrt
from itertools import combinations


def contar(m,n):
    h=Counter()
    for dx in range(1,n):
        for dy in range(m):
            if gcd(dx,dy)!=1:continue
            limit=1+min((n-1)//dx,(m-1)//dy if dy else n)
            def seg(k):return max(n-(k-1)*dx,0)*max(m-(k-1)*dy,0)
            for k in range(2,limit+1):
                h[k]+=(1 if dy==0 else 2)*(seg(k)-2*seg(k+1)+seg(k+2))
    W=m*n;V=W-m;P=comb(n,2)*m*m
    assert sum(comb(k,2)*a for k,a in h.items())==P
    large=[k for k,a in h.items() if (k-1)**2>=64*W for _ in range(a)]
    assert set(large)<= {n} and len(large) in (0,m)
    hmin=isqrt(64*W);hmin+=hmin*hmin<64*W
    if large:
        count=len(large)
        assert count*(hmin*hmin-V)<=V*(hmin-1)
        assert sum(k-1 for k in large)<=V+comb(count,2)
        if count>=2:
            widths=[sum(k-1 for k in large[j::3]) for j in range(3)]
            assert all(a+b<=V for a,b in combinations(widths,2))
            tris=[]
            for j,(x,y) in enumerate(((0,0),(V-widths[1],0),(0,V-widths[2]))):
                for k in large[j::3]:
                    tris.append((x,y,k-2));x+=k-1
            for x,y,d in tris:assert x+y+d<V
            for (x,y,d),(a,b,e) in combinations(tris,2):
                assert max(x,a)+max(y,b)>min(x+y+d,a+b+e)
    S=P-sum(comb(k,2) for k in large);loss=sum(k-1 for k in large)
    assert 32*S>=W*W
    residual=sum((k-1)*a for k,a in h.items())-loss
    assert residual>=m*V-loss and residual>=(n-1)*(W-n)-loss
    return W,len(large),sum(h.values()),residual


def main():
    cases=[contar(m,m*t+1) for m in range(2,16) for t in (23,69,91)]
    print('Grillas racionales',len(cases),'puntos hasta',max(x[0] for x in cases))
    print('Rectas genuinas',sum(x[2] for x in cases),'largas colocadas',sum(x[1] for x in cases))
    print('Suma de longitudes menos uno no reservadas',sum(x[3] for x in cases))
if __name__=='__main__':main()
