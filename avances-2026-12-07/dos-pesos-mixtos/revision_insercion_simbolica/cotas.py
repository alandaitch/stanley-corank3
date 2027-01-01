"""Reducción por caras con todas las formas de los casos h=1 y s=2."""
from collections import Counter
from itertools import combinations, permutations, product
from sympy import Matrix
from control import soluciones


def suma(*filas):
    return tuple(map(sum,zip(*filas)))


def resta(a,b):
    return tuple(x-y for x,y in zip(a,b))


def evalua(a,b):
    return sum(x*y for x,y in zip(a,b))


def base(dim):
    return [tuple(int(i==j) for j in range(dim)) for i in range(dim)]


def catalogo(n,x,y,z,u,v):
    # Admitir todas las correcciones posibles en el corte (3).
    cero=resta(n,n)
    anteriores=[]
    bordes=set()
    for i,j,k in permutations(range(3)):
        if j<k:
            p=[x,y,z]
            p[i]=suma(p[i],n)
            anteriores.append(tuple(p))
        for A,B in product((cero,u),(cero,v)):
            for e in (cero,x,y,z,resta(cero,x),resta(cero,y),resta(cero,z)):
                w=resta(suma(n,e),suma(A,B))
                q=[cero]*3
                q[i],q[j],q[k]=n,w,resta(n,w)
                bordes.add(tuple(q))
    return list(combinations(anteriores,2))+list(product(anteriores,sorted(bordes)))


def filas(X):
    n,x,y,z,u,v=X
    cero=resta(n,n)
    derecha={suma(n,*a) for a in product((cero,x),(cero,y),(cero,z))}
    derecha.update(suma(*a) for a in product((cero,n),(cero,resta(n,u),resta(n,v),n)))
    R={*X,resta(n,suma(x,y,z)),resta(n,suma(u,v))}
    for p,q in catalogo(*X):
        # Incluye comparaciones de mínimos y signos de las coordenadas.
        E={suma(*a) for a in product(*[(cero,i,j) for i,j in zip(p,q)])}|derecha
        R.update(resta(a,b) for a,b in combinations(sorted(E),2))
    return R


def reconoce(datos):
    n,x,y,z,u,v=datos
    assert n==x+y+z==u+v and min(datos)>0
    def caja(r):
        A=Counter({0:1})
        for b in r:
            A.subtract({k+b:e for k,e in A.items()})
        return A
    A=Counter({j+n:e for j,e in caja((x,y,z)).items()})
    for j,sig in ((0,1),(n,-1)):
        for k in (0,n):
            A[j+k]+=sig
        for k in (n-u,n-v):
            A[j+k]-=sig
    sol=0
    for p,q in catalogo(*base(6)):
        a=tuple(evalua(e,datos) for e in p)
        b=tuple(evalua(e,datos) for e in q)
        if min(*a,*b)<=0:
            continue
        D=caja(a)
        D.update(caja(b))
        D.subtract(caja(map(min,zip(a,b))))
        if D==A:
            sol+=1
    return sol


def vertice(inicial,filas,cota):
    # Desplazarse en el espacio tangente de las igualdades activas.
    # Cualquier dirección no creciente en la masa total alcanza otra cara.
    A={}
    for r in sorted(filas):
        assert sum(map(abs,r))<=cota
        val=evalua(r,inicial)
        A[r if val>=0 else tuple(-e for e in r)]=int(val!=0)
    dim=len(inicial)
    p=inicial
    for paso in range(dim+1):
        activas=[r for r,b in A.items() if evalua(r,p)==b]
        M=Matrix(activas)
        ns=M.nullspace()
        if not ns:
            break
        d=tuple(ns[0])
        if d[0]>0:
            d=tuple(-e for e in d)
        t=min((evalua(r,p)-b)/(-z) for r,b in A.items() if (z:=evalua(r,d))<0)
        assert t>0
        p=tuple(x+t*y for x,y in zip(p,d))
    else:
        raise AssertionError('sin vértice')
    piv=M.T.rref()[1]
    B=Matrix([activas[i] for i in piv])
    rhs=Matrix([A[activas[i]] for i in piv])
    q=tuple(map(int,abs(B.det())*B.inv()*rhs))
    assert q[0]<=(cota+1)**dim
    assert all(evalua(r,q)>=b and (b or evalua(r,q)==0) for r,b in A.items())
    return q,paso


def main():
    X=base(6)
    R=filas(X)
    for inicial in [(6,2,2,2,1,5),(12,3,4,5,1,11),(6,1,2,3,2,4),(14,4,4,6,3,11),(517,173,151,193,107,410)]:
        p=tuple(1000003*x for x in inicial)
        q,pasos=vertice(p,R,30)
        F=reconoce(p)
        assert F==reconoce(q)
        n,x,y,z,u,v=inicial
        if n<=14:
            assert bool(F)==bool(soluciones(((x,y,z),),(u,v),1)[1])
        print('un paso',len(R),'formas',inicial,'vértice escalado',q,'saltos',pasos,'éxitos',F)
    m=4
    N,a,b,c,d=base(m+1)
    Y=[(suma(a,b,c),*xyz,suma(a,b),c) for xyz in permutations((a,b,c))]
    P={*base(m+1),resta(N,suma(a,b,c,d))}
    for X in Y:
        P.update(filas(X))
    W=6*(m*m+1)*m*(m*m+2)**m
    for inicial in [(20,2,4,5,9),(57,17,7,22,11)]:
        q,pasos=vertice(inicial,P,W)
        for X in Y:
            i=reconoce(tuple(evalua(r,inicial) for r in X))
            j=reconoce(tuple(evalua(r,q) for r in X))
            assert i==j and i>0
        print('cuatro puntos',len(P),'formas',inicial,'vértice escalado',q,'saltos',pasos)


if __name__=='__main__':
    main()
