"""Compruebe los límites entre regiones y los sucesores en el simplex."""
from itertools import product
from collections import Counter
from control_eleccion_simultanea import (capa, cerrar, paso, puntos, subconjuntos,
                                         particiones, perfil, todas)


def palabras(b):
    if not sum(b):
        yield ()
    for i in range(3):
        if b[i]:
            for previa in palabras(paso(b, i, -1)):
                yield previa + (i,)


def representaciones(L):
    for b in capa(L + 1):
        activos = {v: tuple(i for i in range(3) if v[i] >= b[i]) for v in puntos(L)}
        caja = {v for v in activos if not activos[v]}
        for palabra in palabras(b):
            orden = [[h for h, eje in enumerate(palabra) if eje == i]
                     for i in range(3)]
            interno = {v: max(range(3), key=lambda i: orden[i][v[i]]) for v in caja}
            for bits in product((0, 1), repeat=L + 1):
                p = [[0] for _ in range(3)]
                for k, a in enumerate(b):
                    for z in bits[sum(b[:k]):sum(b[:k]) + a]:
                        p[k].append(p[k][-1] + z)
                s = dict(interno)
                for v, A in activos.items():
                    if len(A) == 1:
                        s[v] = A[0]
                    if len(A) == 2:
                        i, j = A
                        k = 3 - i - j
                        l = v[i] + v[j] - b[i] - b[j]
                        s[v] = i if v[i] >= b[i] + p[k][l + 1] else j
                yield b, p, activos, s


def limites(L, b, p, activos, s):
    Y = set(s) - {paso(t, i) for t, i in s.items()}
    incognita = {}
    for v, A in activos.items():
        assert len(A) <= 2
        if len(A) == 1:
            i, = A
            if v in Y:
                assert v[i] == b[i]
                if all(v[j] != b[j] - 1 for j in range(3) if j != i):
                    incognita[v] = A
        elif len(A) == 2:
            i, j = A
            k = 3 - i - j
            l = v[i] + v[j] - b[i] - b[j]
            assert (v in Y) == (v[i] == b[i] + p[k][l])
            if l > 0 or v[k] < b[k] - 1:
                incognita[v] = A
    for v in puntos(L - 1):
        i = s[v]
        vecinas = [paso(v, j) for j in range(3)]
        assert s[vecinas[i]] == i
        for j, u in enumerate(vecinas):
            assert s[u] in (i, j)
            if not activos[v] and activos[u]:
                assert s[u] == j
                if i != j:
                    assert u in Y
            assert len({incognita[t] for t in (v, u) if t in incognita}) <= 1
        consultar = [v] + [u for j, u in enumerate(vecinas) if j != i]
        regiones = {incognita[t] for t in consultar if t in incognita}
        assert len(regiones) <= 1
        if regiones:
            A, = regiones
            if len(A) == 2:
                niveles = [sum(t[i] - b[i] for i in A) for t in consultar
                           if activos[t] == A]
                assert max(niveles) - min(niveles) <= 1


def decisiones(T, G, s, L, repertorio):
    psi = {v: paso(v, i) for v, i in s.items()}
    Y = set(s) - set(psi.values())
    U = set(capa(L)) & Y
    arriba = {psi[t] for t in T}
    imagen = {psi[t] for t in G}
    resultado = Counter()
    for V in subconjuntos(U):
        J = cerrar(arriba | V)
        if J - Y != imagen:
            continue
        hist = Counter(map(sum, J & Y))
        if tuple(hist[l] for l in range(L + 1)) not in repertorio:
            continue
        terminales = J - G - arriba - V
        fuerte = all(any(s[paso(v, j)] == s[v] and paso(v, j) in J
                         for j in range(3)) for v in terminales)
        for h in (1, 2):
            J2 = cerrar({paso(t, s[t], h) for t in arriba | V})
            esperado = Counter(sum(v) + h + 1 for v in G)
            for l, a in hist.items():
                for j in range(h + 1):
                    esperado[l + j] += a
            assert fuerte == (esperado == Counter(map(sum, J2)))
        resultado[int(fuerte)] += 1
    return resultado


def control(L):
    total = Counter()
    firmas = {}
    n = 0
    for b, p, activos, s in representaciones(L):
        limites(L, b, p, activos, s)
        n += 1
        firmas[tuple(s[t] for t in puntos(L))] = s
    assert n == 6**(L + 1)
    print('L', L, 'descripciones', n, 'firmas', len(firmas))
    if L > 3:
        return
    ortante = {tuple(s.values()) for palabra, s in todas(L)}
    assert ortante <= set(firmas)
    repertorio = {perfil(m) for m in particiones(L + 2) if len(m) > 1}
    for firma in set(firmas) - ortante:
        s = firmas[firma]
        for T in subconjuntos(capa(L - 1)):
            total.update(decisiones(T, cerrar(T), s, L, repertorio))
    print('Sin extensión', len(firmas) - len(ortante),
          'opciones válidas, solo primero y ambos', total[0], total[1])


if __name__ == '__main__':
    for L in range(1, 6):
        control(L)
