"""Enumera por área residual y controla ambas orientaciones, usando sólo enteros."""
from functools import cache
from collections import Counter
from math import comb

def triple_bound(n):
    total=n*((n-1)//2)//3
    return total-int(n%6==5)

def baseline(a,b,x):
    v,rem=divmod(b,3)
    paid=max(0,x-(a//3)*rem)
    return a*v-3*((paid+2)//3)

@cache
def by_vertices(a,b):
    # Fila por vértice: mayor cantidad de triples opuestas compatibles con sus incidencias.
    maxdeg=min(b,(a-1)//2)
    row=[0]
    for _ in range(a):
        nx=[-1]*(len(row)+maxdeg)
        for z,best in enumerate(row):
            for deg in range(maxdeg+1):nx[z+deg]=max(nx[z+deg],best+(b-deg)//3)
        row=nx
    return row

def repair(a,b,x,y):
    d=y-baseline(a,b,x)
    assert d>0
    u=a//3;q,s=divmod(b,3)
    if x<=s*u:return False
    extra=x-s*u
    sizes=[s+max(0,min(3*q,extra-i*3*q)) for i in range(u)]
    slots=[z for z in range(s,b,3) if 3*sum(n>z for n in sizes)<a]
    if sum(z>0 for z in slots)<2*d:return False
    F=len(slots)+d
    M=comb(b,2)//3
    Q=min((M-y)//2,b*((b-1)//3)//4)
    pool=sum(1 for x0 in range(2,b-2,2) for y0 in range(b-2-x0))
    centers=sum(1 for x0 in range(2,b-3,2) for y0 in range(0,b-3-x0,2))
    return Q<=centers and M-F<=pool and F<=y

st=Counter()
for h in range(4,37):
 for l in range(4,37):
    xmax=min(l*(h//3),triple_bound(h))
    ymax=min(h*(l//3),triple_bound(l))
    for x in range(xmax+1):
        # Borde = hl−3(x+y)≤7; el resto siempre cabe por la primera cota.
        for y in range(max(0,(h*l-7+2)//3-x),min(ymax,h*l//3-x)+1):
            if y<=baseline(h,l,x) or x<=baseline(l,h,y):continue
            st['fallan_ambas_tiras']+=1
            a=by_vertices(h,l);b=by_vertices(l,h)
            if 3*x>=len(a) or 3*y>=len(b) or y>a[3*x] or x>b[3*y]:continue
            assert repair(h,l,x,y) or repair(l,h,y,x),(h,l,x,y)
            st['pasan_borde']+=1
print(dict(st))
