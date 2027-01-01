"""Cláusulas de signos y filas directamente sobre etiquetas."""
from itertools import accumulate, product


def prueba_clausulas():
    sistemas = admitidos = 0
    for r in (1, 2, 3):
        orientaciones = list(product((1, -1), repeat=r))
        universales = (1 << len(orientaciones)) - 1
        tablas = {}
        for mascara in range(1 << (r - 1)):
            # r intervalos consecutivos, con algunas fronteras prohibidas.
            g = [0, r] + [i for i in range(1, r) if mascara >> (i - 1) & 1]
            for demandas in product((-1, 0, 1), repeat=r):
                malas = []
                for i, x in enumerate(demandas):
                    for j, y in enumerate(demandas):
                        if i != j and x and y and not any(i < k <= j for k in g):
                            malas.append((i, x, j, -y))
                pasan = 0
                for pos, o in enumerate(orientaciones):
                    por_clausulas = not any(o[i] == x and o[j] == y
                                            for i, x, j, y in malas)
                    por_huecos = any(all(o[i] * d >= 0 if i < k else o[i] * d <= 0
                                         for i, d in enumerate(demandas))
                                     for k in g)
                    assert por_clausulas == por_huecos
                    pasan |= por_clausulas << pos
                tablas[mascara, demandas] = pasan
        # Tres transiciones y orientaciones constantes.
        for estados in product(tablas.values(), repeat=3):
            factibles = universales
            for estado in estados:
                factibles &= estado
            sistemas += 1
            admitidos += bool(factibles)
    print("Tres pasos, sistemas y admitidos", sistemas, admitidos)


def horizonte(b, i):
    return max([i] + [j + 1 for j in range(i + 1, 5) if b[j] < b[i]])


def posiciones(i, signos, b):
    libres = (0, 4, 7) if horizonte(b, i) < 4 else (0, 7)
    return [p for p in libres
            if (p >= 4 if signos[0] == 1 else p == 0)
            and (p == 7 if signos[1] == 1 else p <= 4)]


def verificar(b, o, g):
    u = ('02 13', '1 03 2', '01 23')
    v = ('5 46', '45 6', '4 56')
    a = dict(zip('0123456', (8, 8, 5, 5, 9, 9, 6)))
    a.update(zip('abcde', b[1:]))
    parejas = [{'02', '13', '46'}, {'03', '45'}, {'01', '23', '56'}, set(), {'14'}]
    filas = []
    for i in range(5):
        izq, centro, der = ([x for j, x in enumerate('abcd'[:i]) if g[j] == k]
                            for k in (0, 4, 7))
        if i < 3:
            fila = (izq + u[i].split()[::o[0]] + centro
                    + v[i].split()[::o[1]] + der)
        else:
            # En la cuarta fila se trasladan a cero los de la frontera cuatro.
            if i == 4 and g[3] == 0:
                izq.remove('d')
                centro.append('d')
            primero = ['1', '4'] if i == 3 else ['14']
            fila = izq + centro + primero + list('02356') + der
        assert {x for x in fila if len(x) == 2} == parejas[i]
        assert sorted(''.join(fila)) == list('0123456abcde'[:7 + i])
        filas.append(fila)
    orden = sorted('0123456', key=a.get)
    anteriores = [orden[:i] for i in range(1, 6)]
    anteriores.append([x for x in ''.join(filas[0]) if x != orden[-1]])
    previo = ()
    for fila, letra in zip(anteriores + filas, orden[1:] + list('abcde')):
        cortes = tuple(accumulate((sum(a[j] for j in grupo) for grupo in fila), initial=0))
        for x in previo[1:-1]:
            assert any(x <= z <= x + peso for z in cortes[1:-1])
        previo, peso = cortes, a[letra]


def ejemplo():
    peso_ok = casos = desplazamientos = tardios = 0
    for valores in product(range(9, 13), repeat=4):
        b = (None,) + valores + (1,)
        viable = False
        for o in product((1, -1), repeat=2):
            g1 = posiciones(1, o, b)
            g2 = posiciones(2, (o[0], -o[1]), b)
            g3 = (0, 4, 7) if horizonte(b, 3) < 4 else (0, 7)
            for g in product(g1, g2, g3, (0, 7)):
                viable = True
                verificar(b, o, g)
                casos += 1
                desplazamientos += 4 in g
                tardios += 4 == g[0] and horizonte(b, 1) > 1
        assert viable == (min(valores[:2]) <= min(valores[2:]))
        peso_ok += viable
    print("Pesos admisibles entre 256", peso_ok)
    print("Pilas, con desplazamiento, con liberación tardía", casos, desplazamientos, tardios)


if __name__ == '__main__':
    assert __debug__
    prueba_clausulas()
    ejemplo()
