"""Control de CCEG1. Python 3.10 o posterior, sin -O."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path


def determinante(M):
    # Bareiss con pivoteo por filas
    A=[list(r) for r in M]
    d=len(A)
    s=p=1
    for i in range(d-1):
        if not A[i][i]:
            k=next((k for k in range(i+1,d) if A[k][i]),None)
            if k is None:
                return 0
            A[i],A[k]=A[k],A[i]
            s=-s
        for k in range(i+1,d):
            for j in range(i+1,d):
                t=A[i][i]*A[k][j]-A[k][i]*A[i][j]
                assert t%p==0
                A[k][j]=t//p
        p=A[i][i]
    return s*A[-1][-1]


def cono(V):
    d=len(V[0])
    assert all(len(v)==d for v in V)
    assert any(determinante(T) for T in combinations(V,d))
    for T in combinations(V,d-1):
        s=[determinante(T+(v,)) for v in V]
        assert not any(s) or min(s)<0<max(s)


def residuos():
    base=[(1,1,1,1,2,2),(1,1,1,2,2,2),(1,1,1,1,2,3)]
    especiales={tuple(sorted(r*x%5 for x in A)) for r in range(1,5) for A in base}
    n=0
    for A in combinations_with_replacement(range(1,5),6):
        n+=1
        if any(sum(T)%5==0 for k in (5,6) for T in combinations(A,k)):
            continue
        if any(sum(T)%5==0 and any((x+y)%5==0 for x,y in combinations(T,2))
               for T in combinations(A,4)):
            continue
        assert A in especiales
    assert n==84
    print('listas de residuos',n)


def comprobar(q,D):
    assert max(q)<=D
    assert all(q[i]==(i+1)*q[0] for i in range(5))


def rect(W,H,M,D):
    assert all(1<=x<=W and 1<=y<=H for x,y in M)
    q=Counter()
    v=[1000]*(W+1)
    for y in range(H,0,-1):
        for x in range(W,0,-1):
            v[x-1]=0 if (x,y) in M else 1+min(v[x-1],v[x])
            q[v[x-1]]+=1
    comprobar(q,D)
    return q,v[:-1]


def cilindro(k,linea,stats):
    h,t,d=map(int,linea[:3])
    X=list(map(int,linea[3].split(',')))
    G=[int(u,16) for u in linea[4:]]
    U=len(G)+4
    assert h>=11 and 0<=t<h and 0<=d<h
    assert 5<=U<=k and (k-U)%5==0
    assert all(0<=g<1<<h for g in G)
    assert all(5<=x<=U for x in X)
    M={(U-i,y) for i,g in enumerate(G) for y in range(h) if g>>y&1}
    q=Counter(min(u-x+(v-y)%h for u,v in M if u>=x)
              for x in range(1,U+1) for y in range(h))
    comprobar(q,8)
    stats['celdas cilindros']+=U*h
    for n in (4,5):
        N=h*n+d
        Z={(x,5+y) for x in range(1,U+1) for y in range(N) if (x,(t+y)%h) in M}
        Z.update((x,N+9) for x in X)
        p,_=rect(U,N+9,Z,11)
        if n==4:
            anterior=p
            stats['celdas cierre cuatro']+=U*(N+9)
        else:
            assert p==anterior+q
    delta=[25*q[j]-U*h*(5-abs(4-j)) for j in range(9)]
    assert sum(delta)==0
    return delta[:1]+delta[5:8]


def bloque(t,linea,stats):
    G=[int(m,16) for m in linea]+[0,0,0,0,0x4210]
    H=len(G)
    assert H>5 and H%5==0
    assert all(0<=g<1<<15 for g in G)
    M={(x+1,y+1) for y,g in enumerate(G) for x in range(15) if g>>x&1}
    q,v=rect(15,H,M,t+3)
    assert v==[8,7,6,5,4]*3
    stats['celdas bloques']+=15*H
    delta=[q[j]-3*(H//5)*max(0,5-abs(4-j)) for j in range(t+4)]
    assert sum(delta)==0
    return delta[:1]+delta[5:-1]


def verificar():
    datos=Path(__file__).with_name('piezas_centros_cinco_exterior_grande.txt')
    stats=Counter()
    C,B=defaultdict(list),defaultdict(list)
    for x in datos.read_text(encoding='utf-8').splitlines():
        clase,k,*L=x.split()
        if clase=='C':
            C[int(k)].append(cilindro(int(k),L,stats))
        else:
            assert clase=='B'
            B[int(k)].append(bloque(int(k),L,stats))
    assert set(C)==set(range(35,40)) and set(B)=={8,9,10}
    for k,V in sorted(C.items()):
        cono(V)
        print('C',k,'cantidad',len(V))
    for t,V in sorted(B.items()):
        if t==8:
            d=len(V[0])
            assert gcd(*(determinante(T) for T in combinations(V,d)))==1
        m=[5*sum(0<=j-i<t for i in range(5))-t*max(0,5-abs(4-j))
           for j in [0,*range(5,t+3)]]
        cono(V+[m,[-z for z in m]])
        print('B',t,'cantidad',len(V))
    for i in sorted(stats):
        print(i,stats[i])


def recortes():
    n=0
    for t in range(10,101,5):
        for s in range(t+5,t+9):
            H=s+2
            M={(5,6),(10,6),(15,5),(15,H),(5,H+6),(10,H+6),(15,H+6)}
            if s==15:
                M.update([(7,13),(9,H)])
            elif s<=18:
                k=(s-4)//2
                M.update([(5,11),(9,6+k),(5,11+k),(9,H)])
            else:
                M.update([(8,14),(9,H)])
            q,_=rect(15,H+6,M,s)
            assert all(q[j]==s+2-j for j in range(t+4,s+1))
            n+=1
    print('recortes',n)


def pulsos():
    n=0
    for p in combinations_with_replacement([i for i in range(6,36) if i%5],3):
        if sum(p)%5:
            continue
        u,v,z=p
        if sum(i%5 for i in p)==10:
            p=(v,u,z)
            q=(v-v%5,u-u%5+5,z-z%5)
        else:
            q=tuple(i-i%5 for i in p)
        der=sum([list(range(h)) for h in q],[])
        for _ in range(10):
            f=list(range(5,p[0]))+list(range(p[1]))+list(range(p[2]))
            assert len(f)==len(der)
            for i,k in enumerate(f):
                if k:
                    assert k==min(f[i-1]+1,der[i]+5)
                else:
                    assert all(f[i-j] for j in range(1,5))
            der=f[p[0]-5:]+f[:p[0]-5]
            p=(p[1],p[2],p[0])
        n+=1
    print('pulsos de tres pesos',n)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    residuos()
    verificar()
    recortes()
    pulsos()
    print('Sin diferencias.')
