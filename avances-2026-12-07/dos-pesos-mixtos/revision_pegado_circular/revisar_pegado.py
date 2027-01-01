"""Control por celdas y por independientes del dual de la expansión."""

from collections import Counter
from itertools import combinations
from math import comb


def rango_dos(ternas):
    base = {}
    for terna in ternas:
        v = sum(1 << p for p in terna)
        while v:
            i = v.bit_length()
            if i not in base:
                base[i] = v
                break
            v ^= base[i]
    return len(base)


def todas_las_rectas(pesos, largas):
    pares = set(combinations(range(len(pesos)), 2))
    for L in largas:
        for e in combinations(sorted(L), 2):
            pares.remove(e)
    return list(pares) + largas


def vector_h(pesos, rectas):
    # Complementos de tamaño k que generan la expansión.
    # Cada no generador no vacío está en su única recta o en un solo punto.
    n = sum(pesos)
    grado = Counter(p for L in rectas for p in L)
    mult = Counter(sum(pesos[p] for p in L) for L in rectas)
    for p, a in enumerate(pesos):
        mult[a] -= grado[p] - 1
    h = [0] * (n-2)
    for k in range(3, n+1):
        f = comb(n, k) - sum(q * comb(u, k) for u, q in mult.items())
        for i in range(k-2):
            h[n-k+i] += (-1)**i * comb(k-3, i) * f
    return h


def peldaños(partes):
    b, total = 0, sum(partes)
    for d in partes:
        if b+d < total:
            yield (b, b+d), (0, total-b-d)
        b += d


def piezas(A, B, rectas, pesos, uniforme):
    # Ejes locales (x,y,z). No se usan las condiciones de ventana ni de apoyo.
    a = sum(pesos[p] for p in A)
    b = sum(pesos[p] for p in B)
    for X, Z in peldaños([pesos[p] for p in A]):
        yield X, (0, b), Z
    u = 0
    for p in A:
        v = u + pesos[p]
        particion = [sorted(set(L).intersection(B)) for L in rectas if p in L]
        grupos = sorted(g for g in particion if g)
        assert sorted(q for g in grupos for q in g) == B
        # Suelte por separado a los integrantes de los grupos del primer centro.
        if uniforme and p < A[len(A)//2]:
            inicial = A[len(A)//2]
            aux = [sorted(set(L).intersection(B)) for L in rectas if inicial in L]
            grupos = [[q] for g in sorted(aux) for q in g]
        partes = [sum(pesos[q] for q in g) for g in grupos]
        for Y, (_, alto) in peldaños(partes):
            yield (u, v), Y, (a-v, a-v+alto)
        u = v
    if uniforme:
        izq = 0
        for i, p in enumerate(A):
            der = 0
            for q in A[i+1:][::-1]:
                medio = a-izq-der-pesos[p]-pesos[q]
                if medio:
                    yield ((izq, izq+pesos[p]), (b+der, b+der+pesos[q]), (0, medio))
                der += pesos[q]
            izq += pesos[p]
    else:
        # Restricción local de rango dos más un colazo en la simplificación.
        for X, Z in peldaños([pesos[p] for p in A[:-1]]):
            yield X, (b, b+pesos[A[-1]]), Z


def comprobar(bloques, pesos, largas, uniforme):
    rectas = todas_las_rectas(pesos, largas)
    masas = [sum(pesos[p] for p in A) for A in bloques]
    n = sum(masas)
    cajas = [tuple((0, d) for d in masas)]
    for i in range(3):
        A, B = bloques[i], bloques[(i+1) % 3]
        c = masas[(i+2) % 3]
        for X, Y, (lo, hi) in piezas(A, B, rectas, pesos, uniforme):
            T = (X, Y, (lo+c, hi+c))
            cajas.append(T[-i:] + T[:-i])
    filas = {}
    H = [0] * (n-2)
    for (u, U), (v, V), (w, W) in cajas:
        assert U + V + W == n and u < U and v < V and w < W
        bits = (1 << W) - (1 << w)
        for x in range(u, U):
            for y in range(v, V):
                anterior = filas.get((x, y), 0)
                assert not anterior & bits
                filas[x, y] = anterior | bits
                for z in range(w, W):
                    H[x+y+z] += 1
    for (x, y), fila in filas.items():
        if x:
            assert not fila & ~filas[x-1, y]
        if y:
            assert not fila & ~filas[x, y-1]
        assert not (fila >> 1) & ~fila
    assert H == vector_h(pesos, rectas)
    assert H[-1] == len(cajas)
    return len(cajas), sum(H)


def familia(m):
    bloques = [list(range(i*2*m, (i+1)*2*m)) for i in range(3)]
    largas = []
    for i in range(3):
        A, B = bloques[i], bloques[(i+1)%3]
        # Genere la terna desde la pareja, por su punto medio.
        for u, v in combinations(range(m), 2):
            j = u if v == m-1 else ((u+v)*(m//2)) % (m-1)
            largas.append((A[m+j], B[u], B[v]))
        for j in range(m-1, 2*m-1, 2):
            largas.append((A[-1], B[j], B[j+1]))
    assert rango_dos(largas) == 6*m
    for modo in range(2):
        pesos = [1] * (6*m)
        if modo:
            for i, B in enumerate(bloques):
                for j, p in enumerate(B):
                    pesos[p] = 1+(i+j)%2 if j < m else 3+(i+j)%2
        h, celdas = comprobar(bloques, pesos, largas, True)
        print(m, modo, len(largas), rango_dos(largas), sum(pesos), h, celdas)


def no_uniforme():
    bloques = [list(range(4*i, 4*i+4)) for i in range(3)]
    largas = [tuple(bloques[i][:-1] + [bloques[i-1][-1]]) for i in range(3)]
    pesos = [5, 8, 2, 3, 4, 1, 6, 2, 2, 3, 3, 1]
    h, celdas = comprobar(bloques, pesos, largas, False)
    print("tres rectas disjuntas", sum(pesos), h, celdas)


if __name__ == '__main__':
    print("m modo ternas rango_mod_2 n cajas celdas")
    for m in range(6, 17, 2):
        familia(m)
    no_uniforme()
