"""Control independiente de SUMIDERO_TABLERO.md. Python 3.10 o posterior."""

from collections import Counter
from functools import cache
from itertools import combinations, product


def puntos(A):
    return [i for i in range(A.bit_length()) if A >> i & 1]


def subconjuntos(A):
    p = A
    while p:
        yield p
        p = (p-1) & A


def antes(A, B):
    return A.bit_length() < (B & -B).bit_length()


def indice(A, B, s):
    return 1 << ((A << s) | B)


@cache
def pieza(s, p, q, x, y):
    u, v = x | p, y | q
    pares = sum(indice(a, b, s) for a in subconjuntos(u) for b in subconjuntos(v)
                if p & a and q & b)
    # Con pesos 1,2,4,... los enteros x,y,u,v son las masas.
    n = (1 << s)-1
    celdas = sum(((1 << p)-1) << (x+n*j) for j in range(y, v))
    return p, q, x, y, antes(u, v), pares, celdas


@cache
def objetivo(s):
    n = (1 << s)-1
    correctos = bajos = 0
    for a in range(1, n+1):
        for b in range(1, n+1):
            if antes(a, b):
                correctos |= indice(a, b, s)
            if a.bit_count()+b.bit_count() <= 4:
                bajos |= indice(a, b, s)
    d = 0
    for i, j in combinations(range(s), 2):
        for x in range((1 << i)-1, (1 << (i+1))-1):
            for y in range(n+1-(1 << (j+1)), n+1-(1 << j)):
                d |= 1 << (x+n*y)
    return correctos, bajos, d


def cuadro(s, rs):
    if not all(r[4] for r in rs):
        return 0
    anterior = [[] for _ in range(s)]
    posterior = [[] for _ in range(s)]
    for p, q, x, y, *_ in rs:
        for j in puntos(q):
            anterior[j].append((x, p))
        for i in puntos(p):
            posterior[i].append((y, q))
    for lado in (anterior, posterior):
        for i, lista in enumerate(lado):
            pref = 0
            orden = []
            for a, b in sorted(lista):
                if a != pref:
                    return 0
                orden.extend(puntos(b))
                pref |= b
            lado[i] = orden
    for i, j, k, l in combinations(range(s), 4):
        iz = [anterior[h].index(i) < anterior[h].index(j) for h in (k, l)]
        de = [posterior[h].index(k) < posterior[h].index(l) for h in (i, j)]
        if iz[0] != iz[1] and de[0] != de[1]:
            return 1
    return 2


def comprobar(s, rs):
    correctos, bajos, d = objetivo(s)
    vistos = repetidos = celdas = dobles = 0
    for *_, pares, cel in rs:
        repetidos |= pares & vistos
        vistos |= pares
        dobles |= celdas & cel
        celdas |= cel
    fallas = (vistos ^ correctos) | repetidos
    exacto = (celdas == d and not dobles)
    assert exacto == (not fallas) == (not (fallas & bajos))
    estado = cuadro(s, rs)
    assert exacto == (estado == 2)
    return estado


def variantes(s, p, q):
    libres = ((1 << s)-1) ^ p ^ q
    for x in [0, *subconjuntos(libres)]:
        for y in [0, *subconjuntos(libres ^ x)]:
            yield pieza(s, p, q, x, y)


def cuatro():
    e = [1 << i for i in range(4)]
    bosques = [list(combinations(e, 2))]
    for a, b, c in combinations(e, 3):
        cortas = [(i, j) for i, j in combinations(e, 2) if (i | j) & (15 ^ a ^ b ^ c)]
        bosques.append(cortas+[(a, b | c), (b, c)])
        bosques.append(cortas+[(a | b, c), (a, b)])
    total = Counter()
    for b in bosques:
        cuenta = Counter(comprobar(4, rs) for rs in product(*(variantes(4, p, q) for p, q in b)))
        total.update(cuenta)
    print("Cuatro puntos. Bosques", len(bosques), "asignaciones", sum(total.values()))
    print("Sin palabras o separación", total[0], "solo falla el cuadro", total[1],
          "recubrimientos", total[2])
    assert total[2] == 107


def cinco():
    # Cada terna uniforme tiene tres posibles piezas de origen.
    triples = list(combinations([1 << i for i in range(5)], 3))
    pares = list(combinations([1 << i for i in range(5)], 2))
    c = Counter()
    for letras in product(range(3), repeat=10):
        x, y = Counter(), Counter()
        for (i, j, k), o in zip(triples, letras):
            if o == 0:
                # Origen i,j. La pieza i,k sube j. La pieza j,k avanza i.
                y[i, k] |= j
                x[j, k] |= i
            elif o == 1:
                # Origen i,k.
                y[i, j] |= k
                x[j, k] |= i
            else:
                # Origen j,k.
                y[i, j] |= k
                x[i, k] |= j
        r = [pieza(5, a, b, x[a, b], y[a, b]) for a, b in pares]
        c[comprobar(5, r)] += 1
    print("Uniforme de cinco puntos. Asignaciones por terna", sum(c.values()))
    print("Sin palabras o separación", c[0], "solo fallan cuadros", c[1],
          "recubrimientos", c[2])


if __name__ == "__main__":
    cuatro()
    cinco()
