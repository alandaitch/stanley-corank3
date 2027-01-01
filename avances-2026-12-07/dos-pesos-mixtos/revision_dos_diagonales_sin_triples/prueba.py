"""Verificador independiente, Python 3 con aserciones.
Desde la carpeta de la nota, pasar la ruta de esa carpeta como argumento."""
from pathlib import Path
from sys import argv
from itertools import product
from collections import Counter
import re

ruta=Path(argv[1] if len(argv)>1 else '..')
DD=(ruta/'DOS_DIAGONALES_Y_EDAD_CUATRO.md').read_text()
DU=(ruta/'DIAGONALES_CON_UNITARIOS.md').read_text()
DS=(Path(argv[2] if len(argv)>2 else ruta)/'DOS_DIAGONALES_SIN_TRIPLES.md').read_text()

def contar(a):
    d={}
    for x,y in sorted(a,reverse=True):
        d[x,y]=0 if not a[x,y] else 1+min(d.get((x+1,y),99),d.get((x,y+1),99))
    c=Counter(d.values())
    assert max(c,default=0)<=4
    return len(a),2*c[0]-c[1],2*c[1]-len(a)+2*c[3],c[3],c[4],d

def pieza(rows):
    h,w=len(rows),len(rows[0])
    assert all(len(s)==w for s in rows)
    a={(x,h-1-y):int(q) for y,r in enumerate(rows) for x,q in enumerate(r)}
    assert all(v>0 for (x,y),v in a.items() if not x*y)
    assert all(v<=2 for (x,y),v in a.items() if x==w-1 or y==h-1)
    A,F,P,k,g,d=contar(a)
    assert d==a and A==w*h
    return a,(F,P,k,g)

torres=[]
basicas={}
op={6:set(),7:set(),8:set(),9:set()}
for line in (DD+'\n'+DU).splitlines():
    if not re.fullmatch(r'\d+x\d+( [0-4]+)+',line): continue
    m,*rows=line.split()
    h,w=map(int,m.split("x"))
    a,v=pieza(rows)
    if h==12:
        op[w].add(v)
    else:
        f,p,k,g=v
        assert f==k==g==0
        torres.append(a)
        torres.append({(y,x):v for (x,y),v in a.items()})
        basicas[w,h]=basicas[h,w]=p
for line in DS.splitlines():
    if not re.fullmatch(r'[+-]8( [0-4]+)+',line):continue
    s,*rows=line.split()
    a,v=pieza(rows)
    assert len(rows)==12 and v==(0,int(s),0,0)
    op[len(rows[0])].add(v)
for w in op:
    if w in [6,7]:
        assert {(0,4,0,0),(0,-4,0,0),(0,0,0,0),(0,2,1,0),(1,2 if w==6 else -2,0,0)}<=op[w]
    else:
        assert op[w]=={(0,-8,0,0),(0,8,0,0)}
assert pieza(['210','321','432'])[1]==(0,-1,2,1)
assert pieza(['210','101','212'])[1]==(0,-1,0,0)
assert pieza(['100','211'])[1]==(1,0,0,0)
print('Piezas largas',sum(map(len,op.values())),'pequeñas y traspuestas',len(basicas))

def esquinas():
    matriz=[[-1,-2,-3,0,-1],[-2,0,-2,0,-2],[-3,-2,-1,0,1],[0]*5,[-1,-2,1,0,-1]]
    def psi(a,b):
        return basicas.get((a,b),0) if (a%2 or b%2) else 0
    for i,row in enumerate(matriz,5):
        for j,q in enumerate(row,5):
            assert (i,j) in basicas or i%2==j%2==0
            assert psi(i,j)==q
    def split(n):
        if n<10:return [n]
        q=[5,5,6,5,6,7,8,8][n-10]
        return [q,n-q]
    maxima=[]
    for x in range(6,18):
        costos=[]
        for y in range(6,18):
            a=0
            if x!=12 and y!=12:
                a=sum(psi(i,j) for i in split(x)for j in split(y))
            costos.append(x*y+21*abs(a))
        maxima.append(max(costos))
        assert maxima[-1]<=28*x
    print('Máximos de esquinas',*maxima)

def partes(n):
    k=n%2
    return [2]*((n-3*k)//2)+[3]*k

def valor(u,v):
    if u==v:return 0,-int(u==3)
    return 1,0

def grupo(arr):
    assert 0<=sum(arr)<=16
    f=p=a=0
    for i,x in enumerate(arr):
        for y in arr[i+1:]:
            for m,n in product(partes(x),partes(y)):
                r,s=valor(m,n);f+=r;p+=s;a+=m*n
    for x in arr:
        if x in [2,3]:
            a+=x*x;p-=int(x==3)
    return f,p,a

def irregulares():
    n1=n2=0
    for a,b,c,d in product(range(3),range(2),range(2),range(2)):
        s=[2]*a+[3]*b+[4]*c+[5]*d
        k=sum(s)
        if not k:continue
        for pat in ([[2,2,2],[3,3],[4,4],[5,5]] if k<6 else [[]]):
            f,p,h=grupo(s+pat)
            assert 0<=f<=16 and h+21*abs(p)<640
            n1+=1
        if k>=6:continue
        for l in range(6,151):
            fijo=grupo(s)
            t=partes(k)
            q,r=divmod(l,6)
            if r==1:q,r=q-1,7
            f=0;p=-2*q*t.count(3)
            for x,y in product(t,partes(r)):
                a,b=valor(x,y)
                f+=a;p+=b
            assert 0<=f<=6 and -l-18<=3*p<=0
            assert k*l+21*abs(p)<=12*l+126
            assert f+fijo[0]<=16 and fijo[2]+k*l+21*abs(p+fijo[1])<=15*(k+l)+640
            n2+=1
    print('Grupos excepcionales',n1,'cruces estrechos',n2)

def diagonal(z,hueco):
    a={(i,j):int(i+j<z-2 and not ((z==5 and i+j==0)or(z==6 and i==j==1)))
       for i in range(z) for j in range(z-1-i)}
    if hueco:a[z-1,0]=0
    return contar(a)[-1]

def cruz(a,b):
    r={}
    x=0
    for w in ([3,3] if a==6 and b%2 else partes(a)):
        y=0
        for h in ([3,3] if b==6 and w==3 else partes(b)):
            if w==h:
                s=pieza(['10','21'] if h==2 else ['210','101','212'])[0]
            else:
                s=pieza(['100','211'])[0]
                if w==2:s={(j,i):v for (i,j),v in s.items()}
            r.update({(i+x,j+y):v for (i,j),v in s.items()})
            y+=h
        x+=w
    return r

def traslada(a,x,y):
    return {(i+x,j+y):v for (i,j),v in a.items()}

def triangulos():
    ens=cambios=0
    for z,hueco in product(range(2,6),range(2)):
        a=diagonal(z,hueco)
        h,f,p,k,g,d=contar(a)
        assert k==g==0 and f<=9 and abs(p)<=5
        faja=cruz(z,6)
        r=traslada(a,0,6)|faja
        c=contar(r)[-1]
        assert all(v==c[q] or (v==2 and c[q]==1 and q[1]==5) for q,v in r.items())
        cambios+=sum(v!=c[q] for q,v in r.items());ens+=1
    for b in range(6):
        t=6+b
        u=traslada(diagonal(6,False),0,b)
        v=traslada(diagonal(b,False),6,0)
        if b==1:w={(i,0):1-i%2 for i in range(6)}
        else:w={(y,x):u for (x,y),u in cruz(b,6).items()}
        h,f,p,k,g,d=contar(u|v|w)
        F=sum(contar(s)[1] for s in (u,v,w))
        P=sum(contar(s)[2] for s in (u,v,w))
        assert k==g==0 and F<=t+2 and -9<=P<=-3
        r=traslada(u|v|w,6,6)|traslada(cruz(t,6),6,0)|cruz(6,t+6)
        i=contar(r)[-1]
        for q,x in r.items():
            if i[q]!=x:assert x==2 and i[q]==1
        cambios+=sum(i[q]!=x for q,x in r.items());ens+=1
        for r in torres:
            x=1+max(i for i,j in r)
            y=1+max(j for i,j in r)
            for e,f in ((-x,t-y),(t-x,-y)):
                l=traslada(r,e,f)
                assert not l.keys()&(u|v|w).keys()
                d=contar(l|u|v|w)[-1]
                for c,q in l.items():
                    if q!=d[c]:
                        assert d[c]==1 and q==2
                        cambios+=1
                ens+=1
    print('Triángulos con contactos',ens,'cambios',cambios)

def barrido():
    count=0
    for g,k,d in product(range(65),range(1,86),range(31)):
        if k+1+d<g+2:continue
        G=min(g,(2*k+d-1)//3)
        if G and G+1==g:G-=1
        j=g-G
        eps=int(d+G==1)
        q=(d+G-eps)%2
        r=(d+G-eps-3*q)//2
        assert k+r+2*q>=2*G and 3*j<=g+d+8
        assert not j or j+eps>=2
        if eps and j:assert j+eps<=5
        count+=1
    for n in range(6,12):
        m=max(j for j in range(1,5) if 3*j<=n and (n-3*j)%2==0)
        assert 12*n<=21*4*m
        usado={0,6} if n%2 else {0}
        for j in range((n-3*(n%2))//2):usado={x+y for x,y in product(usado,[0,2,4])}
        assert usado==set(range(0,2*n+1,2))
        assert 12*n<=21*(4 if n<8 else 8)
    print('Parámetros de omisión',count,'anchos 6 a 11')
esquinas()
irregulares()
triangulos()
barrido()
