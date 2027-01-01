"""Revisión por árboles de prefijos y enumeración directa de los conjuntos reconocidos."""
from collections import Counter
from itertools import combinations, product
from math import comb


def unir(lista):
    return sum(1<<i for i in lista)


def partes(V):
    while V:
        yield V&-V
        V &= V-1


def no_vacios(V):
    U = V
    while U:
        yield U
        U = (U-1)&V


def registro(T):
    return (T,[None]*len(T))


def uniformes(X,d):
    """Indexe los nodos por sus d-1 primeros elementos reconocidos."""
    nodos = {}
    for J in combinations(range(len(X)-1),d-1):
        T = tuple(X[i] for i in J)+(sum(X[J[-1]+1:]),)
        nodos[J] = registro(T)
        if J==tuple(range(d-1)):
            continue
        k = max(i for i in range(d-1) if J[i]>(J[i-1]+1 if i else 0))
        padre = J[:k]+tuple(j-1 for j in J[k:])
        assert nodos[padre][1][k] is None
        nodos[padre][1][k] = nodos[J]
    assert len(nodos)==comb(len(X)-1,d-1)
    return nodos


def insertar(A,r,lista,primero):
    arbol = None
    for j,T in enumerate(lista):
        z = 1<<(primero+j)
        S = sum(T)
        X = tuple(partes(A^S))+tuple(partes(S))
        nodos = uniformes(X,r-1)
        raiz = nodos[tuple(range(r-2))]
        aux = {}
        for nodo in reversed(tuple(nodos.values())):
            R,hijos = nodo
            al_quitar = None
            if sum(R)==S:
                al_quitar = registro(T)
            elif sum(R)==A:
                al_quitar = arbol
            nuevos = [aux[id(h)] if h is not None else None for h in hijos]
            aux[id(nodo)] = (R+(z,),nuevos+[al_quitar])
        arbol = aux[id(raiz)]
        A |= z
    return arbol,A


def recorrer(arbol,S,r):
    if arbol is None:
        return
    T,hijos = arbol
    assert len(T)==r==len(hijos) and min(T)>0 and sum(T)==S
    assert all((x&y)==0 for x,y in combinations(T,2))
    yield T
    for parte,hijo in zip(T,hijos):
        yield from recorrer(hijo,S^parte,r)


def conteos(registros):
    c = Counter()
    for T in registros:
        for opcion in product(*map(no_vacios,T)):
            c[sum(opcion)] += 1
    return c


def unir_arboles(A,B,a,b):
    def recorrer_b(x,R):
        if R.bit_count()==1:
            return None
        i = R&-R
        return ((x,i,R^i), [b if x==A&-A and R==B else None,recorrer_b(x,R^i),None])
    def recorrer_a(R):
        if R.bit_count()==1:
            return recorrer_b(R,B)
        i = R&-R
        return ((i,R^i,B),[recorrer_a(R^i),recorrer_a(i),a if R==A else None])
    return recorrer_a(A)


def ejemplo(A,raiz,esperado):
    registros = tuple(recorrer(raiz,A,3))
    c = conteos(registros)
    assert len(registros)==comb(A.bit_count()-1,2)
    fallos = {X:c[X] for X in no_vacios(A) if c[X]!=int(X.bit_count()>=3)}
    assert fallos==esperado
    print('Uniforme',A.bit_count(),'registros',len(registros),'fallos tamaño y multiplicidad',
          sorted((x.bit_count(),v) for x,v in fallos.items()))


def ciclos(m):
    C = (1<<m)-1
    A = C+(1<<m)
    lista = []
    for i in range(m):
        a = 1<<((i+1)%m)
        b = 1<<((i+2)%m)
        lista.append((a,b,A-a-b-(1<<i)))
    lista.extend((1<<i,1<<j,1<<m) for i,j in combinations(range(m),2) if 1<j-i<m-1)
    arbol,S = insertar(A,3,lista,m+1)
    ejemplo(S,arbol,{C:0,A:0})


def dos_cuaternas():
    A = 15
    B = A<<8
    a,S = insertar(A,3,list(combinations(partes(A),3)),4)
    x,y,z,t = partes(B)
    b,T = insertar(B,3,[(x,y,z+t),(z,t,x+y)],12)
    completo = unir_arboles(S,T,a,b)
    ejemplo(S|T,completo,{A:0,B:2})


def ensayos(r):
    s = r+1
    A = (1<<s)-1
    datos = list(combinations(partes(A),r))
    for i,j in combinations(partes(A),2):
        datos.append(tuple(partes(A-i-j))+(i+j,))
    assert len(datos)==s+comb(s,2)
    listas = 0
    for L in product(datos,repeat=2):
        arbol,S = insertar(A,r,L,s)
        nuevos = tuple(recorrer(arbol,S,r))
        cabecera = conteos(L)
        final = conteos(nuevos)
        for X in no_vacios(S):
            assert final[X]==(cabecera[X] if X&A==X else int(X.bit_count()>=r))
        # Paving de prueba: la única r-tupla no base es la de los primeros r puntos.
        def h(E):
            return sum((-1)**(Y.bit_count()-r) for Y in no_vacios(E)
                       if Y.bit_count()>=r and Y!=(1<<r)-1)
        assert len(nuevos)-h(S)==len(L)-h(A)
        listas += 1
    print('Rango',r,'pares ordenados de registros',listas)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    for m in (4,5):
        ciclos(m)
    dos_cuaternas()
    for r in range(3,7):
        ensayos(r)
