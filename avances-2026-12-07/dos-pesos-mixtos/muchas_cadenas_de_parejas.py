"""Control auxiliar de MCPX1 y MCPX2. Python 3.12."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, accumulate


def construir(q):
    A = [[] for _ in range(q)]
    B = [[] for _ in range(q-1)]
    for p,r in combinations(range(2*q),2):
        i,e = divmod(p,2)
        j,f = divmod(r,2)
        if i==j or e==f:
            A[(i+j)%q].append((p,r))
        else:
            d = j-i if e==0 else i-j
            B[d%q-1].append((p,r))
    for fila in A+B:
        assert sorted(z for t in fila for z in t)==list(range(2*q))
    return A+B


def pesos(q,potencias):
    n = 4*q-1
    if potencias:
        L = 4**n
        M = 4*q*L
        return [M+L*(p//2 if p<2*q else 0)+4**p for p in range(n)]
    M = 5*q
    return [M+3*(p//2)+p%2 for p in range(2*q)]+[M+3*q+j for j in range(2*q-1)]


def verificar(q,F,w):
    assert len(set(w))==4*q-1
    assert max(w[2*q:])<2*min(w[:2*q])
    medidas = {}
    for h,fila in enumerate(F[:q]):
        for u,v in fila:
            t = u//2+v//2
            assert t%q==h
            medidas.setdefault(t,[]).append(w[u]+w[v])
    orden = sorted(medidas.values(),key=min)
    assert orden==[medidas[j] for j in sorted(medidas)]
    assert all(max(a)<min(b) for a,b in zip(orden,orden[1:]))
    for fila in F[q:]:
        for u,v in fila:
            assert u%2!=v%2 and u//2!=v//2


def extremos(F,w,q):
    # Probar la obstrucción usando solo los dos extremos de cada fila.
    E = []
    for fila in F[:q]:
        s = sorted(set(w[u]+w[v] for u,v in fila))
        E.append([(a,b) for a in s for b in s])
    # Se permite incluso repetir una pareja en ambos extremos.
    # Al comparar filas distintas se exigen sentidos opuestos.
    largo = 0
    cuenta = 0

    def buscar(usadas,lo,hi):
        nonlocal largo,cuenta
        largo = max(largo,len(usadas))
        assert largo<=3
        for j,S in enumerate(E):
            if j in usadas:
                continue
            for a,b in S:
                if a>=lo and b<=hi:
                    cuenta += 1
                    buscar(usadas|{j},a,b)

    buscar(set(),0,2*max(w))
    return largo,cuenta


def virtuales(w):
    pares = [w[x]+w[y] for x,y in combinations_with_replacement(range(len(w)),2)]
    ternas = [w[x]+w[y]+w[z] for x,y,z in combinations_with_replacement(range(len(w)),3)]
    assert min(ternas)>max(pares)
    assert len(set(ternas))==len(ternas)
    return len(ternas)


def steiner(q,F):
    r = 2*q-1
    if q==7:
        T = [tuple((i+j)%r for j in A) for i in range(r) for A in [(0,1,4),(0,2,7)]]
    else:
        assert q&(q-1)==0
        T = [(x-1,y-1,(x^y)-1) for x,y in combinations(range(1,r+1),2) if y<x^y]
    L = [tuple(2*q+i for i in t) for t in T]
    L.extend((u,v,2*q+i) for i,M in enumerate(F) for u,v in M)
    assert Counter(p for t in L for p in combinations(sorted(t),2))==Counter(combinations(range(4*q-1),2))
    return len(L)


def ventanas(F,w,q):
    """Comparar las ventanas reales con los cortes de índices iguales."""
    C = []
    for fila in F:
        masas = [w[u]+w[v] for u,v in fila]
        C.append({tuple(accumulate(a,initial=0)) for a in permutations(masas)})
    total = exitos = 0
    for i,j in permutations(range(len(C)),2):
        for x in C[i]:
            for y in C[j]:
                d = w[2*q+i]
                valido = all(any(a<=b<=a+d for b in y) for a in x)
                assert valido==all(a<=b<=a+d for a,b in zip(x,y))
                total += 1
                exitos += valido
    return total,exitos


if __name__=='__main__':
    suma = 0
    for q in range(2,65):
        F = construir(q)
        for variante in [False,True]:
            verificar(q,F,pesos(q,variante))
        if q<=16:
            suma += virtuales(pesos(q,True))
    print('Factorizaciones de q=2 a q=64 con dos elecciones de pesos',126)
    print('Sumas triples comprobadas de q=2 a q=16',suma)
    for q in (4,7,8,10):
        print('Extremos para q',q,'largo y secuencias',extremos(construir(q),pesos(q,False),q))
    for q in (4,5):
        print('Ventanas para q',q,'transiciones y éxitos',ventanas(construir(q),pesos(q,False),q))
    for q in (4,7,8,16,32,64):
        print('Steiner con',4*q-1,'puntos y ternas',steiner(q,construir(q)))
