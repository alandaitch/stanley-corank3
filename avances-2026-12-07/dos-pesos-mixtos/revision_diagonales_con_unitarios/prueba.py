"""Pruebas para las tablas, las divisiones y los numeradores de Diagonales."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from random import Random
import re,sys

folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
ct=Counter()
rng=Random(2931)

def rect(x,y,w,h):
    return set(product(range(x,x+w),range(y,y+h)))

def pieces():
    v=[]
    for name in ["DOS_DIAGONALES_Y_EDAD_CUATRO","DIAGONALES_CON_UNITARIOS"]:
        for line in (folder/(name+".md")).read_text().splitlines():
            if not re.match(r"12x[67] ",line):continue
            shape,*rows=line.split()
            h,w=map(int,shape.split("x"))
            T={(x,y):int(r[x]) for y,r in enumerate(reversed(rows)) for x in range(w)}
            assert len(T)==w*h
            marks=[(x,y) for (x,y),d in T.items() if not d]
            assert all(x*y>0 for x,y in marks)
            for (x,y),d in T.items():
                assert d==min(a+b-x-y for a,b in marks if a>=x and b>=y)
                if x==w-1 or y==h-1:assert d<=2
            counts=Counter(T.values())
            tt=(counts[4],counts[3],4*counts[0]-h*w+2*counts[3],2*counts[0]-counts[1])
            if len(v)<10:
                want=[(0,0,-4,0),(0,0,0,0),(0,0,4,0),(0,1,2,0),(1,2,0,0)]
                assert tt==want[len(v)%5]
            else:
                assert tt==(0,0,4 if w==6 else 0,1)
            v.append((w,h,T))
    assert len(v)==12
    v += [(h,w,{(y,x):d for (x,y),d in T.items()}) for w,h,T in v]
    return v

def adjacent():
    v=pieces()
    for w,h,A in v:
        for r,s,B in v:
            for lo in range(1-s,h):
                # Con todas las trasposiciones basta examinar los contactos verticales.
                for y in range(max(0,lo),min(h,lo+s)):
                    assert A[w-1,y]<=B[0,y-lo]+1
                ct["uniones"]+=1
        if max(A.values())>2:continue
        for x,y in list(product([w],range(h)))+list(product(range(w),[h])):
            U=A|{(x,y):0}
            ages={}
            for a,b in sorted(U,reverse=True):
                d=0 if U[a,b]==0 else 1+min(ages.get((a+1,b),8),ages.get((a,b+1),8))
                if d!=U[a,b]:
                    assert U[a,b]==2 and d==1 and x+y==a+b+1
                    ct["unos nuevos"]+=1
                ages[a,b]=d
            ct["marcas"]+=1

def crossing():
    for w in range(6,36):
        for h in range(6,36):
            a=6 if w>=12 else w
            b=6 if h>=12 else h
            for z in range(1,6):
                for eps in (0,1):
                    # Lista aparte de z cortes unidad con el último
                    # sustituido por un hueco si eps=1.
                    target=rect(0,0,w,h+z)
                    for i in range(z):
                        target.update(rect(w+i,0,1,h+z-i-1+eps*(i==z-1)))
                    first=rect(0,0,w-a,h+z)
                    second=rect(w-a,0,a+z,h-b)
                    assert not first&second and first|second<=target
                    left=target-first-second
                    assert left<=rect(w-a,h-b,16,16)
                    assert all(d==0 or d>=6 for d in (w-a,h-b))
                    ct["cruces"]+=1
    for x in range(6,1000):
        h=x
        while h>=18:h-=12
        assert 6<=h<=17
        a=x%2
        b,c=divmod(x-a*7,6)
        assert c%2==0 and 0<=c<=4
        assert 132*(a+b)>=12*x
        ct["franjas"]+=1

def geometries():
    for m,longs in [(5,[]),(6,[(0,1,2,3)]),(7,[(0,1,2),(2,3,4),(0,3,5)]),
                    (7,[tuple(i for i in range(7) if ((i+1)&j).bit_count()%2==0)
                         for j in range(1,8)])]:
        lines=list(longs)
        for a,b in combinations(range(m),2):
            n=sum(a in L and b in L for L in lines)
            assert n<=1
            if not n:lines.append((a,b))
        # Para un soporte generador D, la contribución a H(z)
        # es z^(n-w(D)) por el producto de (1-z^peso), dividido por (1-z)^3.
        # Agrupamos el numerador expandido por el subconjunto omitido.
        coeff=Counter()
        for mask in range(1<<m):
            if any(mask&sum(1<<x for x in L)==mask for L in lines):continue
            a=mask
            while True:
                coeff[mask^a]+=(-1)**a.bit_count()
                if not a:break
                a=(a-1)&mask
        for w in product((1,2,3),repeat=m):
            t=w.count(3);u=w.count(1)
            if not t:continue
            W=sum(w)-5
            if W<2:continue
            N=W+5
            mass=[sum(w[i] for i in L) for L in lines]
            counts=[sum(w[i]==3 for i in L) for L in lines]
            c=[max(x-5,0) for x in mass]
            K=W-max(c)
            def h(i):
                v=0
                for a,k in coeff.items():
                    if not k:continue
                    j=i-N+sum(w[l] for l in range(m) if a&(1<<l))
                    if j>=0:v+=k*(j+1)*(j+2)//2
                return v
            D,H,V,U,T=map(h,range(W-2,W+3))
            delta=H-D;k=H-V;C=V-U;J=U-T
            if delta<0 or k<=0:continue
            f=lambda i:sum(len([L for L in lines if j in L])-1 for j in range(m) if w[j]==i)
            F=f(1);F3=f(3)
            s=sum(a==4 and d>0 for a,d in zip(mass,counts))
            tau=1-t+sum(max(0,x-1) for x in counts)
            D0=sum(a>=5 and not d for a,d in zip(mass,counts))
            g=c.count(1)
            g0=sum(a==1 and d==0 for a,d in zip(c,counts))
            assert 2*F3==t*W+s-sum(a*b for a,b in zip(c,counts))
            assert k==F3-tau+D0-s-delta and 0<=tau<=K
            assert F==2*T-J and J-2*C+k==mass.count(3)-F3
            assert g0<=D0<=K+1+F+u and g-g0<=t*(t-1)//2+t*u
            assert delta==W-sum(c) and g<=K+1 and s<=t*u
            assert 2*H>=W*K
            for j in range(g+1):
                G=g-j
                eps=int(delta+G==1)
                q=(delta+G-eps)%2
                p=(delta+G-eps-3*q)//2
                A=H+G+p+3*q
                y=k+p+2*q
                assert y-2*G==k+(delta-3*G+q-eps)//2
                assert T+J+C+q+y+G==A
                xi=4*T-A+2*y
                assert 2*xi==mass.count(3)+D0-tau-s-G-q-eps+3*F
                if not j:
                    if t>=2:
                        assert 4*(y-2*G)>=((t-1)*(K+delta+g0)-4*tau-6*(g-g0)-2*s-2)
                    else:
                        R=sum(a for a,d in zip(c,counts) if a>=2 and not d)
                        assert 2*(y-2*G)>=R-3*u-1
                ct["objetivos"]+=1
            ct["casos"]+=1

if __name__=="__main__":
    adjacent()
    crossing()
    geometries()
    print(sorted(ct.items()))
