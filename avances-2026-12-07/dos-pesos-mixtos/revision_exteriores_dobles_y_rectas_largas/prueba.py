"""Control independiente de las piezas superiores para exteriores dobles."""
from collections import Counter
from pathlib import Path
import re
import sys

ruta = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
dd = (ruta/'DOS_DIAGONALES_Y_EDAD_CUATRO.md').read_text()
du = (ruta/'DIAGONALES_CON_UNITARIOS.md').read_text()
piezas = {(2,2): ['10','21'],(3,3): ['210','101','212']}
for linea in dd.splitlines():
    if re.match('[5-9]x[5-9] ',linea):
        piezas[tuple(map(int,linea[:3].split('x')))] = linea.split()[1:]

def medir(a):
    dist = {}
    for x,y in sorted(a,reverse=True):
        dist[x,y] = (1+min(dist.get((x+1,y),9),dist.get((x,y+1),9)) if a[x,y] else 0)
        assert a[x,y] == dist[x,y] or (a[x,y],dist[x,y])==(2,1)
    c = Counter(dist.values())
    return c[4],c[3],2*c[0]-c[1],2*c[1]-len(a)+2*c[3],sum(v!=a[p] for p,v in dist.items())

def poner(a,x0,y0,filas,trans=False):
    for y,f in enumerate(filas[::-1]):
        for x,v in enumerate(f):
            p=(x0+y,y0+x) if trans else (x0+x,y0+y)
            assert p not in a
            a[p]=int(v)

def controles():
    z=[]
    for libro in (dd,du):
        for linea in libro.splitlines():
            if linea.startswith('12x6 '):
                a={}
                poner(a,0,0,linea.split()[1:])
                z.append(medir(a))
    assert z==[(0,0,0,-4,0),(0,0,0,0,0),(0,0,0,4,0),(0,1,0,2,0),(1,2,0,0,0),(0,0,1,2,0)]
    print('Piezas inferiores',len(z))

def partir(n):
    while n>=10:
        yield 5
        n-=5
    yield n

def lleno(a,x,y,w,h):
    if w%2==h%2==0:
        for i in range(x,x+w):
            for j in range(y,y+h):
                assert (i,j) not in a
                a[i,j]=2-(i-x)%2-(j-y)%2
    else:
        for i in partir(w):
            v=y
            for j in partir(h):
                if i%2==j%2==0:
                    lleno(a,x,v,i,j)
                else:
                    filas=piezas[tuple(sorted([i,j]))]
                    poner(a,x,v,filas,trans=i<j)
                v+=j
            x+=i

def ensayo(orden,delta,G,con):
    K=sum(orden)+delta
    j=orden.count(1)-G
    assert j%2==0 and (not con or not j)
    gl=delta+G
    d=1 if gl==1 else 3*(gl%2)
    pares=[v for v in orden if v%2==0]+[2]*((gl-d)//2)
    imp=[1]*j+sorted(v for v in orden if v>1 and v%2)
    if d:imp.append(d)
    a={}
    R=12+(sum(v*v for v in orden)+G)%12
    lleno(a,0,0,K,R-6)
    x=0
    for i,v in enumerate(pares):
        x1=x+v
        lleno(a,x,R-6,v,K-x1+6+(v if i>=len(pares)-(gl-d)//2 else 0))
        x=x1
    barras=0
    pieza=['210','321'] if con else ['100','211']
    for i in range(0,len(imp),2):
        v,w=imp[i:i+2]
        x1=x+v+w
        if d and x1==K:
            if v+w==4:
                lleno(a,x,R-6,4,4)
                for t in [0,2]:
                    poner(a,x+t,R-2,pieza,True)
                barras+=2
            else:
                lleno(a,x,R-6,v+w,6+w)
        else:
            lleno(a,x,R-6,v+w,K-x1+6)
            y=R+K-x1
            if v==1:
                poner(a,x,y,['0'])
            elif v==3:
                m=(2*w)%3
                barras+=m
                for _ in range(m):
                    poner(a,x,y,pieza)
                    y+=2
                for _ in range((w-2*m)//3):
                    poner(a,x,y,piezas[3,3])
                    y+=3
            else:
                lleno(a,x,y,v,w)
        x=x1
    assert x==K and barras<=2
    if barras:assert any(v>=3 and v%2 for v in orden)
    area=K*R+(K*K-sum(v*v for v in orden)+delta)//2 + G+(gl-d)//2+3*(d==3)
    assert len(a)==area
    c4,c3,f,p,m=medir(a)
    assert not c4 and c3==barras*con and 0<=f<=j+2 and abs(p)<=3*area
    if con:assert f==m==0
    return Counter(tableros=1,barras=barras,celdas=area,cambios=m)

def partes(n,i=1):
    yield (),n
    for x in range(i,n+1):
        for s,d in partes(n-x,x):
            yield (x,)+s,d

def principal():
    controles()
    count=Counter()
    for K in range(12,21,2):
        for o,d in partes(K):
            g=o.count(1)
            count.update(ensayo(o,d,g,True))
            for G in range(g,-1,-2):
                count.update(ensayo(o,d,G,False))
    print('Cortes y huecos',dict(count))
    n=0
    for K in range(12,201,2):
        for g in range(K+1):
            for d in range(K-g+1):
                k=max(1,g-d)
                if k==1 and d==0 and g==1:k=2
                G=min(g,(2*k+d)//3)
                G-=(g-G)%2
                assert G>=0
                eps=int(d+G==1)
                P=k+(d-3*G+(d+G-eps)%2-eps)//2
                assert P>=0 and 4*(g-G+2)<=2*K+d+g
                n+=1
    print('Elecciones sin triples',n)

if __name__=='__main__':
    principal()
