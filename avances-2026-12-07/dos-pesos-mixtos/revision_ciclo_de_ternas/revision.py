"""Control independiente de las ternas cíclicas. Python 3.10."""
from collections import Counter
from functools import lru_cache
from itertools import product, permutations, combinations


def ternas(n):
    T = [(i,(i+1)%n,(i+3)%n) for i in range(n)]
    pares = [tuple(sorted(e)) for t in T for e in combinations(t,2)]
    assert len(set(pares)) == 3*n
    assert set(Counter(p for t in T for p in t).values()) == {3}
    return T


def compatible(n):
    for seed in product(range(3),repeat=3):
        x = list(seed)
        for i in range(n):
            x.append((-x[i]-x[i+1])%3)
        if x[:3] == x[n:]:
            yield tuple(x[:n])


def verificar_colores():
    ciclos = 0
    for n in range(7,257):
        T = ternas(n)
        soluciones = list(compatible(n))
        assert len(soluciones) == (27 if n%8==0 else 3)
        for s in soluciones:
            assert all(sum(s[i] for i in t)%3==0 for t in T)
            if len(set(s))==1:
                continue
            assert sorted(Counter(s).values()) == [2*n//8,3*n//8,3*n//8]
            assert sum(len({s[i] for i in t})==1 for t in T) == n//4
            ciclos += 1
    print('Coloraciones no constantes para tamaños 7 a 256',ciclos)


def comparable(a,b):
    return all(x<=y for x,y in zip(a,b)) or all(x>=y for x,y in zip(a,b))


def ocho():
    # Segunda enumeración sin recurrencia ni identificación por simetrías.
    cuenta = listas = 0
    T = ternas(8)
    for s in product(range(3), repeat=8):
        if len(set(s))==1:
            continue
        if any(len({s[i] for i in t})==2 for t in T):
            continue
        cuenta += 1
        bloques = [[i for i,h in enumerate(s) if h==k] for k in range(3)]
        cruces = [sorted(t,key=s.__getitem__) for t in T if len({s[i] for i in t})==3]
        assert len(cruces)==6
        for L in product(*(permutations(b) for b in bloques)):
            rango = {p:i for b in L for i,p in enumerate(b)}
            puntos = [tuple(rango[p] for p in t) for t in cruces]
            assert any(comparable(u,v) for u,v in combinations(puntos,2))
            listas += 1
    print('n=8 raíces candidatas',cuenta,'órdenes descartados',listas)


def buscar(L, internas, lado):
    """Buscar por intervalos un árbol con a lo sumo una transversal por nodo."""
    indice = {p:i for i,p in enumerate(L)}
    terna = {}
    for t in internas:
        z = tuple(sorted(indice[p] for p in t))
        for k in z:
            assert k not in terna
            terna[k] = z

    @lru_cache(None)
    def resolver(a,b):
        if b-a==1:
            return L[a]
        abiertos = {}
        candidatos = []
        iniciales = {}
        for k in range(a,b-1):
            if k in terna:
                t = terna[k]
                if a<=t[0] and t[-1]<b:
                    if k==t[-1]:
                        del abiertos[t]
                    else:
                        abiertos[t] = abiertos.get(t,0)+1
            if not abiertos:
                candidatos.append((a,k+1,b))
            if len(abiertos)==1:
                t,h = next(iter(abiertos.items()))
                if h==1:
                    iniciales.setdefault(t,[]).append(k+1)
                else:
                    candidatos.extend((a,i,k+1,b) for i in iniciales.get(t,[]))
        def mayor(cortes):
            return max(j-i for i,j in zip(cortes,cortes[1:]))
        for cortes in sorted(candidatos,key=mayor):
            ind = (lado,lado+1) if len(cortes)==3 else (lado-1,lado,lado+1)
            hijos = {k%3:resolver(u,v) for k,u,v in zip(ind,cortes,cortes[1:])}
            if None not in hijos.values():
                return hijos
        return None

    arbol = resolver(0,len(L))
    assert arbol is not None
    resolver.cache_clear()
    return arbol


def verificar(U,T,raiz=False):
    """Reconstruir las tres listas en cada nodo y comprobar todas las comparaciones."""
    if isinstance(U,int):
        assert not T
        return [[U],[U],[U]]
    assert len(U) in (2,3)
    def puntos(A):
        if isinstance(A,int):
            yield A
        else:
            for B in A.values():
                yield from puntos(B)
    donde = {p:i for i,hijo in U.items() for p in puntos(hijo)}
    internas = {i:[] for i in U}
    otras = []
    for t in T:
        a,b,c = sorted(t,key=donde.get)
        if donde[a]==donde[c]:
            internas[donde[a]].append(t)
        else:
            assert [donde[a],donde[b],donde[c]]==[0,1,2]
            otras.append((a,b,c))
    if raiz:
        assert 4*len(otras)==3*len(T)
    else:
        assert len(otras)<=1
    listas = {i:verificar(h,internas[i]) for i,h in U.items()}
    rango = {p:k for i in U for k,p in enumerate(listas[i][i])}
    vectores = [tuple(rango[p] for p in t) for t in otras]
    assert all(not comparable(u,v) for u,v in combinations(vectores,2))
    return [[p for i in (j-1,j,j+1) if i%3 in U for p in listas[i%3][j]]
            for j in range(3)]


def ensayar(m):
    n = 8*m
    T = ternas(n)
    color = [1,0,0,2,0,1,1,2]*m
    T0 = 10*m
    etiquetas = []
    for i in range(m):
        s = (T0+1)*(1-m*int(i==0))
        t = T0*(1-m*int(i==m-1))
        b = (3*T0+1)*i
        etiquetas.extend([-i-b+s,b-s,b,i,b+t,-i-b,-i-b-t,i-t])
    U = {}
    for k in range(3):
        L = sorted((i for i in range(n) if color[i]==k),key=etiquetas.__getitem__)
        assert len(set(etiquetas[j] for j in L))==len(L)
        internas = [t for t in T if all(color[j]==k for j in t)]
        U[k] = buscar(L,internas,k)
        assert verificar(U[k],internas)[k]==L
    for t in T:
        if len(set(color[j] for j in t))==3:
            assert sum(etiquetas[j] for j in t)==0
    O = verificar(U,T,True)
    assert all(sorted(L)==list(range(n)) for L in O)
    return sum(1 for _ in T)


if __name__=='__main__':
    verificar_colores()
    ocho()
    escalas = list(range(2,65)) + [96,128]
    print('Árboles',len(escalas),'ternas verificadas',sum(ensayar(m) for m in escalas))


def cortes_explicitos(m):
    """Segunda vuelta. Comparar cada corte prescrito con las posiciones de las ternas."""
    h = m - 1
    T = 10*m
    D = 3*T + 2
    X = []
    Y = []
    for i in range(m):
        a = (D-1)*i
        X.extend([(a - (T+1) if i else h*(T+1), i, 1),
                  (a, i, 2),
                  (a+T if i<h else a-h*T, i, 4)])
        valores = [0,T,2*T+1] if i<h else [0,-h*T,-(2*T+1)*h]
        Y.extend((D*i+d,i) for d in valores)
    X.sort()
    Y.sort(reverse=True)
    assert len(set(a for a,i,j in X)) == len(set(a for a,i in Y)) == 3*m
    orden = [(i,j) for a,i,j in X]
    if h == 1:
        assert orden == [(0,2),(0,4),(0,1),(1,1),(1,4),(1,2)]
    else:
        assert orden[:2] == [(0,2),(0,4)] and orden[-2:] == [(h,1),(h,2)]
    assert [(i,j) for i,j in orden if i not in (0,h)] == [
        (i,j) for i in range(1,h) for j in (1,2,4)]
    assert Y[0] == (D*h,h)
    corte = 2 if h==1 else sum(a>=D*((h+1)//2) for a,i in Y)
    izq = [i for a,i in Y[1:corte]]
    der = [i for a,i in Y[corte:]]
    assert izq.count(h)==der.count(h)==1
    assert set(izq)&set(der)=={h}
    assert [i for a,i in Y if i<h] == [j//3 for j in reversed(range(3*h))]


if __name__=='__main__':
    for m in range(2,513):
        cortes_explicitos(m)
    print('Cortes explícitos de X e Y para m de 2 a 512',511)
