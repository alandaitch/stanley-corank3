"""Controles independientes de las cuatro secciones de la prueba."""
from itertools import combinations, combinations_with_replacement, product


def diagonal():
    excepciones = []
    for r in range(1, 12):
        k = max(5, 2*r-3)
        for c in combinations_with_replacement(range(9), r):
            q = sum(c)
            if c[-1] < 2:
                continue
            precio = (k-1)*sum(x*(x-1)//2 for x in c)
            if precio <= q-1:
                excepciones.append((k, r, c))
    print("Diagonales para revisar", excepciones)
    assert excepciones == [(5, 4, (1, 1, 1, 2))]


def tripletas():
    # Bits 4,2,1 de izquierda a derecha. Puntos indistinguibles
    # con el mismo patrón. Se prueban los tamaños mínimos de la recta.
    totales = [0, 0]
    for r in range(1, 10):
        k = max(5, 2*r-3)
        for col in combinations_with_replacement(range(8), r):
            x = col.count(5)
            qi, qk, qj = [sum(bool(c & bit) for c in col)
                          for bit in (4, 2, 1)]
            if not x or not qk:
                continue
            a, b = col.count(4), col.count(1)
            if max(qi, qk, qj) <= 2:
                totales[0] += 1
                assert x*(k-1) > 1+a*b+qj-1
            # Pares que pueden escapar de U, según el número
            # de puntos de cada patrón fuera de U.
            for fuera_a, fuera_b, el in product(range(2), repeat=3):
                if fuera_a > a or fuera_b > b:
                    continue
                if el and (fuera_a or fuera_b):
                    continue
                e = a*b-(a-fuera_a)*(b-fuera_b)
                totales[1] += 1
                if x*(k-1) <= el+e+qj-1:
                    assert r == 4 and el and qj == r and e == 0
                    assert all(c & 1 for c in col)
                    # Todo exterior pertenece a U. Con gamma_k=0
                    # la contribución de B exige gamma_j=0.
    print("Patrones de duración y recta", totales)


def det(a):
    # Eliminación por enteros, solo se usa el módulo.
    m = [list(fila) for fila in a]
    n = len(a)
    ant = 1
    for j in range(n-1):
        i = next((i for i in range(j, n) if m[i][j]), None)
        if i is None:
            return 0
        m[i], m[j] = m[j], m[i]
        for i in range(j+1, n):
            for l in range(j+1, n):
                z = m[i][l]*m[j][j]-m[i][j]*m[j][l]
                assert z % ant == 0
                m[i][l] = z//ant
        ant = m[j][j]
    return abs(m[-1][-1])


def intervalos(r):
    d = r+1
    filas = [tuple(int(i <= l <= j) for l in range(d))
             for i in range(d) for j in range(i, d)]
    patrones = [f for f in product((0, 1), repeat=d) if any(f)]
    cuenta = [0, 0, 0]
    for c in combinations(filas, r):
        q = list(map(sum, zip(*c)))
        if 0 in q[1:]:
            continue
        if q[0] == 0:
            # El resto de gamma no interviene.
            v = det(c+(filas[0],))
            assert v <= 1
            cuenta[0] += v
            continue
        if max(q) <= 2:
            for g in filas:
                t = d-1-g[::-1].index(1)
                if max(q[:t+1]) == 1:
                    v = det(c+(g,))
                    assert v <= 1
                    cuenta[1] += v
        # En la alternativa de recta, reconstruir gamma desde
        # cualquier subconjunto de exteriores y el extremo t.
        adm = set()
        for l in range(r+1):
            for ext in combinations(c, l):
                fuera = tuple(map(sum, zip(*ext))) if ext else (0,)*d
                if max(fuera) > 1:
                    continue
                for t in range(d):
                    if fuera[t] == 0:
                        adm.add(tuple(int(i <= t)-int(i <= t)*y
                                      for i, y in enumerate(fuera)))
        assert adm <= set(patrones)
        for g in adm:
            v = det(c+(g,))
            assert v <= 1
            cuenta[2] += v
    print("Matrices no singulares", r, cuenta)


if __name__ == "__main__":
    diagonal()
    tripletas()
    for r in range(1, 5):
        intervalos(r)
