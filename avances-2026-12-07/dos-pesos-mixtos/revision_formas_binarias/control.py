"""Matrices de Macaulay sobre racionales. Valuación trivial o p-ádica."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd
from random import Random


def mul(a,b):
    s=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                s[i+j]+=u*v
    return s


def val(c,p):
    if p==1:
        return 0
    t=0
    while c%p==0:
        c//=p
        t+=1
    return t


def lideres(rows,p,w,desempate):
    # Peso relativo x-z = w/3. Se minimiza 3v_p(c)+iw.
    # Se elimina el pivote de todas las filas siguientes.
    # Los líderes finales son distintos y por ello generan el inicial vectorial.
    piv=set()
    for j,row in enumerate(rows):
        i=min((i for i,c in enumerate(row) if c),
              key=lambda i:(3*val(row[i],p)+w*i,desempate*i))
        assert i not in piv
        piv.add(i)
        for k in range(j+1,len(rows)):
            b=rows[k]
            if b[i]:
                a,c = row[i],b[i]
                nuevo=[a*x-c*y for x,y in zip(b,row)]
                h=gcd(*nuevo)
                assert h
                rows[k]=[x//h for x in nuevo]
    return piv


def generadores(F,p,w,desempate,completo=False):
    G=[len(f)-1 for f in F]
    n=sum(G)
    H=[]
    for i in range(len(F)):
        h=[1]
        for j,f in enumerate(F):
            if i!=j:
                h=mul(h,f)
        H.append(h)
    gens=[]
    for d in (range(n-G[0],n) if completo else [n-g for g in G]):
        mat=[]
        for g,h in zip(G,H):
            k=d+g-n
            for j in range(k+1):
                mat.append([0]*j+h+[0]*(k-j))
        piv=lideres(mat,p,w,desempate)
        # En el test corto se omiten grados intermedios. El resultado se
        # usa únicamente para preguntar si cabe alguna escalera pura.
        if completo:
            gens.extend((x,d-x) for x in piv if not any(u<=x and v<=d-x for u,v in gens))
        else:
            yield d,piv
    if completo:
        yield sorted(gens)


def posibles(F,p=1,w=0,desempate=-1):
    g=[len(f)-1 for f in F]
    n=sum(g)
    ordenes=list(permutations(g))
    for d,piv in generadores(F,p,w,desempate):
        nuevas=[]
        for v in ordenes:
            x=sum(v[:v.index(n-d)])
            if x in piv:
                nuevas.append(v)
        ordenes=nuevas
        if not ordenes: break
    return ordenes


def total(F,p=1,w=0,desempate=-1):
    G,=generadores(F,p,w,desempate,True)
    n=sum(len(f)-1 for f in F)
    assert G[0][0]==G[-1][1]==0
    ok=all(u+y==n for (x,y),(u,v) in zip(G,G[1:]))
    assert ok==bool(posibles(F,p,w,desempate))
    return G


def binomio(g,signo,coef):
    s=[coef]+[0]*(g-1)+[1]
    return s if signo==1 else s[::-1]


def ejemplos():
    for a,b,c in [(5,4,3),(9,7,5)]:
        F = [binomio(b,1,2)+[0]*(a-b),binomio(b,1,1),binomio(c,1,0)]
        print("Ordinario puro", (a,b,c), total(F))
        assert posibles(F)==[(c,b,a)]
    for g in ((7,6,5,4),(12,11,10,9)):
        F = [binomio(x,t,r) for x,t,r in zip(g,[1,1,-1,-1],[2,4,2,4])]
        print("Valuado puro",g,total(F,2))
        assert posibles(F,2)==[(g[1],g[0],g[2],g[3])]
        assert not posibles(F)
    print("Quinto factor",total(F+[binomio(8,-1,8)],2))


def controles():
    cuenta=Counter()
    for g in [(7,6,5,4),(9,8,7,6)]:
        for signos in product((1,-1),repeat=4):
            F=[binomio(x,t,2**(j+1)) for j,(x,t) in enumerate(zip(g,signos))]
            for desempate in (-1,1):
                assert not posibles(F,desempate=desempate)
                cuenta["ordinarios"]+=1
    for g in [(12,11,10,9,8),(13,12,11,10,9),(15,14,13,12,11,10)]:
        for signos in product((1,-1),repeat=len(g)):
            for p in (2,3):
                F=[binomio(x,t,p**(j+1)) for j,(x,t) in enumerate(zip(g,signos))]
                for w in (-1,0,1):
                    for desempate in (-1,1):
                        assert not posibles(F,p,w,desempate)
                        cuenta["binomios"]+=1
    # Productos binarios densos de raíces racionales disjuntas.
    rnd=Random(412)
    for g in [(12,11,10,9,8),(13,12,11,10,9)]:
        for _ in range(24):
            p=rnd.choice((2,3,5))
            F=[]
            for j,x in enumerate(g):
                f=[1]
                for i in range(x):
                    a=p**(j+1)*(1+p*i)
                    f=mul(f,[a,1] if rnd.randrange(2) else [1,a])
                F.append(f)
            for w in (0,-3,3):
                for desempate in (-1,1):
                    assert not posibles(F,p,w,desempate)
                    cuenta["densos"]+=1
    print("Controles",dict(cuenta))


def recortar(A):
    while A and A[-1] == 0:
        A.pop()
    return A


def residuo(A,B):
    A = recortar(A[:])
    while len(A)>=len(B):
        A = recortar([B[-1]*a for a in A[:-len(B)]]+
                      [B[-1]*a-A[-1]*b for a,b in zip(A[-len(B):],B)])
        if A:
            m=gcd(*A)
            A=[x//m for x in A]
    return A


def coprimos(A,B):
    if not A[-1] and not B[-1]:
        return False
    A,B=recortar(A[:]),recortar(B[:])
    while B:
        A,B=B,residuo(A,B)
    return len(A)==1


def ordinario(F):
    for j,B in enumerate(F):
        if j and not B[-1] and any(B[1:]):
            return False
        if B[-1]:
            for A in F[:j]:
                if len(residuo(A,B))!=1:
                    return False
    return True


def hacer(g,quitar=None):
    # Constrúyanse los factores desde grados menores hacia mayores.
    F=[None]*len(g)
    for i in reversed(range(len(g))):
        if i==quitar:
            F[i]=[1]+[0]*g[i]
            continue
        t=[1]
        for j in range(i+1,len(F)):
            if j==quitar or len(t)-1==g[i]:
                continue
            t=mul(t,F[j])
            if len(t)>g[i]+1:
                return None
        t=[0]*(g[i]+1-len(t))+t
        t[0]+=1
        F[i]=t
    return F


def comparar(F,cuenta):
    for x in (-1,1):
        ok = ordinario(F if x==-1 else [f[::-1] for f in F])
        assert ok==bool(posibles(F,desempate=x))
        cuenta[ok]+=1


def caracterizacion():
    cuenta=Counter()
    listas=exitos=0
    for r in (3,4,5):
        for orden in combinations(range(1,10),r):
            g=orden[::-1]
            listas+=1
            funciona=False
            for j in [None]+list(range(r)):
                F=hacer(g,j)
                if F is not None:
                    assert ordinario(F)
                    comparar(F,cuenta)
                    funciona=True
            exitos+=funciona
    print("Listas de grados",listas,"construidas",exitos)
    print("Pruebas de órdenes construidos",dict(cuenta))
    cuenta=Counter()
    # Formas de todos los grados con primer factor no pleno posible.
    for g in ((6,4,3),(6,5,2,1),(8,5,3,2,1)):
        opciones=[]
        for i,d in enumerate(g):
            opciones.append([[1]+[0]*d,binomio(d,1,2),binomio(d,1,3),
                             binomio(d-1,1,1)+[0] if d>1 else [0,1]])
        for F in product(*opciones):
            if all(coprimos(f,h) for f,h in combinations(F,2)):
                comparar(F,cuenta)
    print("Pruebas de órdenes sobre productos coprimos",dict(cuenta))
    g=(14,9,6,5,4)
    F=hacer(g,2)
    assert hacer(g,0) is None and F and ordinario(F)
    print("Borrado de seis",total(F))


if __name__=='__main__':
    assert __debug__
    ejemplos()
    controles()
    caracterizacion()
