"""Control auxiliar de Promover un centro. Python 3 sin opciones."""
from collections import Counter
from itertools import combinations, accumulate


def control(s, a, b, g, t, modo):
    # Dos filas de peso a. La segunda toma puntos en bloques distintos.
    largos = [3, 3, 3] if s % 2 else [3, 3]
    if modo == 1:
        largos[0] += 2
    cortes = list(accumulate([0] + largos))
    fila = [list(range(j, k)) for j, k in zip(cortes, cortes[1:])]
    fila.extend([[i, i+1] for i in range(cortes[-1], s, 2)])
    fila2 = []
    libres = set(range(s))
    for h in ([3] if s % 2 else []) + [2] * ((s - 3 * (s % 2)) // 2):
        grupos = sorted((sorted(libres.intersection(f)) for f in fila),
                        key=lambda f: -len(f))
        parte = [f[0] for f in grupos[:h]]
        fila2.append(parte)
        libres.difference_update(parte)
    assert not libres
    # Los identificadores de los puntos sobre A empiezan en s.
    pesos = [b]*s + [2*b, a, a] + [a+b]*t + [b]*g
    rectas = []
    usadas = set()

    def agregar(l):
        l = tuple(sorted(l))
        pares = set(combinations(l, 2))
        assert len(l) >= 2 and not usadas.intersection(pares)
        rectas.append(l)
        usadas.update(pares)

    def buscar(parte, tamanio):
        for f in combinations(sorted(parte), tamanio):
            if all(p not in usadas for p in combinations(f, 2)):
                return f
        return ()

    agregar(range(s, len(pesos)))
    B = 0
    q = []
    for v, lista in enumerate([fila, fila2], s+1):
        for f in lista:
            agregar([v]+f)
            B += len(f)-1
            if len(f) >= 3:
                q.append(len(f)-2)
    if t:
        f = buscar(range(s), 2)
        assert f
        agregar([s+3, *f])
        q.append(1)
    saldo = s-2*sum(q)
    assert saldo >= 0 and B >= s and len(q) >= 2
    pp = []
    disponibles = set(range(s))
    if modo != 2:
        for ancho in [4, 3, 2, 2]:
            if ancho-1 > saldo:
                continue
            f = buscar(disponibles, ancho)
            if f:
                agregar([s, *f])
                pp.append(ancho)
                disponibles.difference_update(f)
                saldo -= ancho-1
    pp += [1]*len(disponibles)
    resto = []
    while saldo:
        f = buscar(range(s), 3)
        if not f:
            break
        agregar(f)
        resto.append(1)
        saldo -= 1
    for par in combinations(range(len(pesos)), 2):
        if par not in usadas:
            agregar(par)

    # La serie objetivo se calcula con las rectas originales.
    n = sum(pesos)
    esperado = Counter({0: 1})
    incidencias = Counter()
    for f in rectas:
        esperado[n-sum(pesos[i] for i in f)] -= 1
        incidencias.update(f)
    for i, peso in enumerate(pesos):
        esperado[n-peso] += incidencias[i]-1
    esperado[n] = -sum(esperado.values())

    # Ideal simple por exclusiones.
    gp = g+1
    d = s+gp
    largas = [x+1 for x in q]
    V = largas + [1]*(s-sum(largas))
    conos = []
    c = 0
    for k in [gp]+V:
        if k >= 3:
            conos.append((c, 0, d-c-k))
        c += k
    r = max(q)-1
    c = gp+r-1
    while c+pp[0] <= d-2:
        k = pp.pop(0)
        conos.append((0, c, d-c-k-2))
        c += k
    c = max(len(f)-1 for f in rectas if s in f and f[0] < s)+1
    for k in pp+resto:
        conos.append((c, d-c-k-2, 0))
        c += k
    assert c+r <= d-2 and all(min(v) >= 0 for v in conos)
    h = d-3
    ideal = set()
    for i in range(h+1):
        for j in range(h-i+1):
            for k in range(h-i-j+1):
                m = sum(i >= x and j >= y and k >= z for x, y, z in conos)
                assert m <= 1
                if not m:
                    ideal.add((i, j, k))
    # Generamos desde los maximales y volvemos a contar por columnas.
    maximos = [(b*i+b-1, b*j+b-1, b*k+b-1)
               for i, j, k in ideal if i+j+k == h]
    P = B-s
    assert 2*P <= s
    v = 0
    for peso, partes in ([(a+b, V)] + [(a+b, [1]*s)]*t +
                         [(a, [2]*P+[1]*(s-2*P))]):
        cortes = list(accumulate([gp*b+v]+[b*k for k in partes]))[:-1]
        total = d*b+v
        assert all(any(i < c and k < total-c for c in cortes)
                   for i, j, k in maximos)
        maximos = ([(i, j+peso, k) for i, j, k in maximos] +
                   [(c-1, peso-1, total-c-1) for c in cortes])
        v += peso
    assert d*b+v == n
    assert len(maximos) == len(set(maximos)) == -esperado[n]
    alturas = {}
    for x, y, z in maximos:
        assert x+y+z == n-3 and min(x, y, z) >= 0
        for i in range(x+1):
            for j in range(y+1):
                alturas[i, j] = max(alturas.get((i, j), 0), z+1)
    obtenido = Counter()
    for (i, j), largo in alturas.items():
        for m, signo in [(i+j, 1), (i+j+largo, -1)]:
            obtenido[m] += signo
            obtenido[m+1] -= 2*signo
            obtenido[m+2] += signo
    assert all(obtenido[i] == esperado[i] for i in range(n+1))
    return n+1


if __name__ == "__main__":
    count = coef = 0
    for s in range(14, 23):
        for a, b in [(1, 2), (2, 2), (1, 3), (4, 2)]:
            for g in [0, 1, 3]:
                for t in [0, 1]:
                    for modo in [0, 1, 2]:
                        coef += control(s, a, b, g, t, modo)
                        count += 1
    print("Ideales:", count)
    print("Coeficientes del numerador:", coef)
