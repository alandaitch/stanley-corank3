"""Controles independientes del margen. Usá Python 3.10 o posterior."""
from collections import Counter
from itertools import combinations
from math import comb


def espacios(s):
    """Enumerá familias con aristas largas disjuntas por pares."""
    pares = tuple(combinations(range(s), 2))
    bit = {p: 1 << i for i, p in enumerate(pares)}
    candidatas = []
    for largo in range(3, s-3):
        for recta in combinations(range(s), largo):
            mascara = sum(bit[p] for p in combinations(recta, 2))
            candidatas.append((recta, mascara))

    def agregar(i, libres, elegidas):
        yield elegidas + tuple(p for p in pares if bit[p] & libres)
        for j in range(i, len(candidatas)):
            recta, mascara = candidatas[j]
            if libres & mascara == mascara:
                yield from agregar(j+1, libres ^ mascara, elegidas + (recta,))

    yield from agregar(0, (1 << len(pares))-1, ())


def revisar_incidente(s, b, rectas, resumen):
    """Contá generadores directamente por talla y por recta."""
    n, u = s+b, s-b
    m = n-3
    dobles = [sum(x < b for x in A) for A in rectas]
    masas = [len(A)+j for A, j in zip(rectas, dobles)]
    K = max(masas)
    e = n-K
    g = [comb(n, i)-sum(comb(w, i) for w in masas) for i in range(3, n+1)]
    ultimo, H, anterior = (sum((-1)**(k-d)*comb(k, d)*g[k] for k in range(d, m+1))
                            for d in (0, 1, 2))
    J = 2*ultimo-H
    P = dobles.count(0)
    R = sum(max(0, j-1) for j in dobles) - b + 1
    assert J == P-R
    resumen['espacios ponderados'] += 1
    if H < anterior or ultimo >= H:
        return
    resumen['caída final'] += 1
    k = max(dobles)
    E = sum(max(0, 2*j-3) for j in dobles)
    assert E <= m
    assert P > 0 or (b >= 4 and k == b)
    assert k == b or E >= 3*b-6
    if (b == 4 and u <= 3 and k < b) or (b == 5 and u == 3 and k == 2):
        resumen['núcleo'] += 1
        return
    assert ultimo >= (H+e+m)//3
    resumen['cobertura'] += 1


def particiones(resto, tope, prefijo=()):
    """Generá también todas las sumas menores que el límite."""
    yield prefijo
    for x in range(1, min(resto, tope)+1):
        yield from particiones(resto-x, x, prefijo+(x,))


def revisar_numeros(resumen):
    for m in range(4, 27):
        for p in particiones(m, m-4):
            X = max(p, default=0)
            if len(p) >= 2 and p[0]+p[1] >= m:
                continue
            H = comb(m+1, 2) - sum(comb(i+1, 2) for i in p)
            e = m-X
            assert 2*H >= e*m and H >= e*X+e-1
            for J in (-1, 0, 1):
                if J == 0 and m < 8 or J == -1 and m < 10:
                    continue
                assert H+3*J-2*(e+m) > -6
            if X >= 3 and m >= 12 and e >= 8:
                J6 = 5-sum((i+1)//2 for i in p)
                assert H+3*J6-2*(e+m) > -6
            resumen['particiones §3'] += 1
    for k in range(4, 13):
        c = 2*k-3
        for q in range(14):
            for p in particiones(q, q):
                t = (c,) + (1,)*k + (0,)*len(p)
                partes = [a+b for a, b in zip(t, p+(0,)*(len(t)-len(p)))]
                D = sum(comb(i, 2) for i in partes)
                assert D-2*max(partes) <= comb(c+q, 2)-2*(c+q)
                resumen['incrementos concentrados §6.3'] += 1


if __name__ == '__main__':
    medidas = Counter()
    for s in (6, 7):
        for rectas in espacios(s):
            medidas['espacios etiquetados de '+str(s)+' puntos'] += 1
            for b in range(s+1):
                revisar_incidente(s, b, rectas, medidas)
    revisar_numeros(medidas)
    for nombre, cantidad in sorted(medidas.items()):
        print(nombre, cantidad)
