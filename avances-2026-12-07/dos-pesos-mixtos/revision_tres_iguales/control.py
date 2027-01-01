"""Prueba independiente de los dos signos PPP. Solo bibliotecas estándar."""
from collections import Counter
from itertools import combinations
from sys import argv

def comprobar(c,bases,cimas,marcas,capas,signo,j):
    global ncasos, nceldas
    p=c+1
    w=p*len(bases)
    m=list(marcas)
    for i,(a,b) in enumerate(zip(bases,cimas),1):
        m.extend((p*i,a-c*h) for h in range(5))
        m.extend((p*i,b+c*h) for h in range(1,9))
    assert len(m)==len(set(m))
    assert all(c<=x<=w for x,y in m)
    assert all(max(abs(x-u),abs(y-v),abs(x+y-u-v))>=c
               for (x,y),(u,v) in combinations(m,2))
    q=Counter()
    marcas=set(m)
    prev=[100000]*(w+1)
    for y in range(max(y for x,y in m),min(bases)-3*c,-1):
        row=[100000]*(w+1)
        for x in range(w,0,-1):
            i,k=divmod(x-1,p)
            d=0 if (x,y) in marcas else 1+min(prev[x-1],row[x])
            row[x-1]=d
            if bases[i]<y<=cimas[i]:
                assert 0<=d<=2*c-1,(c,bases,cimas,marcas,x,y,d)
                q[d]+=1
                nceldas+=1
            elif bases[i]-3*c<y<=cimas[i]+3*c:
                h=bases[i] if y<=bases[i] else cimas[i]
                assert d==p-k-1+(h-y)%c, (c,bases,cimas,x,y,d)
        prev=row
    ref=Counter(i+j for i in range(c) for j in range(p))
    for k in range(2*c):
        assert q[k]==capas*ref[k]+signo*((k>=c)+(k==c+j)),(c,bases,cimas,j,k,q)
    ncasos+=1

def prueba(c):
    p=c+1
    for r in range(1,c+1):
        comprobar(c,(r,0),(c,c+r-1),[(p+r,c),(2*p,c+r-1)],2,-1,r-1)
    for r in range(-1,c-1):
        bases=(0,1-c+max(r,0),1-c)
        cimas=(2*c+1,1 if r>0 else c+1,1+max(r,0))
        m=[(c,c+1),(p,2*c+1),(2*p+r,1),(3*p,1+max(r,0))]
        if r<=0:
            m.append((2*p,c+1))
        comprobar(c,bases,cimas,m,4 if r>0 else 5,+1,r+1)

if __name__=='__main__':
    ncasos=nceldas=0
    limite=int(argv[1]) if len(argv)>1 else 20
    for c in range(2,limite+1):
        prueba(c)
    print(f'OK. c=2..{limite}, {ncasos} parches, {nceldas} celdas interiores.')
