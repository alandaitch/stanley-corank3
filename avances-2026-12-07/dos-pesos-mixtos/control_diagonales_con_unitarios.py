"""Controles auxiliares de DIAGONALES_CON_UNITARIOS.md, Python 3."""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
from re import fullmatch

def leer():
    op = []
    for f in ['DOS_DIAGONALES_Y_EDAD_CUATRO.md','DIAGONALES_CON_UNITARIOS.md']:
        for line in Path(__file__).with_name(f).read_text().splitlines():
            if fullmatch('12x[67](?: [0-4]+)+',line):
                a,*rows=line.split()
                w=int(a[-1])
                assert len(rows)==12 and all(len(row)==w for row in rows)
                m={(x,y):int(c) for y,row in enumerate(reversed(rows)) for x,c in enumerate(row)}
                assert all(v for (x,y),v in m.items() if min(x,y)==0)
                assert all(v<=2 for (x,y),v in m.items() if x==w-1 or y==11)
                assert edades(m)==m
                op.append((w,12,m))
    assert len(op)==12
    for w in [6,7]:
        assert [valores(m) for a,h,m in op if a==w]==[
            (0,0,0,-4),(0,0,0,0),(0,0,0,4),(0,1,0,2),(1,2,0,0),
            (0,0,1,4 if w==6 else 0)]
    return op+[(h,w,{(y,x):v for (x,y),v in m.items()}) for w,h,m in op]

def edades(m):
    a={}
    for x,y in sorted(m,reverse=True):
        a[x,y]=0 if not m[x,y] else 1+min(a.get((x+1,y),100),a.get((x,y+1),100))
    return a

def valores(m):
    c=Counter(m.values())
    return c[4],c[3],2*c[0]-c[1],4*c[0]-len(m)+2*c[3]

def fronteras():
    piezas=leer()
    n=r=0
    for w,h,m in piezas:
        for a,b,t in piezas:
            for d in range(1-b,h):
                s={**m,**{(x+w,y+d):v for (x,y),v in t.items()}}
                assert edades(s)==s
                n+=1
        if valores(m)==(0,0,0,0):
            for x,y in [(x,h) for x in range(w)]+[(w,y) for y in range(h)]:
                s={**m,(x,y):0}
                e=edades(s)
                assert all(s[p]==e[p] or (s[p]==2 and e[p]==1 and p in [(x-1,y),(x,y-1)]) for p in s)
                assert 0<=valores(e)[2]<=2
                r+=1
    print('Opciones con traspuestas',len(piezas),'uniones',n,'marcas externas',r)

def franjas():
    n=0
    for X,Y,z in product(range(6,36),range(6,36),range(1,6)):
        f=[Y+z]*X+[Y+z-i-1 for i in range(z)]
        for hueco in range(-1,z):
            if hueco>=0:
                f[X+hueco]+=1
            a,b=(X if X<12 else 6),(Y if Y<12 else 6)
            assert X-a==0 or X-a>=6
            assert Y-b==0 or Y-b>=6
            assert min(f[:X-a] or [Y+z])==Y+z
            assert min(f[X-a:])>=Y-b
            assert max(f[X-a:])-(Y-b)<=16 and a+z<=16
            if hueco>=0:
                f[X+hueco]-=1
            n+=1
    print('Cruces con una a cinco longitudes de uno',n)

def geometria(u,b,t,extra):
    a=[3]*t+[1]*u+[2]*b
    pares=set(combinations(range(len(a)),2))
    lineas=list(extra)
    for l in lineas:
        pares.difference_update(combinations(l,2))
    lineas+=list(pares)
    w=[sum(a[i] for i in l) for l in lineas]
    h=[sum(a[i]==3 for i in l) for l in lineas]
    c=[max(0,x-5) for x in w]
    W=sum(a)-5
    d=W-sum(c)
    if d<0:
        return 0
    f=Counter(i for l in lineas for i in l)
    F=sum(f[i]-1 for i,x in enumerate(a) if x==1)
    F3=sum(f[i]-1 for i,x in enumerate(a) if x==3)
    T=sum(len(l)-1 for l in lineas)-len(a)+1
    J=2*T-F
    C=J-sum(z>=3 for z in w)+1+F3
    H=comb(W+1,2)-sum(comb(x+1,2) for x in c)
    k=H-C-J-T
    s=sum(x==4 and y>0 for x,y in zip(w,h))
    D=sum(x>=5 and y==0 for x,y in zip(w,h))
    tau=1-t+sum(max(0,y-1) for y in h)
    assert k==F3-tau+D-s-d
    assert 2*F3==t*W+s-sum(x*y for x,y in zip(c,h))
    g=c.count(1)
    g0=sum(x==1 and y==0 for x,y in zip(c,h))
    B=max(c); K=W-B
    for j in range(g+1):
        G=g-j
        e=int(d+G==1)
        q=(d+G-e)%2
        p=(d+G-e-3*q)//2
        A=H+G+p+3*q
        kp=k+p+2*q
        assert A==T+J+C+q+kp+G
        assert 2*(4*T-A+2*kp)==w.count(3)+D-tau-s-G-q-e+3*F
        if j==0:
            assert 4*(kp-2*g)>=(t-1)*(K+d+g0)-4*tau-6*(g-g0)-2*s-2
            if t==1 and u:
                R=sum(x for x,y in zip(c,h) if x>=2 and not y)
                assert 2*(kp-2*g)>=R-3*u-1
                assert 4*F>=K-R-u+1
    return g+1

def probar():
    n=r=0
    for u,b,t in product(range(8),range(8),range(1,6)):
        size=u+b+t
        if size<5:
            continue
        for i in range(2,size-1):
            v=geometria(u,b,t,[tuple(range(i)),tuple(range(i-1,size))])
            n+=bool(v)
            r+=v
        for i in range(2,size):
            v=geometria(u,b,t,[tuple(range(size-i,size))])
            n+=bool(v)
            r+=v
    print('Geometrías con repeticiones',n,'elecciones de j',r)

if __name__=='__main__':
    fronteras()
    franjas()
    probar()
