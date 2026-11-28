"""Exhaustión entera de cupos para 1..36 clases por color, sin dependencias externas."""
from collections import Counter
from functools import lru_cache
from math import comb

def maximo_rectas(n):
    return n*((n-1)//2)//3-int(n%6==5)

@lru_cache(None)
def cupos_locales(h,l):
    lim=min(l,(h-1)//2);dp=[0]
    for _ in range(h):
        vals=[-1]*(len(dp)+lim)
        for i,v in enumerate(dp):
            for d in range(lim+1):vals[i+d]=max(vals[i+d],v+(l-d)//3)
        dp=vals
    return dp

def locales(h,l,x,y):
    a,b=cupos_locales(h,l),cupos_locales(l,h)
    return 3*x<len(a) and 3*y<len(b) and y<=a[3*x] and x<=b[3*y]

def base(h,l,x,y):
    u=h//3;v,s=divmod(l,3)
    return y+3*((max(0,x-s*u)+2)//3)<=h*v

def borde(h,l,x,y):
    u=h//3;v,s=divmod(l,3);pref=[0]*u;left=x
    for i in range(u):pref[i]=min(s,left);left-=pref[i]
    for i in range(u):inc=min(l-pref[i],left);pref[i]+=inc;left-=inc
    assert left==0
    col=list(range(s,l,3));cap=[h-3*sum(p>j for p in pref) for j in col]
    d=y-sum(cap);assert 1<=d<=3
    guardias=sum(n>0 and j>0 for j,n in zip(col,cap));m=l;D=m-3
    if guardias<2*d:return False
    f=sum(n>0 for n in cap)+d;assert f<=y
    qmax=min((comb(m,2)//3-y)//2,m*((m-1)//3)//4)
    centros=sum(1 for z in range(2,D,2) for x in range(0,D-z,2))
    altos=sum(D-z+1 for z in range(2,D+1,2))
    return centros>=qmax and altos>=comb(m,2)//3-f

def main():
    stats=Counter()
    for h in range(1,37):
        for l in range(1,37):
            for x in range(1,1+min((h//3)*l,maximo_rectas(h))):
                for y in range(1,1+min((l//3)*h,maximo_rectas(l),(h*l-3*x)//3)):
                    stats['perfiles de pares']+=1
                    if base(h,l,x,y) or base(l,h,y,x):continue
                    stats['fallan ambas tiras']+=1
                    if not locales(h,l,x,y):continue
                    stats['subsisten por grados']+=1
                    assert borde(h,l,x,y) or borde(l,h,y,x),(h,l,x,y)
                    stats['cubiertos por un borde']+=1
    print(dict(stats))
if __name__=='__main__':main()
