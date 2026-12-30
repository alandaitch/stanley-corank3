"""Certificados de MUTR1. Python 3.10 o posterior con aserciones."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path

def det(M):
    u,v,w=M
    return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3])
               for i in range(3))

def periodo(t,filas):
    assert t in (2,3)
    h=len(filas)
    assert h>=t and h%t==0 and not any(filas[:t-1])
    fase=[t+2-i%4 for i in range(8)]
    q=Counter()
    fila=fase+[99]
    for m in filas[::-1]:
        assert 0<=m<256
        for x in range(7,-1,-1):
            v=0 if m>>x&1 else 1+min(fila[x],fila[x+1])
            assert v<=t+2
            fila[x]=v
            q[v]+=1
    assert fila[:-1]==fase
    for j in range(4):
        for i in range(t):
            q[j+i]-=2*h//t
    assert sum(q.values())==0 and all(q[j]==(j+1)*q[0] for j in range(t))
    return q[0],q[t],q[t+1]

def certificado():
    datos=defaultdict(list)
    celdas=0
    for linea in Path('piezas_minimos_de_uno_a_tres.txt').read_text().splitlines():
        t,*m=linea.split()
        datos[int(t)].append(periodo(int(t),[int(v,16) for v in m]))
        celdas+=8*len(m)
    assert set(datos)=={2,3}
    for t,L in sorted(datos.items()):
        assert gcd(*(det(C) for C in combinations(L,3)))==1
        for T in combinations(L,2):
            D=[det((*T,v)) for v in L]
            assert not any(D) or min(D)<0<max(D)
        print('Altura',t,'vectores',L)
    print('Celdas',celdas)

def residuos():
    n=z=0
    for L in combinations_with_replacement(range(1,9),6):
        if L[0]>3 or L[-3]<=4 or sum(x%4!=0 for x in L)<3:
            continue
        n+=1
        opciones=[A for k in range(1,7) for A in combinations(L,k)
                  if sum(A)%4==0]
        if any(A[0]<=3 and sum(A)>=8 for A in opciones):
            continue
        z+=1
        assert sum(L)>=21
        assert any(len(A)>=3 and A[0]>=4 and
                   (any(x%4==0 for x in A) or all(x%2==0 for x in A))
                   for A in opciones)
    print('Listas',n,'segunda opción',z)

def capa(b):
 H=b+3
 p={(4,3),(7,4),(11,3),(11,H)}
 y=4
 n,r=divmod(b-1,3)
 assert n>=r
 for i in range(n):
    p.add((3,y+3))
    y+=3+(i<r)
    p.add((6,y))
 assert y==H
 p.update({(4,H+3),(7,H+4),(11,H+3)})
 # Completar desde H+3 y H+4 a H+15 con alturas de 3 y 4
 for x,h in [(4,3),(7,4),(11,3)]:
    t=h
    n,r=divmod(15-h,3)
    for i in range(n):
        t+=3+(i<r)
        p.add((x,H+t))
    assert t==15
 return p,H+15
def verificar(b):
 p,T=capa(b)
 m={(x,y+t) for x,y in p for t in (0,T)}
 fila=[999]*13
 q=Counter()
 for y in range(2*T,0,-1):
    for x in range(11,0,-1):
        z=0 if (x,y) in m else 1+min(fila[x+1],fila[x])
        assert z<=b+2
        q[z]+=1
        fila[x]=z
 assert q[0]==len(m) and q[1]==2*q[0] and q[2]==3*q[0]
 for j in range(6,b+3):
    def R(s):return sum(0<=j-i<b for i in range(s))
    assert q[j]==2*(2*R(4)-R(3)),(b,j,q[j])

if __name__=='__main__':
    certificado()
    residuos()
    for b in range(7,201):
        verificar(b)
    print('Recortes dobles',194)
