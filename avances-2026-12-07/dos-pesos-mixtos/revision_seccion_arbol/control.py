"""Comprobación independiente del árbol ternario. Python 3.12."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product, combinations, groupby

I = range(3)


def subsets(s):
    for k in range(1, len(s)+1):
        yield from combinations(s, k)


def arboles(internos):
    # Expandí de a una hoja sin privilegiar ningún orden de creación.
    formas = {frozenset()}
    for _ in range(internos):
        nuevas = set()
        for S in formas:
            hojas = {()} | {p+(i,) for p in S for i in I}
            for u in hojas-S:
                nuevas.add(S | {u})
        formas = nuevas
    return formas


def grado(P):
    # Inclusión y exclusión del numerador en tres variables.
    C = Counter()
    for subconjunto in subsets(P):
        m = tuple(map(min, zip(*subconjunto)))
        for ejes in subsets(tuple(I)):
            x = tuple(m[i] if i in ejes else 0 for i in I)
            C[x] += (-1)**(len(subconjunto)+len(ejes))
    return {k: t for k, t in C.items() if t}


def ensayar(S):
    sitios = []
    origenes = {(): (0, 0, 0)}
    cotas = {(): (1, 1, 1)}
    esperada = Counter()
    for u in sorted(S):
        b = origenes[u]
        M = 1-sum(b)
        L = cotas[u]
        t = [Fraction(M*l, sum(L)) for l in L]
        assert all(0 < t[i] < L[i] for i in I)
        paso = min(min(L[i]-t[i], t[i]) for i in I)/4
        for j in range(3*len(sitios)+1):
            v = tuple(t[i]+paso*(1, 2, -3)[i]/(1+j) for i in I)
            p = tuple(b[i]+v[i] for i in I)
            if all(p[i]!=q[i] for i in I for q in sitios):
                break
        else:
            raise AssertionError('No se pudieron separar los sitios')
        sitios.append(p)
        esperada[p] += 1
        for i in I:
            w = u+(i,)
            esperada[tuple(p[j] if j!=i else b[j] for j in I)] -= 1
            origenes[w] = tuple(p[j] if j==i else b[j] for j in I)
            cotas[w] = tuple(L[j]-v[j] if j==i else v[j] for j in I)
            if w not in S:
                esperada[origenes[w]] += 1
    assert len(esperada) == 6*len(S)+1
    assert grado(sitios) == esperada


def espacios(s):
    pares = [sum(T) for T in combinations([2**p for p in range(s)], 2)]
    candidatas = [m for m in range(2**s) if 3<=m.bit_count()<s]
    for D in [()]+list(subsets(candidatas)):
        if all((a&b).bit_count() <= 1 for a, b in combinations(D, 2)):
            yield D+tuple(m for m in pares if not any(m&L==m for L in D))


@cache
def fusiones(bloques):
    # Hojas a raíz. Eliminá las repeticiones causadas por permutar fusiones ajenas.
    if len(bloques) == 1:
        return {()}
    todas = set()
    for a, b in combinations(bloques, 2):
        despues = (set(bloques)-{a, b}) | {a|b}
        for pasos in fusiones(tuple(sorted(despues))):
            todas.add(tuple(sorted(pasos+((a, b),))))
    return todas


def etiquetados(L, S):
    if any(Li&S==S for Li in L):
        yield ()
        return
    for i in range(S.bit_length()):
        p = 1 << i
        if not S&p:
            continue
        Q = S^p
        grupos = tuple(sorted(B&Q for B in L if B&p and B&Q))
        for pasos in fusiones(grupos):
            nodos = tuple((p, a, b) for a, b in pasos)
            for resto in etiquetados(L, Q):
                yield nodos+resto



def triangular(nodos, rectas):
    # Una recta heredada indica la posición del lado que fija su masa.
    datos = {L:None for L in rectas}
    filas = []
    for p, capa in groupby(nodos, key=lambda v:v[0]):
        herencia = {R:y for R,y in datos.items() if not R&p}
        sumas = {}
        for _, a, b in sorted(capa, key=lambda t: (t[1]|t[2]).bit_count()):
            hijos = []
            for U in (a, b):
                pos = len(filas)
                hijos.append(pos)
                if U in sumas:
                    deps = sumas[U]
                else:
                    h = datos[p|U]
                    deps = [h] if h is not None else []
                    if U.bit_count()>1:
                        herencia[U] = pos
                assert all(i<pos for i in deps)
                filas.append((1<<pos)+sum(1<<j for j in deps))
            sumas[a|b] = hijos
        datos = herencia
    assert len(datos) == 1
    # Diagonal unitaria. Se omitieron los lados del centro, siempre fijos.
    assert len(filas)==2*len(nodos)
    assert all(f.bit_length()==j+1 for j,f in enumerate(filas))

def verificar(L, S, nodos):
    triangular(nodos, L)
    # Contá todos los hijos y descontá los nodos internos.
    hojas = Counter([S])
    lados = Counter()
    for t in nodos:
        union = sum(t)
        assert union == t[0]|t[1]|t[2]
        hojas[union] -= 1
        hijos = [union^a for a in t]
        hojas.update(hijos)
        lados.update(t)
        # Las máscaras son masas con pesos sucesivos 1,2,4,...
        assert sum(hijos) == 2*union and [union-m for m in hijos]==list(t)
    assert min(hojas.values()) >= 0 and sum(hojas.values()) == 2*len(nodos)+1
    assert hojas-lados == Counter(L)
    fijas = Counter({2**i:sum(bool(m&2**i) for m in L)-1 for i in range(S.bit_length())})
    assert lados-hojas == fijas
    return sum((hojas & lados).values())


def prefijos(cajas, n):
    ideal = set()
    for b, p in cajas:
        celdas = set(product(*(range(u, v) for u, v in zip(b, p))))
        assert celdas and not celdas&ideal and sum(p) == n
        ideal.update(celdas)
        for x in celdas:
            for i in I:
                if x[i]:
                    assert x[:i]+(x[i]-1,)+x[i+1:] in ideal
    return ideal


def uniforme(n):
    def segmento(l, r, m):
        if r-l >= 2:
            j = (l+r)//2
            yield (n-m-1, l, m-r), (n-m, j, m-j)
            yield from segmento(l, j, m)
            yield from segmento(j, r, m)
    cajas = [c for m in reversed(range(2, n)) for c in segmento(0, m, m)]
    ideal = prefijos(cajas, n)
    assert ideal == {p for p in product(range(n-2), repeat=3) if sum(p)<=n-3}
    if n >= 7:
        maximos = [p for b,p in cajas]
        assert all(any(sum(y>x for x, y in zip(p, q))==2 for q in maximos) for p in maximos)


if __name__ == '__main__':
    for h in range(1, 6):
        familias = arboles(h)
        for S in familias:
            ensayar(S)
        print(h, 'nodos internos', len(familias), 'árboles')
    for s in range(3, 6):
        geometria = total = pares = 0
        for L in espacios(s):
            geometria += 1
            S = 2**s-1
            for nodos in etiquetados(L, S):
                pares += verificar(L, S, nodos)
                total += 1
        print(s, 'puntos', geometria, 'espacios', total, 'árboles con sistema triangular', pares, 'parejas')
    cajas = [((0,0,0), (30,28,40)), ((30,0,0), (58,24,16)), ((0,28,0), (16,58,24))]
    print('Ejemplo rotado', len(prefijos(cajas, 98)), 'monomios')
    for n in range(3, 13):
        uniforme(n)
    print('Prefijos uniformes de 3 a 12 verificados')
