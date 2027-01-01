"""Árboles locales y series del ideal de cajas. Python 3.12 con aserciones."""
from collections import Counter
from itertools import combinations, product


def partes(E):
    for k in range(len(E)+1):
        yield from map(frozenset,combinations(sorted(E),k))


def arboles(G):
    for A in combinations(list(combinations(G,2)),len(G)-1):
        S = {G[0]}
        recorrido = []
        while len(S)<len(G):
            for u,v in A:
                if (u in S)!=(v in S):
                    if v in S:
                        u,v = v,u
                    recorrido.append((u,v))
                    S.add(v)
                    break
            else:
                break
        if len(S)==len(G):
            yield recorrido


def ordenes(bases,local):
    # La primera base recibe un orden fijo. Un árbol propaga el orden por intercambios.
    B = bases[0]
    def rec(mapa,resto):
        if not resto:
            assert len(mapa)==len(bases)
            yield mapa
            return
        G = max(resto,key=lambda h:sum(C in mapa for C in h))
        U = next(C for C in G if C in mapa)
        vertices = [U]+[C for C in G if C!=U]
        for arbol in arboles(vertices):
            m = mapa.copy()
            for u,v in arbol:
                nuevo, = v-u
                y = tuple(x if x in v else nuevo for x in m[u])
                if v in m and m[v]!=y:
                    break
                m[v] = y
            else:
                assert sum(sum(x!=y for x,y in zip(m[u],m[v]))==1
                           for u,v in combinations(G,2))==len(G)-1
                yield from rec(m,[H for H in resto if H!=G])
    yield from rec({B:tuple(sorted(B))},local)


def celdas(S,orden,r):
    # Cada soporte se trata por separado, sin prolongar las celdas menores.
    P = set()
    V = set(orden.values())
    for B,z in orden.items():
        if not B<=S:
            continue
        resto = sorted(S-B)
        for colores in product(range(r),repeat=len(resto)):
            mapa = dict(zip(z,range(r)))
            mapa.update(zip(resto,colores))
            R = tuple(mapa[u] for u in sorted(S))
            if R in P:
                continue
            if all(tuple(x) in V for x in product(*[[v for v in S if mapa[v]==i] for i in range(r)])):
                P.add(R)
    return P


def compatible(p,q):
    A = {(x,y) for x,y in zip(p,q) if x!=y}
    while A:
        sumideros = {y for x,y in A}-{x for x,y in A}
        if not sumideros:
            return False
        A = {(x,y) for x,y in A if y not in sumideros}
    return True


def union(P,w,r):
    cajas = [tuple(sum(z for i,z in enumerate(w) if c[i]==j) for j in range(r)) for c in P]
    K = Counter()
    for k in range(1,len(cajas)+1):
        for I in combinations(cajas,k):
            b = tuple(map(min,zip(*I)))
            for v in product((0,1),repeat=r):
                K[sum(x*y for x,y in zip(b,v))] += (-1)**(k-1+sum(v))
    return K


def familia(r,n,excluir=(),nombre="U"):
    E = frozenset(range(n))
    bases = [B for B in map(frozenset,combinations(range(n),r))
             if not any(set(t)<=B for t in excluir)]
    assert set.union(*(set(B) for B in bases))==set(E)
    S = [s for s in partes(E) if any(B<=s for B in bases)]
    T = {s:sum((-1)**(len(a)-r) for a in S if a<=s) for s in S}
    L = [[B for B in bases if B<=s] for s in S if len(s)==r+1]
    w = [1+((5*i+3)%9) for i in range(n)]
    K = Counter()
    for s in S:
        for u in partes(s):
            K[sum(w[i] for i in E-s|u)] += (-1)**len(u)
    d = Counter()
    vistos = set()
    for orden in ordenes(bases,L):
        V = frozenset(orden.values())
        assert V not in vistos
        vistos.add(V)
        d["órdenes"] += 1
        P = celdas(E,orden,r)
        assert all(compatible(p,q) for p,q in combinations(P,2))
        for s in S:
            A = celdas(s,orden,r) if s!=E else P
            assert len(A)==T[s]
            assert A=={tuple(c[i] for i in sorted(s)) for c in P if len({c[i] for i in s})==r}
            d["soportes"] += 1
            d["celdas"] += len(A)
        assert union(P,w,r)==K
    assert vistos
    print(nombre,r,n,sorted(d.items()))


if __name__=="__main__":
    for r,n in [(1,5),(2,4),(3,3),(3,4),(3,5),(4,5),(5,6)]:
        familia(r,n)
    familia(3,5,[(0,1,2)],"Una terna")
    familia(3,5,[(0,1,2),(0,3,4)],"Dos ternas")
    familia(3,5,[(0,1)],"Una pareja paralela")
    familia(3,5,[(0,1),(2,3)],"Dos parejas paralelas")
